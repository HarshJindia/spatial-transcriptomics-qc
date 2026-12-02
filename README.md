# Spatial transcriptomics: spot alignment and QC

Align spatial coordinates and expression by exact, unique spot identities. Quantify coverage and preserve coordinate integrity before visualization.

![Synthetic example](examples/output/overview.svg)

*Illustrative synthetic results only; no private research data or unpublished findings.*

## Repository contents

- `spatial.py`: reusable analysis functions
- `run_demo.py`: deterministic synthetic demonstration
- `examples/output/`: generated example figure and tables
- `tests/`: validation of important edge cases

## Quick start

```bash
git clone https://github.com/HarshJindia/spatial-transcriptomics-qc.git
cd spatial-transcriptomics-qc
python -m venv .venv
source .venv/bin/activate
pip install -r requirements.txt
python -m unittest discover -s tests -v
python run_demo.py
```

## Inputs and outputs

A spot-by-feature expression DataFrame and coordinate DataFrame with the same spot IDs as indexes and numeric x/y coordinates.



## Interpretation and limitations

Do not infer pairs from row order or strip suffixes silently. This QC does not perform segmentation, cell-type deconvolution, or anatomical interpretation.

The Python example uses arbitrary identifiers and fixed random seeds; the tests check data integrity, not biological validation. The workflow is adapted from transferable analysis methods, with institution-specific code, sensitive metadata, and research datasets excluded.

[Back to the computational biology portfolio](https://github.com/HarshJindia)
