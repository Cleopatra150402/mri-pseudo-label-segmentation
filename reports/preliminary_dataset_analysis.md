\# Preliminary Dataset Analysis



\## 1. Purpose



This report documents the initial technical inspection of the MRI data currently available for the research project:



\*\*Methods for pseudo-label selection and visual analysis in an intelligent system for segmenting small tumor lesions in MRI.\*\*



The purpose of this stage is to examine the dataset structure, image dimensions, voxel spacing, segmentation masks, label distributions, and connected components before designing the segmentation experiments.



The current analysis is preliminary. It does not establish clinical conclusions or demonstrate the effectiveness of any pseudo-label selection method.



\## 2. Dataset Availability



Two patient folders have currently been downloaded and inspected:



\- P01

\- P02



The available data contain multiple MRI examination sessions, including baseline and follow-up examinations.



| Patient | Available sessions |

|---|---|

| P01 | Baseline, FU1, FU2, FU3, FU4 |

| P02 | Baseline, FU1, FU2 |



Additional patients are required before meaningful model training and evaluation can be performed.



\## 3. MRI Data Structure



The inspected patient folders contain MRI modalities:



\- T1

\- T1c

\- T2

\- FLAIR



Segmentation masks are stored separately from the MRI images.



The initial inspection used the T1c modality and corresponding tumor segmentation masks.



\## 4. Image and Mask Compatibility



The inspected sessions were checked for:



\- Image dimensions

\- Voxel spacing

\- Affine matrix compatibility

\- Segmentation label values



All eight inspected sessions passed the implemented image-mask compatibility checks.



The observed image dimensions were:



`240 × 240 × 155`



The voxel spacing was:



`1.0 × 1.0 × 1.0 mm`



The MRI images and their corresponding segmentation masks had matching dimensions and affine matrices.



This confirms technical compatibility for the inspected pairs. It does not independently establish anatomical registration between different examination sessions.



\## 5. Segmentation Label Distribution



The following table presents the observed number of voxels for each non-background label.



| Patient | Session | Label 1 | Label 2 | Label 3 |

|---|---|---:|---:|---:|

| P01 | Baseline | 185 | 1,997 | 12,633 |

| P01 | FU1 | 138 | 820 | 2,143 |

| P01 | FU2 | 60 | 476 | 3,375 |

| P01 | FU3 | 42 | 296 | 1,947 |

| P01 | FU4 | 0 | 202 | 1,062 |

| P02 | Baseline | 0 | 8,121 | 13,275 |

| P02 | FU1 | 0 | 3,017 | 3,956 |

| P02 | FU2 | 0 | 2,587 | 4,276 |



The numerical label values were obtained directly from the segmentation files.



\*\*Important:\*\* The biological meaning of labels 1, 2, and 3 has not yet been independently verified against the official dataset documentation. Therefore, this report does not assign anatomical meanings to these values.



The target segmentation class for the final experiments must be confirmed before model training.



\## 6. Connected-Component Analysis



Three-dimensional connected-component analysis was performed using 26-connectivity.



The analysis was conducted separately for label 2.



| Patient | Session | Number of components |

|---|---|---:|

| P01 | Baseline | 1 |

| P01 | FU1 | 1 |

| P01 | FU2 | 1 |

| P01 | FU3 | 1 |

| P01 | FU4 | 1 |

| P02 | Baseline | 3 |

| P02 | FU1 | 2 |

| P02 | FU2 | 3 |



For P02, multiple connected components were detected in each inspected session.



A connected component is a computational region and should not automatically be interpreted as a separate clinical tumor lesion.



Further investigation is required to define the region-matching and lesion-identification rules for the final evaluation.



\## 7. Preliminary Region-Size Classification



An exploratory classification was performed using the following provisional thresholds:



\- Small: less than 500 mm³

\- Medium: 500–2,000 mm³

\- Large: greater than 2,000 mm³



The thresholds are experimental choices for initial inspection, not clinically validated definitions of small lesions.



Because the inspected voxel spacing is 1 mm in each dimension, voxel counts correspond numerically to mm³ for these sessions.



The analysis showed variation in the sizes and numbers of connected components across the inspected sessions.



These observations motivate further investigation of region-size-aware pseudo-label selection.



\## 8. Preliminary Observations



The initial inspection produced several useful technical observations:



1\. The available MRI images and segmentation masks are compatible in dimensions and affine matrices.

2\. All eight inspected sessions have isotropic 1 mm voxel spacing.

3\. The segmentation masks contain multiple non-background numerical labels.

4\. The number and size of connected components vary between patients and sessions.

5\. P02 contains multiple connected components for label 2, making it useful for testing region-level analysis code.



These observations support continuing with data inspection and preprocessing development.



They do not yet demonstrate that size-aware or stability-aware pseudo-label selection improves segmentation performance.



\## 9. Limitations



The current analysis has several limitations:



\- Only two patients have been inspected.

\- The official biological definitions of the segmentation labels require verification.

\- The provisional size thresholds have not been clinically validated.

\- Connected components are not necessarily equivalent to individual clinical lesions.

\- Longitudinal changes cannot be interpreted without considering image registration and acquisition differences.

\- No segmentation model has been trained or evaluated.

\- No pseudo-label selection experiments have been conducted.



The current dataset sample is insufficient for drawing general conclusions about model performance.



\## 10. Next Steps



The planned next steps are:



1\. Verify the official dataset documentation, label definitions, and permitted research use.

2\. Confirm that the dataset is suitable for the course research assignment.

3\. Obtain additional patient data.

4\. Define the target segmentation class.

5\. Establish patient-level training, validation, and test splits.

6\. Define region matching and small-lesion evaluation rules.

7\. Implement a baseline segmentation model.

8\. Develop and compare pseudo-label selection strategies.

9\. Add visual analysis of predicted regions and selection decisions.



\## 11. Conclusion



The preliminary dataset inspection confirms that the available MRI images and segmentation masks can be loaded and analysed using the implemented Python scripts.



The results provide an initial technical foundation for further preprocessing and region-level analysis.



The next research stage will focus on verifying dataset label definitions and establishing a reproducible experimental protocol before model training begins.

