# Stratum III: Computation & Information

Formalizes what can be computed, communicated, verified, stored, and optimized under bounded physical and abstract resources—bridging logical syntax with algorithms, complexity barriers, computer systems, entropy, and cryptography.

## Parts & Canonical Modules

### Part 01 — Computability & Computational Complexity (`01-computability-and-complexity`)

- **Automata, Turing Machines, Lambda Calculus, and Undecidability** (`comp.computability-and-turing`, `D5`, status: `planned`, `prose + lean4`) — Chomsky hierarchy, finite/pushdown automata, Turing machines, untyped lambda calculus, Church-Turing thesis, halting problem, Rice's theorem, Turing degrees, and oracle relativization.
- **Computational Complexity: Time, Space, Hierarchy, and Completeness** (`comp.complexity-classes-and-reductions`, `D9`, status: `planned`, `prose`) — Time/space hierarchy theorems, P, NP, coNP, Cook-Levin, PSPACE, polynomial hierarchy, BPP/derandomization, PCP theorem, inapproximability, TFNP/PPAD, and P vs. NP barriers (relativization, natural proofs, algebrization).
- **Circuit Complexity, Communication Complexity, and Proof Complexity** (`comp.circuit-communication-and-proof-complexity`, `D10`, status: `planned`, `prose`) — AC0/TC0/NC/P-poly lower bounds, Razborov-Smolensky, Yao communication model, discrepancy/rank/information complexity, resolution/Frege/SOS proof complexity, and meta-complexity.
- **Quantum Computation, Quantum Algorithms, and BQP/QMA Complexity** (`comp.quantum-computation-and-complexity`, `D10`, status: `planned`, `prose`) — Qubits, unitary circuits, quantum channels, Deutsch-Jozsa, Shor factoring, Grover optimality, Hamiltonian simulation, quantum error correction, stabilizer codes, BQP, QMA, and MIP* = RE overview.

### Part 02 — Algorithms, Optimization, Programming Languages & Systems (`02-algorithms-optimization-languages-and-systems`)

- **Discrete Algorithm Design, Network Flows, and Approximation** (`comp.discrete-algorithms-and-network-optimization`, `D10`, status: `planned`, `prose + compute`) — Divide-and-conquer, dynamic programming, greedy matroid optimization, max-flow/min-cut duality, matchings, spectral graph algorithms, and parameterized/LP-rounding approximation.
- **Convex Analysis, Duality, and Continuous Optimization Algorithms** (`comp.convex-and-continuous-optimization`, `D9`, status: `planned`, `prose + compute`) — Convex sets/functions, subgradients, Legendre-Fenchel conjugacy, Slater & KKT duality, conic/SDP programming, Nesterov accelerated first-order methods, interior-point methods, mirror descent, and non-convex saddle-escape.
- **Randomized, Streaming, and Consensus/Distributed Algorithms** (`comp.randomized-and-distributed-algorithms`, `D11`, status: `planned`, `prose + compute`) — Hashing, sketching, streaming lower bounds, Markov chain Monte Carlo mixing, epistemic common-knowledge impossibility (coordinated attack), FLP impossibility, Paxos/Raft/Byzantine consensus, and CAP tradeoffs.
- **Programming Language Semantics, Type Systems, and Formal Verification** (`comp.programming-languages-and-verification`, `D6`, status: `planned`, `prose + lean4`) — Small/big-step operational semantics, Scott domain denotational semantics, progress & preservation, linear/effect/refinement types, Hoare & separation logic, abstract interpretation, and LTL/CTL model checking.
- **Computer Architecture, Compilers, Operating Kernels, and Relational Systems** (`comp.computer-architecture-compilers-and-databases`, `D12`, status: `planned`, `prose + compute`) — Digital boolean synthesis, ISA/pipelining/memory-hierarchy Roofline bounds, SIMD/GPU parallelism, SSA compiler optimization, virtual-memory/concurrency kernels, Codd relational algebra, and serializable ACID transaction recovery.

### Part 03 — Information Theory, Coding & Cryptography (`03-information-coding-and-cryptography`)

- **Shannon Information Theory: Entropy, Mutual Information, and Capacity** (`comp.shannon-information-theory`, `D10`, status: `planned`, `prose + compute`) — Entropy, KL divergence, mutual information, Fano and data-processing inequalities, Asymptotic Equipartition Property, noisy-channel coding theorem, Gaussian water-filling, and network information theory.
- **Error-Correcting Codes, Rate-Distortion, and Capacity-Achieving Codes** (`comp.coding-theory-and-rate-distortion`, `D11`, status: `planned`, `prose + compute`) — Hamming/Singleton/Gilbert-Varshamov bounds, Reed-Solomon algebraic codes, factor-graph LDPC belief propagation, Arikan polar codes, and lossy rate-distortion variational bounds.
- **Kolmogorov Complexity, Algorithmic Randomness, and Minimum Description Length** (`comp.kolmogorov-and-algorithmic-information`, `D11`, status: `planned`, `prose`) — Invariance theorem, uncomputability of K(x), Martin-Löf randomness, Solomonoff universal induction, Levin search, and MDL statistical inference.
- **Modern Cryptography, Lattice Hardness, and Zero-Knowledge Proofs** (`comp.cryptography-and-zero-knowledge`, `D11`, status: `planned`, `prose`) — One-way functions, pseudorandomness, semantic security, signatures, LWE/post-quantum lattice cryptography, fully homomorphic encryption, MPC, and interactive/SNARK zero-knowledge proof systems.
