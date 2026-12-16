# Universal rotational invariance of three-dimensional spin models

[![DOI](https://zenodo.org/badge/DOI/10.5281/zenodo.25292567.svg)](https://doi.org/10.5281/zenodo.25292567)

**Manuscript dated 16 December 2026.** Author: Zhongpu Qiu (Beijing Normal University; Shanghai Artificial Intelligence Laboratory).

The compiled manuscript is [`main.pdf`](main.pdf).

## Continuum theorem

Let `X` be a real vector-valued random distribution on `R^3`, invariant in law under translations and signed coordinate permutations. Assume that `X` is reflection positive across the coordinate planes and the face-diagonal planes, and that for every compact `K`

    ||X_j(f)||_{L^p} <= C_K · p · ||f||_∞      (p >= 2, supp f ⊂ K).

Then `X` is invariant in law under the full orthogonal group `O(3)`. All mixed moment distributions are invariant, including odd orders and coinciding points, and away from collisions they have real analytic densities.

Cubic symmetry alone still allows a fourth angular harmonic `e^{±4iθ}`. Reflection positivity across planes at angles `0` and `π/4` sees this harmonic with opposite signs, and the two families together remove it. A local quadratic observable reduces correlations at coinciding points to correlations with fewer points.

## Lattice applications

For nearest-neighbour ferromagnets on `Z^3`, every subsequential scaling limit of the normalized spin field is nonzero and `O(3)` invariant in the following cases:

- zero-field periodic limits of sphere spins with `N = 1, 2, 3, 4` components (Ising, XY, Heisenberg, `N = 4`) at every finite inverse temperature, including the critical point;
- the free Ising and XY states, and aligned states with `2 <= N <= 4`;
- all `N` at high temperature and whenever correlations are summable;
- free Potts models away from criticality.

In the remaining critical cases the results are conditional on a moment bound for a single box magnetization. All statements concern each subsequential limit separately.

## Contents

- `main.tex` — entry file; the sections are the other top-level `.tex` files
- `bibliography.tex` — references (plain `thebibliography`)
- `figures/` — TikZ/pgfplots figures and tables; `figures/data/` holds the plotted curves
- `check/star_check.py` — exact check of the incidence counts in the star comparison and of the rational interval certificates in Table 2 (Python 3 standard library)
- `check/star_plot_data.py` — regenerates `figures/data/*.dat` (requires `mpmath`)

## Building

With a standard TeX Live installation (Latin Modern, AMS, mathtools, microtype, hyperref, caption, TikZ, pgfplots):

    latexmk -pdf -interaction=nonstopmode -halt-on-error main.tex

The build needs no network, shell escape or external bibliography database. The plot data are included, so Python is not needed to compile.

## Verification

    python3 -B check/star_check.py

These checks concern the finite computations only; they do not address the limiting field arguments.

## License

MIT, see [`LICENSE`](LICENSE).
