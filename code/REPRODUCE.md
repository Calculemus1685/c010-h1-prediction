# Reproduce the H1 predictions

Start at the repository root. The reference environment used Python 3.12.13,
NumPy 2.5.2, SciPy 1.18.0, Matplotlib 3.11.1, pypdf 6.16.1 and Poppler
`pdftotext` 24.02.0. Install Poppler separately and ensure `pdftotext` is on
the search path. In a Python environment, install the recorded packages with

```sh
python -m pip install numpy==2.5.2 scipy==1.18.0 matplotlib==3.11.1 pypdf==6.16.1
```

## Obtain the inputs

Download the ten PDFs listed in `code/DATA-MANIFEST.tsv` into `data/sources/`.
For each row starting with `sources/`, open `source_url_or_id` and save the PDF
under `data/` with the exact relative `path` from the row. For example, save
the SpaCal paper as `data/sources/1012.4355v1.pdf`. Where the recorded URL
points to a latest version, the version in the filename identifies the required
edition. If the archive changes, try the versioned URL formed from
`https://arxiv.org/pdf/` and the filename without `.pdf`. A different hash
means the exact input is still missing, even if the version number matches.
The two TSV rows describe files made by the extractor. No third-party PDFs
are distributed here.

## Work offline

Run these commands in the same shell. The new temporary directory keeps the
repository results intact.

```sh
export OPENBLAS_NUM_THREADS=1 OMP_NUM_THREADS=1 PYTHONDONTWRITEBYTECODE=1
WORK=$(mktemp -d)
export MPLCONFIGDIR="$WORK/mpl"
python -B code/prepare.py data/sources "$WORK/store"
python -B code/analyse.py "$WORK/store" "$WORK/run"
```

`prepare.py` is a packaging helper added after the analysis. It checks all ten
PDF sizes and SHA-256 digests before calling the frozen `extract.py`. It
reconstructs the flat file layout and `SEALED-RECORD.json` from the manifest
alone. The original `analyse.verify_store` checks all twelve files, including
the two new tables, against the pinned manifest. The record preserves the
original retrieval dates. It supplies the input format for the analysis and
does not authenticate a new retrieval date. The last command checks the
store again and generates `analysis.json`, `observations.tsv` and
`figures/test.pdf` in `$WORK/run/results/`.

```sh
for f in analysis.json observations.tsv figures/test.pdf; do
    cmp "results/$f" "$WORK/run/results/$f"
done
python -B code/validate.py > "$WORK/synthetic.json"
cmp results/synthetic.json "$WORK/synthetic.json"
```

The final two commands check the simulation separately. Binary differences
can reflect software versions, floating-point libraries or font rendering.
Inspect `software` and the numerical fields before interpreting differences.
The five forecasts and variants are under `forecasts` in `analysis.json`.
Training rows precede target rows in measurement arrays. Each training or
target locator refers to `input_rows`. See `code/RUNBOOK.md` for conventions.

## Provenance and paths

`METHOD.md`, `ASSUMPTIONS.md`, `DISCREPANCIES.md`, the three original scripts
and the results retain their original paths. The original project also kept
the protocol, schema, source chain, manifest, runbook and freeze records at
its root. Their distribution copies are under `code/`. In the two freeze
records, read `project_inputs` as the inventory at the time of each freeze.
The later packaging files are outside that inventory. In the distributed
`SCHEMA.md` and `RUNBOOK.md` only, `python` replaces the original local
interpreter path. The historical hashes and byte counts of these two notes
therefore apply to the originals. The phase commands in those notes document
the historical workflow. Use the commands above for an independent run.

The project identifier T010 corresponds to C010 in the publication series.
The T008 identifiers in the historical protocol and table format reflect the
earlier design retained for this analysis.
