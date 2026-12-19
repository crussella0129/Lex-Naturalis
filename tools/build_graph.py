#!/usr/bin/env python3
"""
Lex-Naturalis Graph & Syllabus Compiler (`tools/build_graph.py`)

Compiles from `schema/syllabus.yaml`, `schema/epistemic-types.yaml`,
`schema/structural-traits.yaml`, and authored chapters in `content/`:
1. `docs/MASTER_SYLLABUS.md` — Complete 7-stratum human-readable master syllabus with
   prerequisite links, epistemic types, structural traits, and verification flags.
2. `docs/CONCEPT_GRAPH.md` — Topological DAG analysis, depth-layer curriculum map,
   and cross-stratum Structural Trait Matrix.
3. Stratum `_index.md` manifests under `content/01-...` through `content/07-...`
   when `--sync-indices` is passed.
"""

from __future__ import annotations

import argparse
from collections import defaultdict, deque
from pathlib import Path
from typing import Any

import yaml

ROOT = Path(__file__).resolve().parent.parent
SCHEMA_DIR = ROOT / "schema"
CONTENT_DIR = ROOT / "content"
DOCS_DIR = ROOT / "docs"


def load_yaml(path: Path) -> Any:
    with path.open("r", encoding="utf-8") as f:
        return yaml.safe_load(f)


def parse_frontmatter_status(md_path: Path) -> str | None:
    text = md_path.read_text(encoding="utf-8")
    if not text.startswith("---"):
        return None
    lines = text.splitlines()
    for idx in range(1, len(lines)):
        if lines[idx].strip() == "---":
            fm = yaml.safe_load("\n".join(lines[1:idx]))
            return fm.get("status") if isinstance(fm, dict) else None
    return None


def compute_topological_depths(modules: dict[str, dict[str, Any]]) -> dict[str, int]:
    in_degree = {mid: len(m.get("requires", [])) for mid, m in modules.items()}
    dependents: dict[str, list[str]] = defaultdict(list)
    for mid, m in modules.items():
        for req in m.get("requires", []):
            dependents[req].append(mid)

    depths = {mid: 0 for mid, deg in in_degree.items() if deg == 0}
    queue = deque(sorted(depths.keys()))

    while queue:
        u = queue.popleft()
        for v in dependents[u]:
            depths[v] = max(depths.get(v, 0), depths[u] + 1)
            in_degree[v] -= 1
            if in_degree[v] == 0:
                queue.append(v)
    return depths


def discover_authored_files() -> dict[str, tuple[Path, str]]:
    found: dict[str, tuple[Path, str]] = {}
    if not CONTENT_DIR.exists():
        return found
    for md_path in sorted(CONTENT_DIR.rglob("*.md")):
        if md_path.name == "_index.md":
            continue
        text = md_path.read_text(encoding="utf-8")
        if not text.startswith("---"):
            continue
        lines = text.splitlines()
        for idx in range(1, len(lines)):
            if lines[idx].strip() == "---":
                fm = yaml.safe_load("\n".join(lines[1:idx]))
                if isinstance(fm, dict) and "id" in fm:
                    found[fm["id"]] = (md_path.relative_to(ROOT), fm.get("status", "draft"))
                break
    return found


def render_master_syllabus(
    syllabus: dict[str, Any],
    authored: dict[str, tuple[Path, str]],
    depths: dict[str, int],
) -> str:
    lines: list[str] = [
        f"# Lex-Naturalis — Master {len(syllabus['strata'])}-Stratum Syllabus",
        "",
        "This document is compiled from [schema/syllabus.yaml](file:///c:/Users/charl/Lex-Naturalis/schema/syllabus.yaml) and synchronized with authored chapters under `content/`. Every module listed below participates in the global **Typed Taxonomic DAG** validated by `tools/validate_corpus.py`.",
        "",
        "## Verification & Status Legend",
        "- **Status**: `authored` / `verified` (full `T0`–`T4` prose live in `content/`), `planned` (registered in global DAG awaiting prose).",
        "- **Verification Mode**:",
        "  - `prose + lean4`: Rigorous exposition paired with machine-checked **Lean 4** formalization in `formal/`.",
        "  - `prose + compute`: Rigorous derivations paired with reproducible numerical simulation / solver in `compute/`.",
        "  - `prose + lean4 + compute`: Both machine-checked deductive core and computational realization.",
        "  - `prose`: Complete deductive proofs or analytical derivations, sharpness counterexamples, and `T1`–`T4` exercises.",
        "",
        "---",
        "",
    ]

    for stratum in syllabus["strata"]:
        s_num = stratum["number"]
        s_title = stratum["title"]
        s_slug = stratum["slug"]
        s_desc = stratum["description"].strip()
        lines.append(f"## Stratum {s_num}: {s_title} (`{s_slug}`)")
        lines.append("")
        lines.append(s_desc)
        lines.append("")

        for part in stratum["parts"]:
            p_title = part["title"]
            p_slug = part["slug"]
            lines.append(f"### {p_title} (`{p_slug}`)")
            lines.append("")
            lines.append("| Module ID | Title | DAG Depth | Status | Verification | Epistemic Types | Structural Traits | Prerequisites (`requires`) |")
            lines.append("| :--- | :--- | :---: | :---: | :---: | :--- | :--- | :--- |")

            for mod in part["modules"]:
                mid = mod["id"]
                title = mod["title"]
                depth = depths.get(mid, 0)
                if mid in authored:
                    rel_path, st = authored[mid]
                    rel_posix = rel_path.as_posix()
                    title_cell = f"[{title}](file:///c:/Users/charl/Lex-Naturalis/{rel_posix})"
                    status_cell = f"**{st}**"
                else:
                    title_cell = title
                    status_cell = "planned"

                verif = f"`{mod.get('verification', 'prose')}`"
                ep_cell = ", ".join(f"`{e}`" for e in mod.get("epistemic_types", []))
                tr_list = mod.get("traits", [])
                tr_cell = ", ".join(f"`{t}`" for t in tr_list) if tr_list else "—"
                req_list = mod.get("requires", [])
                req_cell = ", ".join(f"`{r}`" for r in req_list) if req_list else "*(Root)*"

                lines.append(
                    f"| `{mid}` | {title_cell} | `D{depth}` | {status_cell} | {verif} | {ep_cell} | {tr_cell} | {req_cell} |"
                )
            lines.append("")
            for mod in part["modules"]:
                lines.append(f"- **`{mod['id']}`** (*T0–T4 Scope*): {mod['scope'].strip()}")
            lines.append("")

    return "\n".join(lines).rstrip() + "\n"


def render_concept_graph(
    syllabus: dict[str, Any],
    traits_reg: dict[str, Any],
    authored: dict[str, tuple[Path, str]],
    depths: dict[str, int],
) -> str:
    modules: dict[str, dict[str, Any]] = {}
    stratum_counts: dict[str, dict[str, int]] = {}
    verif_counts: dict[str, int] = defaultdict(int)

    for stratum in syllabus["strata"]:
        s_key = f"{stratum['number']}. {stratum['title']}"
        mods_in_s = 0
        auth_in_s = 0
        for part in stratum["parts"]:
            for mod in part["modules"]:
                mid = mod["id"]
                modules[mid] = {**mod, "stratum_title": s_key, "stratum_slug": stratum["slug"]}
                mods_in_s += 1
                verif_counts[mod.get("verification", "prose")] += 1
                if mid in authored:
                    auth_in_s += 1
        stratum_counts[s_key] = {"total": mods_in_s, "authored": auth_in_s}

    total_edges = sum(len(m.get("requires", [])) for m in modules.values())
    max_depth = max(depths.values()) if depths else 0

    lines: list[str] = [
        "# Lex-Naturalis — Global Concept Graph & Structural Trait Matrix",
        "",
        "Auto-generated by `tools/build_graph.py` from [schema/syllabus.yaml](file:///c:/Users/charl/Lex-Naturalis/schema/syllabus.yaml) and [schema/structural-traits.yaml](file:///c:/Users/charl/Lex-Naturalis/schema/structural-traits.yaml).",
        "",
        "## 1. Corpus Overview",
        "",
        f"- **Total Canonical Modules**: `{len(modules)}` across {len(syllabus['strata'])} Ontological Strata",
        f"- **Authored Full-Depth (`T0`–`T4`) Modules**: `{len(authored)}`",
        f"- **Global Prerequisite Edges**: `{total_edges}` (verified acyclic)",
        f"- **Maximum Topological Derivation Depth**: `D{max_depth}` (from primitive syntax `D0` to PhD multi-domain capstones)",
        f"- **Verification Distribution**: "
        + ", ".join(f"`{k}`: {v}" for k, v in sorted(verif_counts.items())),
        "",
        "| Ontological Stratum | Planned + Authored Modules | Authored (`T0`–`T4`) |",
        "| :--- | :---: | :---: |",
    ]
    for s_key, stats in stratum_counts.items():
        lines.append(f"| **{s_key}** | {stats['total']} | {stats['authored']} |")

    lines.extend(
        [
            "",
            "---",
            "",
            "## 2. Topological Derivation Layers (`D0` → Capstone Frontier)",
            "",
            "Every module at depth `Dk` depends solely on modules at depths `< Dk`, with at least one prerequisite at `D(k-1)`.",
            "",
        ]
    )

    by_depth: dict[int, list[str]] = defaultdict(list)
    for mid, d in sorted(depths.items(), key=lambda kv: (kv[1], kv[0])):
        by_depth[d].append(mid)

    for d in range(max_depth + 1):
        mids = by_depth.get(d, [])
        formatted = ", ".join(f"`{m}`" for m in mids)
        lines.append(f"- **Depth `D{d}`** ({len(mids)} modules): {formatted}")

    lines.extend(
        [
            "",
            "---",
            "",
            "## 3. Cross-Stratum Structural Trait Matrix (Typeclass Instantiations)",
            "",
            "Each **Structural Trait** is defined once at its `origin_module` and instantiated across downstream disciplines, replacing informal metaphors with shared formal interfaces.",
            "",
            "| Structural Trait | Origin Module | Implementing Modules Across Strata |",
            "| :--- | :--- | :--- |",
        ]
    )

    trait_impls: dict[str, list[str]] = defaultdict(list)
    for mid, mod in modules.items():
        for tr in mod.get("traits", []):
            trait_impls[tr].append(mid)

    for tr_id, tr_meta in traits_reg.get("traits", {}).items():
        impl_str = ", ".join(f"`{m}`" for m in trait_impls.get(tr_id, [])) or "—"
        lines.append(
            f"| **`{tr_id}`** — {tr_meta['title']} | `{tr_meta['origin_module']}` | {impl_str} |"
        )

    lines.append("")
    return "\n".join(lines)


def sync_stratum_indices(
    syllabus: dict[str, Any],
    authored: dict[str, tuple[Path, str]],
    depths: dict[str, int],
) -> None:
    for stratum in syllabus["strata"]:
        s_slug = stratum["slug"]
        s_dir = CONTENT_DIR / s_slug
        s_dir.mkdir(parents=True, exist_ok=True)

        lines = [
            f"# Stratum {stratum['number']}: {stratum['title']}",
            "",
            stratum["description"].strip(),
            "",
            "## Parts & Canonical Modules",
            "",
        ]
        for part in stratum["parts"]:
            p_dir = s_dir / part["slug"]
            p_dir.mkdir(parents=True, exist_ok=True)
            lines.append(f"### {part['title']} (`{part['slug']}`)")
            lines.append("")
            for mod in part["modules"]:
                mid = mod["id"]
                d = depths.get(mid, 0)
                verif = mod.get("verification", "prose")
                if mid in authored:
                    rel_path, st = authored[mid]
                    rel_from_stratum = rel_path.relative_to(Path("content") / s_slug).as_posix()
                    lines.append(
                        f"- **[{mod['title']}]({rel_from_stratum})** (`{mid}`, `D{d}`, status: `{st}`, `{verif}`) — {mod['scope'].strip()}"
                    )
                else:
                    lines.append(
                        f"- **{mod['title']}** (`{mid}`, `D{d}`, status: `planned`, `{verif}`) — {mod['scope'].strip()}"
                    )
            lines.append("")

        (s_dir / "_index.md").write_text("\n".join(lines).rstrip() + "\n", encoding="utf-8")


def main() -> None:
    parser = argparse.ArgumentParser(description="Compile Lex-Naturalis syllabus and concept graph.")
    parser.add_argument(
        "--sync-indices",
        action="store_true",
        help="Generate/update _index.md manifests and part folders across all ontological strata.",
    )
    args = parser.parse_args()

    syllabus = load_yaml(SCHEMA_DIR / "syllabus.yaml")
    traits_reg = load_yaml(SCHEMA_DIR / "structural-traits.yaml")

    modules: dict[str, dict[str, Any]] = {}
    for stratum in syllabus["strata"]:
        for part in stratum["parts"]:
            for mod in part["modules"]:
                modules[mod["id"]] = mod

    depths = compute_topological_depths(modules)
    authored = discover_authored_files()

    if args.sync_indices:
        sync_stratum_indices(syllabus, authored, depths)

    DOCS_DIR.mkdir(parents=True, exist_ok=True)
    (DOCS_DIR / "MASTER_SYLLABUS.md").write_text(
        render_master_syllabus(syllabus, authored, depths), encoding="utf-8"
    )
    (DOCS_DIR / "CONCEPT_GRAPH.md").write_text(
        render_concept_graph(syllabus, traits_reg, authored, depths), encoding="utf-8"
    )
    print(
        f"Compiled MASTER_SYLLABUS.md and CONCEPT_GRAPH.md "
        f"({len(modules)} modules, {len(authored)} authored, max depth D{max(depths.values()) if depths else 0})."
    )


if __name__ == "__main__":
    main()
