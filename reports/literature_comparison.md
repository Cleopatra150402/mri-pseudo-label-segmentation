# Literature Comparison: Pseudo-Label Selection for Small Tumor Lesions in MRI

**Research topic:** Methods for pseudo-label selection and visual
analysis in an intelligent system for segmenting small tumor lesions in
MRI\
**Status:** Preliminary literature synthesis\
**Last updated:** 8 December 2026

> **Scope note:** This document summarizes six papers discussed in the
> preliminary review. It is not yet a systematic review and does not
> establish global novelty. Verify bibliographic details, exact metrics,
> and methodological claims against the full papers before submission.
> PROTEAS is preliminary technical-testing data; the final dataset
> remains subject to supervisor confirmation.

## 1. Purpose

This comparison examines semi-supervised MRI segmentation, pseudo-label
selection, confidence, lesion size, prediction agreement, visual
inspection, and small-lesion evaluation.

A key distinction is the **selection unit**: selecting an entire MRI
examination, a candidate detection region, and an individual
segmentation component are different operations.

## 2. Comparative matrix

  -----------------------------------------------------------------------------------------
  Study          Main task       Pseudo-label       Selection unit       Small-lesion focus
                                 approach                                
  -------------- --------------- ------------------ -------------------- ------------------
  Ottesen et     Brain           Compares Mean      Model predictions /  Relevant
  al. (2025)     metastasis      Teacher, CPS, and  training samples     semi-supervised
                 segmentation    ICT                                     MRI baseline;
                                                                         small-lesion
                                                                         selection is not
                                                                         the central focus

  BraTS-METS     Brain           Not primarily a    Lesions/components   Explicit
  Challenge      metastasis      pseudo-label       for evaluation       lesion-wise
  (2023)         segmentation    selection study                         evaluation and
                 benchmark                                               small-lesion
                                                                         analysis

  Wu et          Brain           3D deformable      Predicted            Explicit
  al. (2025)     metastasis      convolution        segmentation         size-stratified
                 detection and   architecture       components for       analysis
                 segmentation                       analysis             

  Dikici et      Brain           Noisy Student with Candidate image      Sensitivity and
  al. (2022)     metastasis      a threshold        regions / ROIs       false-positive
                 detection       calibrated to                           trade-off; not
                                 target sensitivity                      voxel-wise
                                                                         segmentation

  Zan Grande et  Generalizable   Teacher--student   Whole MRI cases      Includes
  al. (2026)     brain tumor     self-training;                          metastases among
                 segmentation    confidence                              several tumor
                                 ranking; top 75%                        entities; no
                                 retained                                dedicated
                                                                         small-metastasis
                                                                         selection
                                                                         evaluation
                                                                         identified

  Won (2026)     Generalizable   Recall-oriented    Primarily cases and  Directly considers
                 brain tumor     pseudo-labeling,   selected groups      small regions and
                 sub-region      ensemble                                under-detection;
                 segmentation    agreement, reduced                      selection is
                                 thresholds, visual                      largely heuristic
                                 QC                                      
  -----------------------------------------------------------------------------------------

## 3. Comparison of selection criteria

  -----------------------------------------------------------------------------------------------
  Study          Confidence /        Volume or size    Stability / agreement    Visual quality
                 probability                                                    control
  -------------- ------------------- ----------------- ------------------------ -----------------
  Ottesen et     Method-dependent;   Not a main        Consistency is central   Not a central
  al. (2025)     no unified          selection         to some compared methods contribution
                 region-level        criterion                                  
                 confidence rule                                                

  BraTS-METS     Not used for        Used in           Not a pseudo-label       Expert annotation
  Challenge      pseudo-label        lesion-wise       criterion                and
  (2023)         selection           evaluation and                             quality-control
                                     size analysis                              process

  Wu et          Not a pseudo-label  Used for          Not a pseudo-label       Not a central
  al. (2025)     selection           size-stratified   criterion                contribution
                 contribution        performance                                
                                     analysis                                   

  Dikici et      Yes; response       Reported as       Not a main criterion     Not a central
  al. (2022)     threshold           lesion                                     contribution
                 calibrated against  statistics, not                            
                 target sensitivity  main selection                             
                                     criterion                                  

  Zan Grande et  Yes; foreground     Tumor-aware       No explicit              Not a central
  al. (2026)     probability ranks   augmentation, not perturbation-stability   contribution
                 cases               a principal       score identified         
                                     selection score                            

  Won (2026)     Yes; ensemble       Yes; small-lesion Yes; inter-fold          Yes; visual
                 probabilities and   cases included in agreement                quality control
                 reduced thresholds  heuristic                                  
                                     selection                                  
  -----------------------------------------------------------------------------------------------

**Interpretation:** confidence, size, agreement, and visual inspection
have all appeared in related workflows. The research should not claim
these individual ideas are new. A more precise question is whether a
systematic quantitative method for independently selecting individual
predicted metastasis regions by jointly considering these properties can
improve pseudo-label quality and downstream small-lesion segmentation.

## 4. Evaluation practices

  -----------------------------------------------------------------------
  Study                   Evaluation emphasis     Relevance to
                                                  small-lesion evaluation
  ----------------------- ----------------------- -----------------------
  Ottesen et al. (2025)   Dice, 95HD, TP/FP       Semi-supervised MRI
                          across cohorts          segmentation baseline;
                                                  small lesions are not
                                                  the principal focus

  BraTS-METS Challenge    Lesion-wise Dice, HD95, Strong reference for
  (2023)                  lesion-level detection  lesion-wise evaluation
                          errors                  

  Wu et al. (2025)        Lesion-wise and         Explicit lesion-volume
                          patient-wise Dice,      strata
                          sensitivity,            
                          false-positive rate     

  Dikici et al. (2022)    Detection sensitivity   Useful for detection
                          and false positives per trade-offs, but not
                          patient                 segmentation Dice

  Zan Grande et           Dice, NSD, HD95 across  Aggregate tumor-region
  al. (2026)              tumor sub-regions       evaluation; no
                                                  dedicated
                                                  small-metastasis
                                                  analysis identified

  Won (2026)              Dice and NSD across     Targets recall and
                          tumor sub-regions       small regions, but not
                                                  independent
                                                  lesion-level selection
                                                  evaluation
  -----------------------------------------------------------------------

## 5. Preliminary synthesis

1.  **Semi-supervised MRI segmentation:** Ottesen et al. show that
    semi-supervised approaches can improve brain metastasis segmentation
    when fewer expert annotations are available.
2.  **Small-lesion evaluation:** The BraTS-METS challenge motivates
    lesion-wise evaluation rather than relying only on whole-examination
    overlap metrics.
3.  **Architecture and lesion size:** Wu et al. demonstrate the
    relevance of size-stratified evaluation and architectural approaches
    for small metastases.
4.  **Sensitivity-calibrated pseudo-labeling:** Dikici et al. show that
    thresholds can be calibrated against target detection sensitivity,
    although their task is candidate-region detection.
5.  **Case-level confidence ranking:** Zan Grande et al. use confidence
    to rank whole MRI cases for self-training.
6.  **Recall-oriented selection and agreement:** Won combines reduced
    thresholds, inter-fold agreement, small-lesion-related heuristics,
    and visual quality control. This is the closest reviewed work to
    several elements of the proposed direction.

Selection quality and final segmentation quality must be evaluated
separately. A model can improve because of architecture, augmentation,
pretraining, or training-data quantity, not only because pseudo-label
selection improved.

## 6. Preliminary research gap

The following is a **working research gap**, not a final novelty claim:

> Existing research has investigated semi-supervised brain metastasis
> segmentation, confidence-based pseudo-label selection, recall-oriented
> pseudo-label generation, and the use of lesion size and model
> agreement in different parts of training and evaluation. However, the
> reviewed studies do not establish a systematic, independently
> evaluated framework for selecting individual predicted brain
> metastasis regions by jointly considering prediction confidence,
> physical lesion volume, and prediction stability, while also providing
> visual explanations of individual selection decisions.

This statement must be revisited after a broader search for
medical-image segmentation studies that use uncertainty, consistency,
perturbation stability, and region-level pseudo-label filtering.

## 7. Draft research questions

-   **RQ1:** What limitations do existing pseudo-label selection methods
    have when applied to small brain metastases in MRI segmentation?
-   **RQ2:** Can combining prediction confidence, physical volume, and
    prediction stability improve the selection of individual
    pseudo-labelled regions?
-   **RQ3:** How does the proposed selection method affect segmentation
    quality, particularly small-lesion recall and lesion-wise Dice?
-   **RQ4:** How can visual representations support the inspection and
    interpretation of pseudo-label selection decisions?

## 8. Proposed experimental comparison

  -----------------------------------------------------------------------
  Experiment              Selection/training      Purpose
                          condition               
  ----------------------- ----------------------- -----------------------
  E1                      Expert-labelled data    Establish supervised
                          only                    baseline

  E2                      All generated           Measure effect of
                          pseudo-labels           unfiltered
                                                  pseudo-labels

  E3                      Confidence-based        Conventional selection
                          selection               baseline

  E4                      Confidence + physical   Measure contribution of
                          volume                  volume

  E5                      Confidence + stability  Measure contribution of
                                                  stability

  E6                      Confidence + volume +   Evaluate combined
                          stability               strategy
  -----------------------------------------------------------------------

For fair comparison, use the same teacher and initial pool of predicted
regions. Keep student architecture, preprocessing, patient-level splits,
and training budget consistent. Where possible, compare methods at
similar pseudo-label budgets and report both selected region count and
total physical volume.

### Suggested evaluation measures

-   Lesion-wise Dice, including zero scores for missed reference
    lesions.
-   Small-lesion recall, using a size definition fixed before final
    testing.
-   False-positive predicted regions per examination.
-   Number and total physical volume of selected pseudo-labelled
    regions.
-   Selection precision/recall against expert annotations on validation
    data, where permitted.
-   Variation across repeated runs, assessed at patient level.
-   Computational cost and number of missed or incorrectly selected
    regions.

Define lesion matching, small-lesion threshold, and false-positive
counting before final test evaluation. A connected component is a
computational region and must not automatically be interpreted as a
clinically separate metastasis.

## 9. Proposed visual analysis module

A manageable first version can include:

-   MRI slice viewer with selectable modality and slice position.
-   Overlay of teacher prediction and, where permitted, reference mask.
-   List of individual predicted connected components.
-   Per-region properties: physical volume, mean confidence, and
    stability score.
-   Selection status: accepted, rejected, or uncertain.
-   Explanation of the decision based on the implemented criteria.

Three-dimensional rendering is not required for the initial prototype.
Visual inspection must not be used to manually filter final test
predictions or tune thresholds using test annotations.

## 10. Methodological safeguards

1.  Keep all examinations from one patient in the same data split.
2.  Use expert annotations from training and validation only for
    decisions permitted by the experimental protocol.
3.  Do not use final test annotations to choose thresholds, selection
    rules, or model settings.
4.  Do not treat a region excluded from pseudo-label training as
    automatically belonging to background; an ignore strategy may need
    separate evaluation.
5.  Convert voxel counts to physical volume using voxel spacing.
6.  Define region matching and lesion-size thresholds before final
    evaluation.
7.  Keep dataset-specific label definitions separate; do not assume
    label IDs have the same meaning across datasets.
8.  Treat PROTEAS as preliminary technical-testing data until the
    supervisor confirms the final dataset.

## 11. References

1.  Ottesen, J. A., et al. (2025). *Semi-Supervised Learning Allows for
    Improved Segmentation With Reduced Annotations of Brain Metastases
    Using Multicenter MRI Data*. Journal of Magnetic Resonance Imaging,
    61(6), 2469--2479. https://doi.org/10.1002/jmri.29686
2.  *The Brain Tumor Segmentation -- Metastases (BraTS-METS) Challenge
    2023: Brain Metastasis Segmentation on Pre-treatment MRI* (2023).
    https://pmc.ncbi.nlm.nih.gov/articles/PMC10546353/
3.  Wu, Y., et al. (2025). *Detection and segmentation of brain
    metastases on MRI using 3D-MedDCNet*. Medical Physics, 52(7),
    e18001. https://doi.org/10.1002/mp.18001
4.  Dikici, E., Nguyen, X. V., Bigelow, M., Ryu, J. L., &
    Prevedello, L. M. (2022). *Advancing Brain Metastases Detection in
    T1-Weighted Contrast-Enhanced 3D MRI Using Noisy Student-Based
    Training*. Diagnostics, 12(8), 2023.
    https://doi.org/10.3390/diagnostics12082023
5.  Zan Grande, H., Alves, J. H., Laroca, R., & Hochuli, A. G. (2026).
    *Generalizable Brain Tumor Segmentation with Self-Training and
    Tumor-Aware Deformations*. MICCAI 2026 Workshops and Challenges.
    https://arxiv.org/abs/2609.02600
6.  Won, J. (2026). *Generalizable Brain Tumor Sub-Region Segmentation
    Across Tumor Entities via Recall-Oriented Pseudo-Labeling and
    Modality-Dropout Dual-View Ensembling*. MICCAI 2026 Workshops and
    Challenges.
    https://papers.miccai.org/miccai-2026-sat/BraTS_GoAT_013.html

------------------------------------------------------------------------

**Status:** Preliminary working document. Verify all bibliographic
details, page numbers, exact metrics, and methodological descriptions
against the original full texts before academic submission.
