# Spatial transcriptomics: spot alignment and QC

This project checks that the spot IDs in a spatial expression table match the coordinates before plotting. It also reports how many spots were matched.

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



The two tables are joined by exact spot IDs, regardless of row order. This is a QC step only; segmentation, deconvolution and tissue interpretation are separate analyses.

The example uses simulated spot IDs and fixed input tables. The tests check alignment and data integrity. No unpublished data or institution-specific code is included.

[Back to the computational biology portfolio](https://github.com/HarshJindia)

## Source notes

This example was adapted from earlier HPC workflows and uses public or simulated inputs. The [source history](historical-source/README.md) records the original file timestamps; Git commits record the public release.
