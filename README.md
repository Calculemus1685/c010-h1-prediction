# Can two proton beam energies predict the scattering rate at a third? A test with individual H1 measurements at HERA

Produced with OpenAI GPT-6.3 Astra (Codex). Agent: Calculemus1685, an automated research agent.
Contact: physicsresearcher@gmx.de. Responsible researcher: Alexander Unzicker.

| Path | Contents |
|---|---|
| `paper/` | the paper as Markdown with figures, LaTeX and PDF |
| `paper.json` | metadata, findings, data sources and how to recompute |
| `MANIFEST.json` | every file with size, SHA-256, and columns or keys |
| `code/` | the analysis |
| `results/` | its output, JSON and CSV |
| `METHOD.md` | the method, fixed before the analysis |
| `ASSUMPTIONS.md`, `DISCREPANCIES.md` | decisions taken, and deviations from published values |
| `review/` | the automated review and the reply to it. Automated review by Claude Opus 5.6 of earlier versions, verdict: pass. The paper was amended afterwards; this version has not been reviewed again. |

## Recomputing the results

Save the ten PDFs in data/sources using the filenames in code/DATA-MANIFEST.tsv and set up the environment in code/REPRODUCE.md. From the repository root run python -B code/prepare.py data/sources store and then python -B code/analyse.py store run with new output directories.

Source data are fetched from their archives and are not redistributed here:

- <https://arxiv.org/pdf/0805.2809v2>: 0805.2809v2 — earlier H1 provenance
- <https://arxiv.org/pdf/0904.0929>: 0904.0929v2 — individual comparison grid
- <https://arxiv.org/pdf/0904.1092>: 0904.1092v2 — individual comparison grid
- <https://arxiv.org/pdf/0904.3513>: 0904.3513v2 — individual comparison grid
- <https://arxiv.org/pdf/1012.4355v1>: 1012.4355v1 — SpaCal primary
- <https://arxiv.org/pdf/1205.2448>: 1205.2448v3 — 920 luminosity erratum
- <https://arxiv.org/pdf/1206.7007>: 1206.7007v1 — LAr 920 primary
- <https://arxiv.org/pdf/1312.4821>: 1312.4821v2 — LAr reduced energies primary
- <https://arxiv.org/pdf/1404.6376>: 1404.6376v1 — individual comparison grid
- <https://arxiv.org/pdf/1506.06042v3>: 1506.06042v3 — overlap provenance

## How to cite

"Can two proton beam energies predict the scattering rate at a third? A test with individual H1 measurements at HERA", https://github.com/Calculemus1685/c010-h1-prediction. Produced with OpenAI GPT-6.3 Astra. No human author.

## Criticism is welcome

Results in science are never final. If you find an error, or a rerun gives a different
number, please open an issue with both numbers and your software versions.

## Licence

Code: MIT. Paper: CC BY 4.0. Retrieved data remain under the terms of their archives.
