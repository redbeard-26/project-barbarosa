# Network gravity tests

Reproduction files for [Network-first gravity tests](../../research/notes/2026-12-31-network-first-gravity.md) (Q04, B-TEST-004-10 to B-TEST-004-14). Lengths are toy units. AI-assisted; not independently reviewed.

Environment used: Python 3.13, NumPy and SciPy (versions in `results/environment.txt`), GCC, Linux x86-64, 4 cores. Set `OPENBLAS_NUM_THREADS=1`.

| Test | Commands, run from this directory | Seeds | Time per run |
|---|---|---|---|
| 004-10 | `gcc -O3 -march=native -ffast-math -fopenmp -shared -fPIC netsolve.c -o libnet.so -lm`, then `python3 light_delay_refine.py LINK SEED source\|massless BOX PATHS >> runs.jsonl` and `python3 light_delay_analyze.py runs.jsonl`. `light_delay_check.py` compares the shortcut with the original dense code. | 1 to 5 | 1 to 45 s |
| 004-11 | `python3 light_delay_cluster.py 0.25 SEED massless 7.5 2 FRACTION RADIUS DENSITY >> cl.jsonl`, then `python3 light_delay_cluster_analyze.py cl.jsonl` | 1 to 3 | about 15 s |
| 004-12 | `python3 link_count_space.py SEED` | 1 to 3 | 3 min |
| 004-13 | `python3 settled_network.py SEED` | 1 to 3 | 1 min |
| 004-14 | `python3 clock_rates.py SEED` | 1 to 3 | 10 s |

Conjugate-gradient relative tolerances: 1e-7 (004-10 to 004-12), 1e-6 (004-13), 1e-11 (004-14). Saved output is in `results/`. The 004-10 run settings are recorded in each line of `results/light_delay_runs.jsonl`.
