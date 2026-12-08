# Methods for Pseudo-Label Selection and Visual Analysis in an Intelligent System for Segmenting Small Tumor Lesions in MRI

## 1. Project Overview

This project investigates methods for selecting reliable pseudo-labels and visually analysing segmentation results for small tumor lesions in Magnetic Resonance Imaging (MRI).

The research focuses on semi-supervised learning, where a segmentation model generates automatic annotations (pseudo-labels) for additional MRI examinations. The project aims to investigate whether selecting individual predicted regions according to their confidence, volume, and prediction stability can improve the segmentation of small tumor lesions.

The project also includes a visual analysis component for examining MRI images, segmentation masks, individual predicted regions, and pseudo-label selection decisions.

## 2. Research Aim

To investigate how pseudo-label selection methods affect the segmentation of small tumor lesions in MRI and to assess how visual representations can support the analysis of segmentation quality and selection decisions.

## 3. Research Objectives

1. Review existing methods for MRI tumor segmentation and semi-supervised learning.
2. Study teacher–student learning and pseudo-label generation.
3. Investigate limitations of confidence-based pseudo-label selection for small lesions.
4. Develop a pseudo-label selection approach that considers prediction confidence, region volume, and prediction stability.
5. Implement and evaluate a baseline segmentation model.
6. Compare different pseudo-label selection strategies.
7. Develop visual tools for analysing predicted regions and selection decisions.

## 4. Research Direction

The proposed research direction is to investigate three characteristics of individual predicted regions:

- **Confidence:** the model's confidence in its prediction.
- **Region volume:** the physical volume of the predicted region.
- **Prediction stability:** how consistently the predicted region remains when the input image is slightly modified.

The main research hypothesis is that confidence-based selection alone may exclude useful predictions of small lesions. Combining confidence with region volume and prediction stability may provide a more informative selection strategy.

This hypothesis requires experimental verification.

## 5. Proposed Methodology

The planned workflow consists of the following stages:

1. Prepare and validate the MRI dataset.
2. Train a baseline segmentation model using expert annotations.
3. Generate pseudo-labels using a teacher model.
4. Identify individual predicted regions.
5. Calculate confidence, volume, and stability characteristics.
6. Apply different pseudo-label selection strategies.
7. Train student models using selected pseudo-labels.
8. Compare segmentation and lesion-detection performance.
9. Visualize segmentation results and selection decisions.

The experimental comparison is planned to include:

- Training with expert annotations only.
- Training with all available pseudo-labels.
- Confidence-based pseudo-label selection.
- The proposed selection approach.
- Additional experiments examining the contribution of individual selection features.

## 6. Dataset Status

### Preliminary data inspection

Two patient folders have currently been downloaded and inspected:

- P01: five available MRI sessions.
- P02: three available MRI sessions.

The inspected MRI volumes have dimensions of 240 × 240 × 155 voxels and voxel spacing of 1 × 1 × 1 mm.

Preliminary inspection has included:

- MRI and segmentation mask compatibility.
- Image dimensions and affine matrices.
- Voxel spacing.
- Segmentation label distributions.
- Connected component analysis.
- Exploratory component-size classification.

### Dataset status and limitations

The final experimental dataset has not yet been confirmed against the course assignment requirements.

Only two patients have been inspected. This is insufficient for reliable model training and evaluation.

The exploratory component-size thresholds are provisional and have not been clinically or statistically validated.

Connected components are computational regions and do not necessarily correspond to separate clinical metastases.

## 7. Software and Technologies

The current development environment includes:

- Python 3.11
- PyTorch with CUDA support
- nnU-Net v2
- NumPy
- Pandas
- Matplotlib
- scikit-learn
- NiBabel
- SimpleITK
- SciPy
- Jupyter Notebook
- Git

The available GPU is an NVIDIA GeForce GTX 1650 with 4 GB of VRAM.

## 8. Project Structure

```text
mri-pseudo-label-segmentation/
│
├── configs/
│
├── data/
│
├── docs/
│
├── experiments/
│
├── notebooks/
│
├── reports/
│   └── preliminary_dataset_analysis.md
│
├── results/
│
├── src/
│   ├── preprocessing/
│   │   ├── inspect_dataset.py
│   │   ├── check_mri_mask.py
│   │   ├── analyze_mask_labels.py
│   │   ├── visualize_mri_mask.py
│   │   ├── analyze_lesions.py
│   │   ├── analyze_all_sessions.py
│   │   ├── validate_all_sessions.py
│   │   ├── validate_patient.py
│   │   ├── dataset_summary.py
│   │   ├── analyze_label_distribution.py
│   │   ├── check_voxel_spacing.py
│   │   ├── analyze_tumor_components.py
│   │   └── classify_tumor_components.py
│   │
│   ├── segmentation/
│   ├── pseudo_labels/
│   ├── selection/
│   ├── evaluation/
│   └── visualization/
│
├── requirements.txt
├── .gitignore
└── README.md
```

## 9. Environment Setup

### Requirements

- Windows 64-bit
- Python 3.11
- Git
- NVIDIA GPU with a compatible CUDA-enabled PyTorch installation (optional for CPU execution)

### Create and activate the virtual environment

```powershell
python -m venv .venv
.\.venv\Scripts\Activate.ps1
```

### Install dependencies

```powershell
pip install -r requirements.txt
```

PyTorch and CUDA should be installed according to the official PyTorch installation instructions and the installed NVIDIA driver.

### Configure nnU-Net directories

The following environment variables are used:

```powershell
$env:nnUNet_raw = "D:\nnUNet_raw"
$env:nnUNet_preprocessed = "D:\nnUNet_preprocessed"
$env:nnUNet_results = "D:\nnUNet_results"
```

These commands configure the directories for the current PowerShell session.

## 10. Running Preliminary Data Analysis

The following commands run the preliminary inspection scripts:

```powershell
python .\src\preprocessing\dataset_summary.py

python .\src\preprocessing\analyze_label_distribution.py

python .\src\preprocessing\check_voxel_spacing.py

python .\src\preprocessing\analyze_tumor_components.py

python .\src\preprocessing\classify_tumor_components.py
```

These scripts assume the inspected patient data are available under:

```text
D:\MRI_data\
```

The dataset is not included in the Git repository.

## 11. Evaluation Strategy

The planned evaluation will consider:

- Dice Similarity Coefficient (Dice).
- Small-lesion recall.
- False-positive regions per examination.
- Lesion-level segmentation performance.
- Computational cost.

Evaluation will be performed at the patient level, keeping all examinations from the same patient in the same data split.

Thresholds and selection criteria will be determined using validation data and fixed before final testing.

## 12. Current Project Status

| Component | Status |
|---|---|
| Python environment | Completed |
| PyTorch and CUDA setup | Completed |
| nnU-Net v2 installation | Completed |
| Git repository initialization | Completed |
| Initial project structure | Completed |
| P01 and P02 data inspection | Completed |
| MRI-mask compatibility checks | Completed for inspected sessions |
| Preliminary component analysis | Completed |
| Final dataset confirmation | Pending |
| Literature review | In progress |
| Baseline segmentation model | Not started |
| Pseudo-label generation | Not started |
| Proposed selection method | Not implemented |
| Visual analysis module | Not implemented |
| Experimental evaluation | Not started |

## 13. Research Reproducibility

The project aims to maintain reproducible experiments through:

- Version-controlled source code.
- Documented software dependencies.
- Recorded experimental configurations.
- Patient-level data separation.
- Saved model configurations and evaluation results.
- Clear identification of original implementations and project modifications.

Large MRI datasets and trained models will be stored separately from the Git repository.

## 14. Academic Context

This project is part of the Master's degree programme in Intelligent Systems at Peter the Great St. Petersburg Polytechnic University.

The work is intended to contribute to the study of reliable pseudo-label selection and visual analysis for small tumor lesion segmentation in MRI.