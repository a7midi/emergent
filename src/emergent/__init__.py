# src/emergent/__init__.py
"""
emergent: core setup (M00)

Exports:
    - version string
    - constants utilities (delta, gamma, chi)
    - deterministic RNG pool and helpers

This module intentionally contains no I/O or network access.

References (paper equations used here):
- Depth-one total-variation contraction
  δ = (q - 1) / (q + R - 1)  (Eq. (3) in §2.4.1), and spectral gap γ = 1 - δ (Cor. 2.26).
- Log–Sobolev constant χ = γ / (2R) (Lemma 3.40 / Cor. 2.26).
:contentReference[oaicite:0]{index=0}
"""
from ._version import __version__
from .constants import delta, gamma, chi, validate_qR, DEFAULT_Q, DEFAULT_R, DEFAULT_SEED
from .random import (
    set_global_seed,
    get_rng,
    rng_integers,
    rng_random,
    RNGPool,
    temp_seed,
)
from .types import Depth, VertexId, Tag, Arrow, Prob, FloatArray, IntArray

__all__ = [
    "__version__",
    "delta",
    "gamma",
    "chi",
    "validate_qR",
    "DEFAULT_Q",
    "DEFAULT_R",
    "DEFAULT_SEED",
    "set_global_seed",
    "get_rng",
    "rng_integers",
    "rng_random",
    "RNGPool",
    "temp_seed",
    "Depth",
    "VertexId",
    "Tag",
    "Arrow",
    "Prob",
    "FloatArray",
    "IntArray",
    "poset",
    "measure",
]

"""
emergent: research-grade numerics for causal sites and emergent geometry.

This package implements the finite acyclic "causal site" C=(V,→) with depth grading,
truncations C_n, quasi-metrics, measures, Koopman/transfer operators, and the full
numerical suite referenced in the three attached papers.

This file is kept minimal for fast imports; see submodules for details.

__all__ = ["poset"]
__version__ = "0.1.0"

"""
