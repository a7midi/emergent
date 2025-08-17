README.md
Emergent — A Deterministic Causal‑Site Numerical Suite

Emergent is a research‑grade, deterministic Python suite that builds and tests a finite “causal site” model 
𝐶
𝑛
=
(
𝑉
𝑛
,
→
)
C
n
	​

=(V
n
	​

,→) and several of its continuum‑limit diagnostics. It provides a reproducible CLI, a clean Python API, and a comprehensive test suite that numerically verifies the core oracles from the attached papers (spectral gaps, entropy identities, CHSH/Tsirelson, Born rule, geometric/“Einstein” witnesses, RG plumbing, calibration, and a discrete extremum over 
(
𝑞
,
𝑅
)
(q,R)). 

TL;DR — install the package, run a few emergent ... commands to generate sites and compute diagnostics, and use the tests as executable documentation of the theory.

Contents

Quick install

CLI quickstart

Python API quickstart

Module map & what each piece does

Determinism & reproducibility

Performance & safe parameter choices

Verification tests (what we check)

Notebooks

Troubleshooting

License & citation

Quick install

Requirements

Python 3.11–3.13 (tested on 3.13)

OS: Linux, macOS, or Windows

Dependencies: numpy, scipy, networkx, typer, rich, pytest (+ optional: hypothesis)

Create a virtual environment and install:

# (macOS/Linux)
python -m venv .venv
source .venv/bin/activate

# (Windows PowerShell)
python -m venv .venv
.venv\Scripts\Activate.ps1

# Install the package in editable mode
pip install -e .


Run the test suite (fast):

pytest -q


The suite includes unit, property, and oracle tests that exercise the full pipeline (see Verification tests below). The CLI entry points are defined in src/emergent/cli.py. 

CLI quickstart

The CLI exposes small, fast demos of the major checks.

# Entropy (static observer entropy over ticks)
emergent entropy --layers 4 --nodes 3 --q 2 --r 3 --ticks 4 --observer-depth 2 --seed 1

# CHSH (classical bound saturation, Tsirelson respected)
emergent chsh --layers 4 --nodes 3 --r 3 --seed 10

# Geometric diagnostics (dimension & curvature by radius)
emergent lorentz --layers 12 --nodes 20 --r 5 --seed 42

# Discrete extremum over (q,R)
emergent extremum --qmin 2 --qmax 12 --rmin 1 --rmax 8


These commands generate a random graded DAG (finite causal site), compute the requested observable(s), and print human‑readable tables. See the source for options and defaults. 

Python API quickstart

Create a site, compute metrics, measures, evolve one tick, and read spectral constants:

import numpy as np
from emergent.poset import CausalSite
from emergent.metric import get_path_length, get_alexandrov_interval
from emergent.measure import SiteMeasure
from emergent.update import deterministic_update, sum_mod_q_rule
from emergent.spectral import get_spectral_constants

# 1) Generate a causal site
rng = np.random.default_rng(42)
site = CausalSite.generate(n_layers=6, nodes_per_layer=8, R=4, edge_prob=0.6, rng=rng)

# 2) Metrics / Alexandrov set
d_0_5 = get_path_length(site, site.nodes[0], site.nodes[5])
interval = get_alexandrov_interval(site, site.nodes[0], site.nodes[10])

# 3) Depth‑weighted site measure
mu = SiteMeasure(site, q=6)
p0 = mu.prob(site.nodes[0])

# 4) Deterministic update (1 tick)
q = 6
config0 = {n: int(rng.integers(q)) for n in site.nodes}
config1 = deterministic_update(site, config0, q, rule=sum_mod_q_rule)

# 5) Spectral constants (guarded domain)
consts = get_spectral_constants(q=6, R=4)  # returns {"delta", "l_gap", "k_gap"}


CausalSite.generate(...) builds a finite graded DAG with out-degree ≤ R-1. 

get_path_length, get_alexandrov_interval implement shortest‑path distance and Alexandrov sets. 

SiteMeasure(site, q) implements depth‑weighted node probabilities. 

deterministic_update applies the tag‑fusion rule in topological order. 

get_spectral_constants(q,R) returns 
𝛿
=
𝑞
−
1
𝑞
+
𝑅
−
1
δ=
q+R−1
q−1
	​

, L‑gap 
1
−
𝛿
1−δ, K‑gap 
1
−
𝛿
1−
δ
	​

 and raises for 
𝑞
≤
𝑅
−
1
q≤R−1. 

Module map & what each piece does

Files are under src/emergent/… unless noted. Tests live in tests/.

M01 – poset.py: CausalSite core. Finite, acyclic, graded site; constructor + generate, truncate_to_depth, to_networkx(). Precomputes predecessors for speed. 

Tests: acyclicity, grading, out‑degree bound, truncation. 

M02 – metric.py: BFS shortest‑path distance 
𝑑
(
𝑢
,
𝑣
)
d(u,v), symmetrized radius 
𝑟
(
𝑢
,
𝑣
)
=
max
⁡
{
𝑑
(
𝑢
,
𝑣
)
,
𝑑
(
𝑣
,
𝑢
)
}
r(u,v)=max{d(u,v),d(v,u)}, past/future cones, and Alexandrov intervals 
𝐼
+
(
𝑝
)
∩
𝐼
−
(
𝑞
)
I
+
(p)∩I
−
(q). 

Tests: triangle inequality for 
𝑟
r, Alexandrov intervals, truncation compatibility. 

M03 – measure.py: Depth‑weighted site measure 
𝜇
𝑛
μ
n
	​

 and a simple configuration measure scaffold. Basis for Kolmogorov consistency checks. 

Tests: node probabilities on a toy site; Kolmogorov projective limit across truncations. 

M04 – update.py: One‑tick deterministic tag‑fusion 
𝑇
T (Koopman 
𝐾
K, Transfer 
𝐿
L exercise via vectorized tests). 

Tests: expected one‑tick state and the 
𝐾
K–
𝐿
L adjoint property via preimage sums. 

M05 – spectral.py: Phase eigen‑basis on site space, μ‑orthogonal peripheral projector, and explicit constants 
𝛿
,
1
−
𝛿
,
1
−
𝛿
δ,1−δ,1−
δ
	​

. Guard: requires 
𝑞
>
𝑅
−
1
q>R−1. 

Tests: δ/gap formulas + guard; projector idempotency and μ‑Hermiticity. 

M06 – entropy.py: Observer entropy 
𝑆
𝑡
=
log
⁡
2
∣
fiber
∣
S
t
	​

=log
2
	​

∣fiber∣ + utilities to enumerate the microstate fiber (for small demos only). See performance notes. 

Tests: static level matches 
∣
𝐻
∣
log
⁡
2
𝑞
∣H∣log
2
	​

q; increments zero in this finite demo model. 

M07 – chsh.py: CHSH experiment on cylinder events; parity observables; causally consistent fibers for a given observation; respects Tsirelson and saturates classical 2 in the demo. 

Tests: spacelike separation detection; bound verification and classical saturation 
𝑆
=
2
S=2. 

M08 – geom.py: Myrheim–Meyer dimension estimator; Benincasa–Dowker discrete curvature; balls by directed distance; curvature stats. 

Tests: curvature on a toy site; near‑flat mean curvature and variance stabilization with scale. 

M09 – born.py: Finite configuration Hilbert space, cyclic Born vector 
Ψ
Ψ, and cylinder event projectors; verifies 
⟨
Ψ
,
𝑃
𝐸
Ψ
⟩
=
𝜇
(
𝐸
)
⟨Ψ,P
E
	​

Ψ⟩=μ(E). 

Tests: normalization + two cylinder events, matching classical probabilities. 

M10 – gauge.py: Symbolic Standard Model content as left‑handed Weyl fields and anomaly checks (U(1)
3
3
, grav
2
2
–U(1), SU(2)
2
2
–U(1), SU(3)
2
2
–U(1)). 

Tests: field content multiplicities and vanishing anomalies (1 and 3 generations). 

M11 – gravity.py: Local coupling 
𝑔
=
𝜅
/
𝜌
m
e
m
g=κ/ρ
mem
	​

 per edge and block averages as an “Einstein witness” (convergence/stability with scale). 

Tests: single‑edge check, block‑scale stabilization of averaged 
𝑔
g. 

M12 – rg.py: 3rd‑order truncated β for a minimal coupling vector; integrates flows between scales (RK45/LSODA). Uses spectral δ to set auxiliary constants. 

Tests: term‑level coefficient check and solver‑agreement stability. 

M13 – calibration.py: Forward/inverse calibration between lattice parameters and physical constants; Jacobian for local diffeomorphism test. 

Tests: round‑trip equality and non‑singular Jacobian. 

M14 – extremum.py: Phenomenological 
𝑆
∞
(
𝑞
,
𝑅
)
S
∞
	​

(q,R) with a unique discrete maximizer; helper to scan and report 
(
𝑞
\*
,
𝑅
\*
)
(q
\*
,R
\*
). 

Tests: uniqueness vs neighbors and rule‑out at boundary 
𝑞
=
𝑅
+
2
q=R+2. 

M15 – cli.py: Typer‑based CLI for the demos above (entropy, chsh, lorentz, extremum). Pretty tables via Rich. 

Determinism & reproducibility

Seeded RNG everywhere: site generation and random choices use numpy.random.Generator(seed) so runs are stable. CLI subcommands accept a --seed flag and echo parameters. 

Tests as oracles: each test fixes seeds/params and asserts theory‑level invariants numerically (see next section). This makes the repo self‑verifying.

Performance & safe parameter choices

Some routines can enumerate configuration fibers (e.g., entropy microstates; CHSH hidden‑source scans). Enumeration scales like 
𝑞
∣
hidden
∣
q
∣hidden∣
; keep demos small to avoid memory blow‑ups:

Prefer layers ≤ 6, nodes ≤ 6, q ≤ 3 for enumeration‑based demos.

The CHSH helper constructs causally consistent fibers from sources to the observed node; use small sources / small 
𝑞
q. 

The entropy module’s get_microstate_fiber is for tiny cases only; the tests use static identities that do not require large enumerations. 

Spectral guard: the declared contraction/gap formulas are used only when 
𝑞
>
𝑅
−
1
q>R−1. Calling get_spectral_constants(q,R) with 
𝑞
≤
𝑅
−
1
q≤R−1 raises ValueError by design. Plan runs accordingly. 

Verification tests (what we check)

Run all tests with pytest -q. Key oracles:

Poset structure: DAG, grading, out‑degree bound, truncation. 

Metrics & Alexandrov: triangle inequality for 
𝑟
r; interval construction; truncation compatibility. 

Measure & projective limit: node probabilities; Kolmogorov consistency across truncations. 

Update 
𝑇
T, Koopman/Transfer: expected one‑tick state; 
𝐾
𝑓
,
𝑔
Kf,g vs 
𝑓
,
𝐿
𝑔
f,Lg adjoint equality via preimages. 

Spectral constants & projector: δ, gaps, guard; μ‑orthogonality and idempotent projector. 

Entropy (static demo): 
∣
𝐻
∣
log
⁡
2
𝑞
∣H∣log
2
	​

q level; zero increments under the simplified finite model. 

CHSH/Tsirelson: spacelike pair finding; classical saturation 
𝑆
=
2
S=2, bound respected. 

Born rule: cylinder events match classical frequencies under 
Ψ
Ψ. 

Geometry: curvature on toy site; near‑flat mean curvature and variance stabilization. 

Gravity witness: single‑edge 
𝑔
=
𝜅
/
𝜌
m
e
m
g=κ/ρ
mem
	​

; block‑average stabilization. 

RG: β‑coefficients check; RK45 vs LSODA solver agreement. 

Calibration: round‑trip and invertible Jacobian (local diffeo). 

Extremum: unique maximizer; boundary 
𝑞
=
𝑅
+
2
q=R+2 ruled out by forward differences. 

Notebooks

The notebooks mirror the CLI demos and are best run with tiny defaults to avoid enumeration blow‑ups (e.g., layers≤5, nodes≤4, small q). If you scale up, prefer API calls that use analytic quantities (e.g., spectral constants, curvature estimators) rather than full configuration enumeration. The CLI is a safe starting point to see end‑to‑end outputs without heavy memory use. 

Troubleshooting

“ValueError: q must be greater than R−1 for contraction.”
You requested spectral constants outside the well‑posed regime; increase q or reduce R. 

Kernel/PC hangs opening notebooks.
You likely triggered a fiber enumeration with large hidden sets. Reduce layers, nodes, or q. For CHSH/entropy, keep demos small (see Performance notes). 
 

CLI won’t import / options differ.
Ensure you reinstalled after edits: pip install -e .. The supported subcommands are entropy, chsh, lorentz, and extremum. 

License & citation

Source modules: poset, metric, measure, update, spectral, entropy, chsh, geom, born, gauge, gravity, rg, calibration, extremum, and the cli. See each file’s header docstring for paper references and theorem IDs. 
 
 
 
 
 
 
 
 
 
 
 
 
 
 

The tests under tests/ are integral to the documentation of claims; please keep them with the code when sharing results. 
 
 
 
 
 
 
 
 
 
 
 
 

If you use this suite in academic work, please cite the companion papers and reference the module names (M01–M15) that support your results.