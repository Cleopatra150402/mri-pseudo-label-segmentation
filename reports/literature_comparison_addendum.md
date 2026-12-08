# Literature Comparison --- Expanded Addendum

**Date:** 8 December 2026\
**Purpose:** Add three methodological studies to
`reports/literature_comparison.md` and refine the preliminary research
gap. Retain the original six-paper comparison; this addendum supplements
it.

## 12. Additional methodological studies

### 12.1 Lu et al. (2023): Uncertainty-aware pseudo-label and consistency for semi-supervised medical image segmentation

**Reference:** Lu, L., Yin, M., Fu, L., & Yang, F. (2023).
Uncertainty-aware pseudo-label and consistency for semi-supervised
medical image segmentation. *Biomedical Signal Processing and Control,
79*, 104203. https://doi.org/10.1016/j.bspc.2022.104203

The paper combines pseudo-label learning with student--teacher
consistency regularization. It estimates uncertainty using
Kullback--Leibler variance between student and teacher predictions and
uses that estimate to rectify noisy pseudo-labels. The central
contribution is uncertainty-aware pseudo-label learning, rather than a
dedicated method for selecting individual tumour regions.

**Relevance:** establishes KL-variance as an existing uncertainty-based
approach for medical image pseudo-label correction.

**Limitations relative to this project:** the study does not establish a
method for selecting individual brain metastasis regions using physical
volume, nor does it provide per-region visual explanations. Its results
should not be assumed to transfer directly to small brain metastases.

### 12.2 Xu et al. (2023): Ambiguity-selective consistency regularization for mean-teacher semi-supervised medical image segmentation

**Reference:** Xu, Z., Wang, Y., Lu, D., Luo, X., Yan, J., Zheng, Y., &
Tong, R. K.-Y. (2023). Ambiguity-selective consistency regularization
for mean-teacher semi-supervised medical image segmentation. *Medical
Image Analysis, 88*, 102880. https://doi.org/10.1016/j.media.2023.102880

The Ambiguity-Consensus Mean Teacher (AC-MT) framework addresses the
selection of consistency targets in semi-supervised medical image
segmentation. It studies plug-and-play strategies for identifying
ambiguous targets using entropy, model uncertainty, and label-noise
self-identification. The resulting ambiguity information is incorporated
into the consistency loss. The paper's central unit is the voxel-wise
consistency target, not an individual predicted tumour region.

**Relevance:** demonstrates that ambiguity-aware target selection and
learning from perturbed prediction stability are established ideas in
medical image segmentation.

**Limitations relative to this project:** the method does not establish
a physical-volume-aware selection rule for individual brain metastasis
regions or a visual explanation interface for such decisions. The paper
includes left atrium and brain tumour segmentation experiments, but it
is not a dedicated small-brain-metastasis study.

### 12.3 Hu et al. (2025): Better Pseudo-Labeling for Semi-Supervised Domain Generalization in Medical Magnetic Resonance Image Segmentation

**Reference:** Hu, L., Meng, Z., Tan, C., et al. (2025). Better
Pseudo-Labeling for Semi-Supervised Domain Generalization in Medical
Magnetic Resonance Image Segmentation. *International Journal of
Computational Intelligence Systems, 18*, Article 71.
https://doi.org/10.1007/s44196-025-00786-8

Hu et al. propose UCMask, which reconciles confidence and uncertainty
when generating pseudo-labels. Their framework also includes
sample-level augmentation using Fourier-based domain-style mixing,
feature-level perturbations using multiple forward passes and dropout,
and an end-to-end teacher--student framework. The authors report
experiments on six MRI segmentation datasets, including the M&Ms and
SCGM datasets and four BraTS-series challenges.

**Relevance:** this paper is particularly close to the
confidence-plus-uncertainty aspect of the proposed research. It also
explicitly addresses prediction reliability near segmentation boundaries
and the domain-shift problem.

**Limitations relative to this project:** its primary focus is
semi-supervised domain generalization and prediction-level reliability.
It does not establish an independently evaluated method for selecting
individual predicted brain metastasis regions by physical volume, nor
does it provide the proposed per-region visual decision explanations.

## 13. Expanded comparison matrix

  ------------------------------------------------------------------------------------------------------------
  Study          Reliability / selection   Main selection unit      Physical volume   Direct
                 mechanism                                          as a selection    small-brain-metastasis
                                                                    criterion?        focus?
  -------------- ------------------------- ------------------------ ----------------- ------------------------
  Ottesen et     Mean Teacher, CPS, ICT    Model predictions /      Not a central     Brain metastasis
  al. (2025)     comparisons               training samples         criterion         segmentation, but not
                                                                                      individual region
                                                                                      selection

  BraTS-METS     Benchmarking and          Lesions/components for   Used for size     Yes, benchmark focus
  Challenge      lesion-wise evaluation    evaluation               analysis, not     
  (2023)                                                            pseudo-label      
                                                                    selection         

  Wu et          3D deformable convolution Predicted segmentation   Used for          Yes
  al. (2025)     architecture              components for analysis  size-stratified   
                                                                    analysis          

  Dikici et      Sensitivity-calibrated    Candidate detection      Not a main        Yes, detection rather
  al. (2022)     Noisy Student threshold   regions                  criterion         than voxel-wise
                                                                                      segmentation

  Zan Grande et  Case-level confidence     Whole MRI cases          Not a principal   Not dedicated to small
  al. (2026)     ranking                                            selection score   metastases

  Won (2026)     Recall-oriented           Primarily cases and      Small-region      Includes small-region
                 thresholds, size-related  selected groups          considerations    considerations, but
                 heuristics, inter-fold                             are used          broader tumour task
                 agreement, visual QC                               heuristically     

  Lu et          KL-variance uncertainty   Voxel/prediction-level   No                No
  al. (2023)     and student--teacher      pseudo-label information                   
                 consistency                                                          

  Xu et          Entropy, model            Voxel-wise consistency   No                No
  al. (2023)     uncertainty, label-noise  targets                                    
                 self-identification                                                  

  Hu et          Confidence--uncertainty   Pixel/voxel-level        No                Includes BraTS-series
  al. (2025)     reconciliation (UCMask),  pseudo-label reliability                   experiments, but not
                 image/feature                                                        dedicated
                 perturbations                                                        small-metastasis
                                                                                      selection
  ------------------------------------------------------------------------------------------------------------

**Interpretation:** confidence, uncertainty, consistency,
perturbation-based stability, and size-aware evaluation are already
present in related literature. The proposed research must not claim
these components individually as novel. The more specific question
concerns how to operationalize and evaluate these signals at the level
of individual predicted brain metastasis regions.

## 14. Refined preliminary research gap

> Existing semi-supervised medical image segmentation research has
> investigated confidence-based pseudo-label filtering,
> uncertainty-aware pseudo-label correction, ambiguity-selective
> consistency learning, and perturbation-based consistency. Brain
> metastasis studies have also demonstrated the importance of
> lesion-wise evaluation and size-stratified analysis. However, the
> reviewed studies do not establish a systematic, independently
> evaluated framework specifically for selecting individual predicted
> brain metastasis regions by jointly considering region-level
> confidence, physical volume, and prediction stability, while providing
> visual explanations of individual selection decisions and evaluating
> their effect on small-lesion segmentation.

This is a **preliminary gap based on the reviewed papers**, not proof of
global novelty. A further search is needed for region-level pseudo-label
filtering in medical imaging, lesion-instance selection, uncertainty
calibration for small objects, and perturbation consistency in 3D
segmentation.

## 15. Updated research questions

-   **RQ1:** What limitations do existing confidence-, uncertainty-, and
    consistency-based pseudo-label methods have when applied to small
    brain metastases?
-   **RQ2:** Can confidence, physical volume, and perturbation-based
    prediction stability be combined to select individual predicted
    metastasis regions?
-   **RQ3:** How does region-level selection affect lesion-wise Dice,
    small-lesion recall, and false-positive regions per examination?
-   **RQ4:** Which visual representations best support inspection and
    interpretation of region-level selection decisions?

## 16. Updated experimental comparison

The original E1--E6 design remains useful, but the baselines should be
expanded to distinguish confidence filtering from uncertainty-aware
filtering.

  -----------------------------------------------------------------------
  Experiment              Selection/training      Purpose
                          condition               
  ----------------------- ----------------------- -----------------------
  E1                      Expert-labelled data    Supervised baseline
                          only                    

  E2                      All generated           Unfiltered pseudo-label
                          pseudo-labels           baseline

  E3                      Confidence-based        Conventional confidence
                          selection               baseline

  E4                      Uncertainty-aware       Compare with
                          selection or weighting  established
                                                  uncertainty-based
                                                  methods

  E5                      Confidence + physical   Measure contribution of
                          volume                  volume

  E6                      Confidence +            Measure contribution of
                          perturbation stability  stability

  E7                      Confidence + volume +   Evaluate the combined
                          stability               region-level strategy
  -----------------------------------------------------------------------

Where feasible, compare selection methods using the same teacher
predictions and common candidate-region pool. Keep student architecture,
preprocessing, patient-level splits, and training budget consistent.
Report both the number of selected regions and their total physical
volume. Tune thresholds using validation data only and lock them before
final test evaluation.

### Important operational definitions

-   **Confidence:** for example, mean or median foreground probability
    within a predicted region.
-   **Uncertainty:** for example, predictive entropy or disagreement
    across stochastic/model predictions.
-   **Perturbation stability:** similarity of the same region's
    predictions across controlled, label-preserving input perturbations
    after spatial alignment.
-   **Physical volume:** voxel count multiplied by voxel spacing
    product.
-   **Region identity/matching:** a predefined overlap- or
    distance-based rule to associate predictions across perturbations.
-   **Small lesion:** a predefined physical-volume threshold, justified
    and fixed before final testing.

Confidence, uncertainty, and stability are related but not
interchangeable. In particular, stability does not guarantee
correctness: a model can make a consistent error.

## 17. Further search tasks before finalizing novelty

1.  Search for instance-level or connected-component-level pseudo-label
    selection in 3D medical image segmentation.
2.  Search for lesion-wise uncertainty estimation and calibration in
    brain metastasis segmentation.
3.  Search for test-time augmentation or perturbation consistency used
    to estimate stability of individual 3D lesions.
4.  Search for pseudo-label filtering based on region volume, shape,
    topology, or anatomical plausibility.
5.  Check whether any of these approaches have already been applied to
    BraTS-METS or UCSF brain metastasis datasets.

## 18. Bibliographic verification notes

-   The Hu et al. publisher page confirms the title, author listing,
    publication date (31 March 2025), volume 18, Article 71, DOI, and
    the broad method components. The page lists Liangqing Hu, Zuqiang
    Meng, Chaohong Tan, and additional authors including Yumin Zhou; use
    the publisher's citation export to obtain the complete author list.
-   PubMed confirms Xu et al. (2023), *Medical Image Analysis*, volume
    88, Article 102880, DOI 10.1016/j.media.2023.102880, and the author
    list.
-   The Lu et al. publisher record confirms the title, four authors,
    journal, volume 79, Article 104203, and DOI. Check the full text for
    exact dataset protocol and quantitative results before reporting
    them.

**Document status:** expanded preliminary synthesis. Verify all exact
results, author lists, and dataset details against the full papers
before academic submission.
