#!/usr/bin/env python3
"""
Lex-Naturalis Corpus Validator (`tools/validate_corpus.py`)

Validates the Typed Taxonomic DAG across the entire repository:
1. Epistemic type registry (`schema/epistemic-types.yaml`) & Structural trait registry (`schema/structural-traits.yaml`).
2. Master 7-Stratum Syllabus registry (`schema/syllabus.yaml`): schema integrity, valid type/trait IDs,
   and global Concept DAG acyclicity (zero cycles across all planned and authored modules).
3. Content directory manifests (`content/**/_index.md`) and authored module chapters (`content/**/*.md`):
   - Frontmatter validation against `schema/module.schema.json`
   - Alignment with `schema/syllabus.yaml`
   - Mandatory Five-Tier section headings (`T0` through `T4` + `Exercises`) for `authored`/`verified` modules
   - Epistemic hygiene checks (e.g. `Empirical::*` validity regime, `Normative::*` agent signature)
4. Companion Verification Anchors:
   - Static parsing of `formal/**/*.lean` namespaces and declarations to confirm every entry in `lean_decls` exists
   - File/symbol verification in `compute/` for every entry in `compute_refs`
"""

from __future__ import annotations

import json
import re
import sys
from collections import defaultdict, deque
from pathlib import Path
from typing import Any

import jsonschema
import yaml

ROOT = Path(__file__).resolve().parent.parent
SCHEMA_DIR = ROOT / "schema"
CONTENT_DIR = ROOT / "content"
FORMAL_DIR = ROOT / "formal"
COMPUTE_DIR = ROOT / "compute"
DOCS_DIR = ROOT / "docs"

STRATUM_PREFIX = {
    "01-logic-and-foundations": "logic.",
    "02-mathematics-and-geometry": "math.",
    "03-computation-and-information": "comp.",
    "04-natural-sciences": "sci.",
    "05-engineering-and-control": "eng.",
    "06-economics-and-game-theory": "econ.",
    "07-artificial-intelligence": "ai.",
}

REQUIRED_AUTHORED_HEADINGS = [
    "## Tier 0",
    "## Tier 1",
    "## Tier 2",
    "## Tier 3",
    "## Tier 4",
    "## Exercises",
]


def load_yaml(path: Path) -> Any:
    with path.open("r", encoding="utf-8") as f:
        return yaml.safe_load(f)


def parse_markdown_frontmatter(path: Path) -> tuple[dict[str, Any] | None, str]:
    text = path.read_text(encoding="utf-8")
    if not text.startswith("---\n") and not text.startswith("---\r\n"):
        return None, text
    lines = text.splitlines()
    end_idx = None
    for idx in range(1, len(lines)):
        if lines[idx].strip() == "---":
            end_idx = idx
            break
    if end_idx is None:
        return None, text
    fm_raw = "\n".join(lines[1:end_idx])
    body = "\n".join(lines[end_idx + 1 :])
    return yaml.safe_load(fm_raw), body


def collect_lean_declarations(formal_dir: Path) -> set[str]:
    """Statically extracts fully-qualified Lean 4 declarations from `formal/**/*.lean`."""
    decls: set[str] = set()
    if not formal_dir.exists():
        return decls

    decl_pattern = re.compile(
        r"^\s*(?:private\s+|protected\s+|noncomputable\s+|partial\s+)*"
        r"(?:inductive|structure|class|def|abbrev|theorem|lemma|axiom)\s+"
        r"([A-Za-z_][A-Za-z0-9_']*)"
    )
    ns_pattern = re.compile(r"^\s*namespace\s+([A-Za-z_][A-Za-z0-9_.]*)\s*$")
    end_pattern = re.compile(r"^\s*end\s+([A-Za-z_][A-Za-z0-9_.]*)\s*$")
    section_pattern = re.compile(r"^\s*section(?:\s+([A-Za-z_][A-Za-z0-9_']*))?\s*$")

    for lean_file in sorted(formal_dir.rglob("*.lean")):
        if ".lake" in lean_file.parts:
            continue
        stack: list[tuple[str, str]] = []  # ("ns" | "sec", name)
        in_block_comment = 0
        for raw_line in lean_file.read_text(encoding="utf-8").splitlines():
            line = raw_line
            # Handle simple nested `/- ... -/` block comments
            cleaned = []
            i = 0
            while i < len(line):
                if in_block_comment == 0 and line[i : i + 2] == "--":
                    break
                if line[i : i + 2] == "/-":
                    in_block_comment += 1
                    i += 2
                    continue
                if in_block_comment > 0 and line[i : i + 2] == "-/":
                    in_block_comment -= 1
                    i += 2
                    continue
                if in_block_comment == 0:
                    cleaned.append(line[i])
                i += 1
            stmt = "".join(cleaned).strip()
            if not stmt:
                continue

            m_ns = ns_pattern.match(stmt)
            if m_ns:
                stack.append(("ns", m_ns.group(1)))
                continue

            m_sec = section_pattern.match(stmt)
            if m_sec:
                stack.append(("sec", m_sec.group(1) or ""))
                continue

            m_end = end_pattern.match(stmt)
            if m_end:
                target = m_end.group(1)
                if stack and stack[-1][1] == target:
                    stack.pop()
                continue
            if stmt == "end":
                if stack and stack[-1][0] == "sec":
                    stack.pop()
                continue

            m_decl = decl_pattern.match(stmt)
            if m_decl:
                name = m_decl.group(1)
                ns_parts = [val for kind, val in stack if kind == "ns" and val]
                fq = ".".join([*ns_parts, name]) if ns_parts else name
                decls.add(fq)

    return decls


def detect_cycles(nodes: set[str], edges: dict[str, list[str]]) -> list[list[str]]:
    """Checks DAG acyclicity via Kahn's algorithm; if cycles exist, extracts cycle paths."""
    in_degree = {u: 0 for u in nodes}
    dependents: dict[str, list[str]] = defaultdict(list)
    for node, reqs in edges.items():
        for req in reqs:
            if req in nodes:
                in_degree[node] += 1
                dependents[req].append(node)

    queue = deque([u for u, deg in sorted(in_degree.items()) if deg == 0])
    visited = 0
    while queue:
        u = queue.popleft()
        visited += 1
        for v in dependents[u]:
            in_degree[v] -= 1
            if in_degree[v] == 0:
                queue.append(v)

    if visited == len(nodes):
        return []

    # Extract concrete cycle(s) from remaining nodes
    remaining = {u for u, deg in in_degree.items() if deg > 0}
    state: dict[str, int] = {}  # 0 unvisited, 1 visiting, 2 done
    parent: dict[str, str] = {}
    cycles: list[list[str]] = []

    def dfs(u: str) -> None:
        state[u] = 1
        for req in edges.get(u, []):
            if req not in remaining:
                continue
            if state.get(req, 0) == 0:
                parent[req] = u
                dfs(req)
            elif state.get(req) == 1:
                cycle = [req, u]
                cur = u
                while cur in parent and parent[cur] != req:
                    cur = parent[cur]
                    cycle.append(cur)
                cycle.append(req)
                cycles.append(list(reversed(cycle)))
        state[u] = 2

    for node in sorted(remaining):
        if state.get(node, 0) == 0:
            dfs(node)
    return cycles


def main() -> int:
    errors: list[str] = []
    warnings: list[str] = []

    # 1. Load Core Registries
    epistemic_path = SCHEMA_DIR / "epistemic-types.yaml"
    traits_path = SCHEMA_DIR / "structural-traits.yaml"
    module_schema_path = SCHEMA_DIR / "module.schema.json"
    syllabus_path = SCHEMA_DIR / "syllabus.yaml"

    for required_file in (epistemic_path, traits_path, module_schema_path, syllabus_path):
        if not required_file.exists():
            print(f"[FATAL] Missing required schema file: {required_file.relative_to(ROOT)}")
            return 1

    epistemic_data = load_yaml(epistemic_path)
    traits_data = load_yaml(traits_path)
    module_schema = json.loads(module_schema_path.read_text(encoding="utf-8"))
    syllabus_data = load_yaml(syllabus_path)

    valid_epistemic_types = set(epistemic_data.get("types", {}).keys())
    valid_traits = set(traits_data.get("traits", {}).keys())

    # 2. Validate Syllabus Registry & Global Concept DAG
    syllabus_modules: dict[str, dict[str, Any]] = {}
    strata_list = syllabus_data.get("strata", [])
    if len(strata_list) != 7:
        errors.append(f"Expected 7 strata in schema/syllabus.yaml, found {len(strata_list)}.")

    for stratum in strata_list:
        s_slug = stratum["slug"]
        expected_prefix = STRATUM_PREFIX.get(s_slug)
        if not expected_prefix:
            errors.append(f"Unknown stratum slug in syllabus.yaml: {s_slug}")
            continue

        s_dir = CONTENT_DIR / s_slug
        if not (s_dir / "_index.md").exists():
            errors.append(f"Missing stratum index manifest: content/{s_slug}/_index.md")

        for part in stratum.get("parts", []):
            p_slug = part["slug"]
            for mod in part.get("modules", []):
                mod_id = mod["id"]
                if mod_id in syllabus_modules:
                    errors.append(f"Duplicate module ID in syllabus.yaml: {mod_id}")
                if not mod_id.startswith(expected_prefix):
                    errors.append(
                        f"Module {mod_id} in {s_slug} must start with '{expected_prefix}'."
                    )
                for et in mod.get("epistemic_types", []):
                    if et not in valid_epistemic_types:
                        errors.append(f"Syllabus module {mod_id} references unknown epistemic type '{et}'.")
                for tr in mod.get("traits", []):
                    if tr not in valid_traits:
                        errors.append(f"Syllabus module {mod_id} references unknown trait '{tr}'.")

                syllabus_modules[mod_id] = {
                    **mod,
                    "stratum": s_slug,
                    "part": p_slug,
                }

    # Check trait origin_module integrity
    for trait_id, trait_meta in traits_data.get("traits", {}).items():
        origin_mod = trait_meta.get("origin_module")
        if origin_mod not in syllabus_modules:
            errors.append(
                f"Trait {trait_id} declares origin_module '{origin_mod}' not present in syllabus.yaml."
            )

    # Check DAG prerequisite resolution & acyclicity across the entire syllabus
    dag_edges: dict[str, list[str]] = {}
    for mod_id, mod in syllabus_modules.items():
        reqs = mod.get("requires", [])
        dag_edges[mod_id] = reqs
        for req in reqs:
            if req == mod_id:
                errors.append(f"Module {mod_id} lists itself in `requires`.")
            elif req not in syllabus_modules:
                errors.append(f"Module {mod_id} requires non-existent module '{req}'.")

    cycles = detect_cycles(set(syllabus_modules.keys()), dag_edges)
    for cyc in cycles:
        errors.append(f"Cycle detected in Concept DAG: {' -> '.join(cyc)}")

    # 3. Collect Lean 4 Declarations & Validate Content Chapters
    lean_decls_found = collect_lean_declarations(FORMAL_DIR)
    validator = jsonschema.Draft202012Validator(module_schema)

    authored_modules: dict[str, Path] = {}
    if CONTENT_DIR.exists():
        for md_path in sorted(CONTENT_DIR.rglob("*.md")):
            if md_path.name == "_index.md":
                continue
            rel = md_path.relative_to(ROOT)
            fm, body = parse_markdown_frontmatter(md_path)
            if fm is None:
                errors.append(f"{rel}: Missing YAML frontmatter.")
                continue

            for schema_err in validator.iter_errors(fm):
                errors.append(f"{rel}: Schema error at {list(schema_err.path)}: {schema_err.message}")

            mod_id = fm.get("id")
            if not mod_id:
                continue

            if mod_id in authored_modules:
                errors.append(
                    f"Duplicate module file for ID '{mod_id}': {rel} and {authored_modules[mod_id]}"
                )
            authored_modules[mod_id] = rel

            if mod_id not in syllabus_modules:
                errors.append(f"{rel}: Module ID '{mod_id}' is not registered in schema/syllabus.yaml.")
            else:
                syl = syllabus_modules[mod_id]
                if fm.get("stratum") != syl["stratum"]:
                    errors.append(
                        f"{rel}: Stratum mismatch ('{fm.get('stratum')}' vs syllabus '{syl['stratum']}')."
                    )
                if fm.get("part") != syl["part"]:
                    errors.append(
                        f"{rel}: Part mismatch ('{fm.get('part')}' vs syllabus '{syl['part']}')."
                    )
                if set(fm.get("requires", [])) != set(syl.get("requires", [])):
                    errors.append(
                        f"{rel}: `requires` {fm.get('requires')} differs from syllabus {syl.get('requires')}."
                    )

            for et in fm.get("epistemic_types", []):
                if et not in valid_epistemic_types:
                    errors.append(f"{rel}: Unknown epistemic type '{et}'.")
            for tr in fm.get("traits", []):
                if tr not in valid_traits:
                    errors.append(f"{rel}: Unknown structural trait '{tr}'.")
            for req in fm.get("requires", []):
                if req not in syllabus_modules:
                    errors.append(f"{rel}: Unknown prerequisite '{req}'.")

            # Check Lean declaration anchors
            for ldecl in fm.get("lean_decls", []):
                if ldecl not in lean_decls_found:
                    errors.append(
                        f"{rel}: Referenced Lean declaration '{ldecl}' not found in formal/**/*.lean."
                    )

            # Check Compute file anchors
            for cref in fm.get("compute_refs", []):
                cref_file = cref.split(":", 1)[0]
                if not (COMPUTE_DIR / cref_file).exists() and not (ROOT / cref_file).exists():
                    errors.append(f"{rel}: Referenced compute path '{cref_file}' does not exist.")

            # Section anatomy & epistemic hygiene checks for authored/verified modules
            if fm.get("status") in ("authored", "verified"):
                for heading in REQUIRED_AUTHORED_HEADINGS:
                    if heading not in body:
                        errors.append(
                            f"{rel}: Missing mandatory heading prefix '{heading}' for status={fm['status']}."
                        )
                if fm.get("lean_decls") or fm.get("compute_refs"):
                    if "## Formal & Computational Anchors" not in body:
                        errors.append(
                            f"{rel}: Declares lean_decls/compute_refs but lacks '## Formal & Computational Anchors'."
                        )

                ep_families = {et.split("::")[0] for et in fm.get("epistemic_types", [])}
                if "Empirical" in ep_families and "Regime of Validity" not in body:
                    errors.append(
                        f"{rel}: Empirical::* module must include an explicit 'Regime of Validity' disclosure."
                    )
                if "Normative" in ep_families and "Agent" not in body:
                    errors.append(
                        f"{rel}: Normative::* module must declare an explicit Agent/Institutional signature."
                    )

    # 4. Check MASTER_SYLLABUS.md synchronization
    master_syl_doc = DOCS_DIR / "MASTER_SYLLABUS.md"
    if not master_syl_doc.exists():
        warnings.append("docs/MASTER_SYLLABUS.md not yet generated.")
    else:
        ms_text = master_syl_doc.read_text(encoding="utf-8")
        missing_in_doc = [mid for mid in syllabus_modules if f"`{mid}`" not in ms_text]
        if missing_in_doc:
            errors.append(
                f"docs/MASTER_SYLLABUS.md is missing {len(missing_in_doc)} module IDs from syllabus.yaml "
                f"(first 5: {missing_in_doc[:5]})."
            )

    # 5. Summary Output
    total_edges = sum(len(v) for v in dag_edges.values())
    print("=== Lex-Naturalis Corpus Validation Report ===")
    print(f"  Epistemic Types Registered : {len(valid_epistemic_types)}")
    print(f"  Structural Traits Registered: {len(valid_traits)}")
    print(f"  Syllabus Modules (7 Strata) : {len(syllabus_modules)}")
    print(f"  Global DAG Dependency Edges : {total_edges}")
    print(f"  Authored Content Chapters   : {len(authored_modules)}")
    print(f"  Lean 4 Declarations Indexed : {len(lean_decls_found)}")

    for w in warnings:
        print(f"  [WARN]  {w}")
    for e in errors:
        print(f"  [ERROR] {e}")

    if errors:
        print(f"\nFAILED with {len(errors)} error(s).")
        return 1

    print("\nPASSED: Typed Taxonomic DAG is acyclic, schema-valid, and anchor-consistent.")
    return 0


if __name__ == "__main__":
    sys.exit(main())
