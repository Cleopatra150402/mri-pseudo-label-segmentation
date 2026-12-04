# MRI Pseudo-Label Selection and Visual Analysis

**Research topic:** Methods for pseudo-label selection and visual analysis in an intelligent system for segmenting small tumor lesions in MRI.

## Project status
Initial scaffold only. No model has been trained and no experimental results are claimed.

## Research objective
Investigate whether region-level pseudo-label selection using prediction confidence, physical region volume, and segmentation stability can improve the training of models for small-lesion segmentation in MRI. Also provide visual analysis of predicted regions and selection decisions.

## Planned baseline
- Dataset: BraTS-METS (primary candidate; confirm access, license, label mapping, and suitability before experiments).
- Alternative dataset: UCSF-BMSR.
- Segmentation framework: nnU-Net v2.
- Training paradigm: teacher–student self-training.
- Target class: contrast-enhancing tumor tissue (ET), after verifying dataset-specific label definitions.

## Planned evaluation
- Small-lesion recall.
- Per-lesion Dice, assigning zero to missed lesions.
- False-positive regions per examination.
- Overall examination-level Dice as a supplementary metric.
- Computational cost and qualitative error analysis.

## Experimental safeguards
- Split data by patient, not by slice.
- Keep training, validation, and test patients separate.
- Use validation data for thresholds and selection-rule design; freeze choices before final testing.
- Do not use hidden expert masks or test annotations for training, preprocessing decisions, or manual filtering.
- Compare expert-label-only training, all-pseudo-label training, confidence selection, and the proposed selection rule under comparable conditions.

## Repository layout
- `src/`: implementation modules
- `configs/`: experiment configurations
- `notebooks/`: exploratory analysis
- `reports/`: report drafts and figures
- `results/`: generated outputs (large files should not be committed)
- `data/`: dataset instructions only; do not commit restricted or large medical datasets

## Setup
Python and CUDA compatibility must be checked against the machine and GPU before installing PyTorch/nnU-Net v2. See `docs/environment_setup.md`.

## Reproducibility
Record dataset version, patient split, code commit, configuration, random seeds, model checkpoint, and evaluation script for every experiment.
