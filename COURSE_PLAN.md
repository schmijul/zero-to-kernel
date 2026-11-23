# Course plan

Blocks instead of weeks. A block is finished when its **exit criterion** is met. Hardware modules (H0–H7) come right before the block that needs them.

## Order

| Step | Hardware module | Compiler block | Exit criterion |
| --- | --- | --- | --- |
| 1 | H0 What a compiler does | — | Quiz 4/5 |
| 2 | — | **B1 UOps & rewrites** | `add 2 3` / `assert 5` runs; identical subexpressions are the same object |
| 3 | H1 Memory as a byte array | **B2 Loads, stores & memory** | Store→load example runs; wrong ordering is caught by a test |
| 4 | H2 How a CPU runs code | **B3 Loops, rendering & runtime** | `range` example returns `[0 1 2]` from real C; 64×64 matmul matches NumPy |
| 5 | — | **B4 Rangeify, reduce, materialization** | `reduce (add [1 2 3] (expand 1 3))` = 9 via C |
| 6 | H3 Row-major and strides | **B5 Movement ops** | Transpose example = 2; no needless divisions in generated index code |
| 7 | — | **B6 Autodiff & first training** | Gradient example matches; MNIST > 95 % |
| 8 | H4 Caches · H5 CPU parallelism | **B7 Memory hierarchy, kernels, threads** | 1024² matmul ≥ 10× faster than B3; all old tests green |
| — | *GPU part, optional* | | |
| 9 | H6 GPU architecture | **B8 GPU basics** | All B1–B7 tests green on GPU |
| 10 | H7 Roofline & tensor cores | **B9 Fast GEMM & flash attention** | GEMM ≥ 50 % of cuBLAS (measured, not used); flash attention matches naive |
| 11 | — | B10 Multi-GPU | Skipped unless 2 GPUs are available |
| 12 | — | **B11 Real models** | GPT-2 small matches a reference under greedy decoding |
| 13 | — | **Final project** | Proposal after B7 |

## GPU without owning one

| Option | Use |
| --- | --- |
| Google Colab (free, usually T4) | B8 correctness |
| Rented GPU by the hour | B9 performance, ~10–20 h |
| Apple Silicon: Metal renderer | Alternative "unusual hardware" path |
| No GPU: SIMD (AVX/NEON) | Replacement for B8–B9 concepts |

## Source

CMU 10-411 syllabus: https://10-411.com/ · Technical syllabus (UIR spec): see `docs/spec/`.
