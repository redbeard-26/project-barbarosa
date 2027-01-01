# Region metric check

B-TEST-003-19. Checks the definition in [EchoMetric.lean](../../formal/proposals/2027-01-01/emergent_space/EchoMetric.lean) on a space whose answer is known. It tests the definition, not the model: the space is put in by hand.

```sh
python3 experiments/emergent_space/metric_check.py > experiments/emergent_space/results/metric_check.txt
```

Needs Python 3 and NumPy. Seed 1, six runs of 150 nodes per row, about 10 seconds. Results: [metric_check.txt](results/metric_check.txt), [environment](results/environment.txt). Interpretation: [note](../../research/notes/2027-01-01-emergent-space-definition.md).
