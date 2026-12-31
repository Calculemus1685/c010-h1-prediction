# T010 offline analysis

Use the canonical phase 4 snapshot as the working directory. Python 3.12.13, NumPy 2.5.2, SciPy 1.18.0, Matplotlib 3.11.1 and, for validation only, pypdf 6.16.1 were used.

```sh
PY=python
export OPENBLAS_NUM_THREADS=1 OMP_NUM_THREADS=1 PYTHONDONTWRITEBYTECODE=1
export MPLCONFIGDIR="$(mktemp -d)"
```

For independent synthetic validation only, run the following command. The frozen results/synthetic.json records the reference run. The mock store uses the full redacted grid, simulated measurements and blank source PDFs. The command checks fixed Gaussian covariance propagation, including shared sources, with 10,000 draws per forecast. It cannot verify the experimental covariance.

```sh
"$PY" -B code/validate.py
```

For phase 5 set STORE to the authorised open store directory containing SEALED-RECORD.json and INCOMING to the absolute phase 5 incoming directory. Execute once.

```sh
"$PY" -B code/analyse.py "$STORE" "$INCOMING/output-payload"
```

The program verifies the exact manifest digest, all twelve files and the grid. It expects T008-extract-1 tables. Success produces only results/analysis.json, results/observations.tsv and results/figures/test.pdf below output-payload. Report errors without retrying.

In the JSON, forecasts are keyed by model then scenarios by variant. Fit indices start at zero within the train and targets lists separately. Measurement arrays concatenate training and target rows. Residuals are observed minus predicted. Standard deviations labelled sd include cross terms for residuals. Shifts are variant minus baseline. The uncorrected convention is excluded from overall decisions.
