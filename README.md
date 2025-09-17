# Parallel Systems Lab — 4 Subprojects (NTUA 2024–25)
## `Full_Report.pdf` summarizes and analyzes all results in detail.

Overview of what each part does and what we achieved.  

---

## 1) OpenMP — Game of Life
Conway’s Game of Life in shared memory with OpenMP.

**What we achieved**
- Correct parallel implementation (loop parallelism, private temporaries).
- Ran on multiple board sizes; saved timings/plots in `Results/`.
- Observed: small grids dominated by threading overhead; large grids trend toward memory-bandwidth limits.

---

## 2) OpenMP — K-means (two variants)
Shared-memory K-means with:
- **Atomics** (shared accumulators),
- **Local copies + reduction** (per-thread accumulators).

**What we achieved**
- Implemented both designs; validated identical clustering results.
- Ran scaling experiments; stored timings/plots in `Results/`.
- Observed: local copies + reduction scales better than atomics (less contention/false sharing).

---

## 3) CUDA — K-means on GPU
GPU versions of K-means: naive, transpose (SoA), shared-memory, and a full-offload path.

**What we achieved**
- Implemented kernels and host glue; organized for comparative runs.
- Prepared configs for coalesced access and shared-mem centroid caching.
- **No results in this repo** (only `code/`), as experiments were run externally.

---

## 4) MPI — Distributed Parallelism
Two MPI minis:
- **K-means (MPI):** data partitioning + global reductions.
- **2D Heat Diffusion:** stencil with halo exchanges and Cartesian-style decomposition.

**What we achieved**
- Implemented rank decomposition, halo exchange types, and basic I/O.
- Designed runs for multi-node scaling and method comparison (Jacobi/SOR/Red-Black).
- **No results in this repo** (only `code/`), as experiments were run externally.