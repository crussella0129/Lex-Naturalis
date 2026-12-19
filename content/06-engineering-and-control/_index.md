# Stratum VI: Engineering & Cyber-Physical Systems

Synthesizes mathematical dynamics, information bounds, and physical/chemical/biological principles into stable, robust, optimal, and physically realizable feedback, communication, semiconductor, thermo-fluid, process, robotic, and safety-critical architectures.

## Parts & Canonical Modules

### Part 01 — Signals, Stability & Optimal/Robust Control (`01-signals-dynamics-and-control`)

- **Signals, Linear Systems, Sampling Theory, and Spectral Processing** (`eng.signals-systems-and-spectral-design`, `D11`, status: `planned`, `prose + compute`) — Continuous/discrete convolution, Laplace and Z transforms, Nyquist-Shannon sampling, uncertainty principles, filter synthesis, multirate wavelets, and compressed sensing recovery.
- **Linear & Nonlinear State-Space Systems, Controllability, and Lyapunov Stability** (`eng.state-space-and-lyapunov-stability`, `D12`, status: `planned`, `prose + compute`) — Kalman controllability/observability decomposition, pole placement, Bode sensitivity waterbed integral, Lyapunov direct/indirect methods, LaSalle invariance, passivity/dissipativity, input-to-state stability, and control barrier functions.
- **Optimal Control: LQR, Pontryagin Maximum Principle, and Hamilton-Jacobi-Bellman** (`eng.optimal-control-pontryagin-and-hjb`, `D13`, status: `planned`, `prose + compute`) — Dynamic programming principle, HJB PDE and viscosity solutions, Riccati LQR synthesis, Pontryagin symplectic costate equations, bang-bang/singular arcs, and receding-horizon Model Predictive Control (MPC).
- **Robust H-Infinity Control, Stochastic LQG, and Adaptive System Synthesis** (`eng.robust-adaptive-and-stochastic-control`, `D14`, status: `planned`, `prose + compute`) — Small-gain theorem, H2/H-infinity norm minimization, structured singular value mu, LQG separation principle and LQG robustness failure (Doyle), stochastic HJB, adaptive Lyapunov control, and online regret-optimal control.

### Part 02 — Filtering, System Identification & Communication Networks (`02-estimation-identification-and-communications`)

- **State Estimation, Kalman/Particle Filtering, and System Identification** (`eng.kalman-nonlinear-filtering-and-identification`, `D13`, status: `planned`, `prose + compute`) — Kalman-Bucy filter & control-estimation duality, Kushner-Stratonovich/Zakai nonlinear filtering SPDEs, EKF/UKF, sequential Monte Carlo particle filters, persistent excitation, and subspace/non-asymptotic system identification.
- **Wireless/Optical Physical Layer, Queuing Theory, and Network Control** (`eng.communication-systems-and-network-engineering`, `D12`, status: `planned`, `prose + compute`) — Modulation, MIMO fading channels, queuing Markov networks (Jackson, Little, Kingman), max-weight backpressure routing, and Kelly primal-dual congestion control.

### Part 03 — Physical, Process, Robotic & Cyber-Physical Engineering (`03-physical-process-robotic-and-cyber-physical-systems`)

- **Circuit Network Topology, Electromagnetics, and Semiconductor Device Physics** (`eng.electrical-and-semiconductor-systems`, `D15`, status: `planned`, `prose`) — Tellegen's matroid/graph power theorem, port-Hamiltonian physical networks, transmission lines, p-n/MOSFET solid-state drift-diffusion & quantum transport, CMOS energy-delay scaling, and Landauer thermodynamic computing bounds.
- **Structural Finite Elements, Chemical/Bio Process Systems, and Energy Engineering** (`eng.thermo-fluid-chemical-and-structural-design`, `D16`, status: `planned`, `prose + compute`) — Galerkin Finite Element Method (Céa's lemma), topology optimization, exergy destruction analysis, heat/mass transfer correlations, CSTR/PFR chemical & bioreactor stability, and electrochemical energy storage.
- **Robotics: SE(3) Lie Kinematics, Multi-Body Contact Dynamics, and Motion Planning** (`eng.robotics-kinematics-dynamics-and-planning`, `D14`, status: `planned`, `prose + compute`) — Product-of-exponentials screw kinematics on SE(3), Newton-Euler/Lagrangian Featherstone O(n) algorithms, hybrid contact/complementarity dynamics, SLAM factor graphs, and sampling/trajectory optimization planning.
- **Hybrid Cyber-Physical Systems, Formal Safety Synthesis, and Fault Tolerance** (`eng.cyber-physical-and-fault-tolerant-systems`, `D15`, status: `planned`, `prose + lean4`) — Hybrid automata, Platzer differential dynamic logic, reachability & barrier-certificate synthesis, temporal-logic reactive synthesis, real-time scheduling, and Byzantine/physical fault resilience.
