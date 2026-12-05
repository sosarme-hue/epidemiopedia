---
title: STARD
desc: STARD is the guideline for reporting diagnostic accuracy studies: sensitivity, specificity and predictive values. The current edition is STARD 2015 (30 items), with the STARD-AI extension (2025) for tests based on artificial intelligence.
img: guias--stard
img_alt: Technician processing samples in a clinical laboratory
img_pie: The 2×2 table of the index test against the reference standard is the core of a diagnostic accuracy study.
health: si
grupo: Reporting guidelines
rel: conceptos-y-metodos/sensibilidad-y-especificidad, conceptos-y-metodos/valores-predictivos-y-teorema-de-bayes, calculadoras/calculadora-de-sensibilidad-especificidad-y-valores-predictivos, conceptos-y-metodos/criterios-de-un-buen-cribado, guias-y-recursos/prisma
---
**In brief**

- **What it is:** The guideline setting out what a paper on the **accuracy of a diagnostic test** should report (its [sensitivity and specificity](../../conceptos-y-metodos/sensibilidad-y-especificidad/), predictive values, area under the ROC curve).
- **Who publishes it:** The STARD Group (*Standards for Reporting Diagnostic accuracy studies*), coordinated from the University of Amsterdam (Patrick Bossuyt, Jérémie Cohen and colleagues).
- **Current edition:** **STARD 2015**, with **30 items** and a flow diagram, plus **STARD for Abstracts** (2017). For tests based on artificial intelligence there is **STARD-AI**, published in *Nature Medicine* in September 2025.
- **Why it matters:** A test that looks excellent in a poorly designed study can fail in practice, and in a low-prevalence population **many positives will be false positives**.

## What STARD is

A diagnostic accuracy study compares the results of an **index test** (the one being evaluated: a rapid antigen test, a mammogram, an algorithm) with those of a **reference standard** (the best available way of knowing who has the disease) in a group of people. The resulting 2×2 table gives sensitivity, specificity, predictive values and likelihood ratios.

These studies are particularly vulnerable to biases that **inflate** accuracy:

- **Spectrum bias**: including severely ill patients and obviously healthy people rather than people with genuine clinical suspicion (a diagnostic "case-control" design).
- **Verification bias**: applying the reference standard only to those who test positive on the index test.
- **Lack of blinding**: interpreting one test while knowing the result of the other.
- **Excluding indeterminate results**.

The first **STARD** statement appeared in **2003** with 25 items. The **STARD 2015** update (*BMJ*, *Radiology*, *Clinical Chemistry* and others) added items on the structured abstract, hypotheses, sample size, registration and access to the protocol.

## What it contains: the 30 items of STARD 2015

| Section | Items | What to report |
|---|---|---|
| Title and abstract | 1-2 | That it is a diagnostic accuracy study with at least one accuracy measure; structured abstract |
| Introduction | 3-4 | Scientific and clinical background, including intended use and clinical role of the test; objectives and hypotheses |
| Methods: design and participants | 5-9 | Whether data collection was prospective or retrospective; eligibility criteria; whether recruitment was based on symptoms, other test results or a previous diagnosis; where and when; whether sampling was consecutive, random or convenience |
| Methods: tests | 10-13 | Index test and reference standard in enough detail to replicate them; rationale for the reference standard chosen; **cut-offs** and whether they were prespecified; blinding of those interpreting each test |
| Methods: analysis | 14-18 | How accuracy measures were calculated; indeterminate results; missing data; analyses of variability; intended sample size |
| Results | 19-25 | **Flow diagram**; baseline characteristics; distribution of severity in those with the disease and of alternative diagnoses in those without; time interval and any interventions between the two tests; **cross-tabulation** of results; accuracy estimates with 95% CI; adverse events from testing |
| Discussion | 26-27 | Limitations (bias, imprecision, generalisability); implications for practice given the intended use |
| Other information | 28-30 | Registration; where the protocol can be accessed; funding |

Item 23 (the **cross-tabulation** of index test results against the reference standard) is the most important: with it any reader can recalculate every measure, for example with the [sensitivity, specificity and predictive value calculator](../../calculadoras/calculadora-de-sensibilidad-especificidad-y-valores-predictivos/).

## Example: why prevalence matters

*Hypothetical example.* A study reports a screening test with 90% sensitivity and 95% specificity. Applied to 10,000 people with a prevalence of 1%:

| | Diseased (100) | Not diseased (9,900) | Total |
|---|---|---|---|
| Test positive | 90 | 495 | 585 |
| Test negative | 10 | 9,405 | 9,415 |

The **positive predictive value** is 90 / 585 = **15%**: out of every 100 positives, about 85 are false positives. If prevalence were 20%, the PPV would rise to 82%. That is why STARD asks authors to describe **where and in whom** the study was done (items 5-9 and 20-21): accuracy is not a fixed property of the test but of the test in a population. See [predictive values and Bayes' theorem](../../conceptos-y-metodos/valores-predictivos-y-teorema-de-bayes/) and the FAQ [does a positive screening test mean I have the disease?](../../preguntas-frecuentes/un-positivo-en-un-cribado-significa-que-tengo-la-enfermedad/).

## Extensions and related guidelines

| Guideline | Year | Purpose |
|---|---|---|
| STARD for Abstracts | 2017 | Journal and conference abstracts (11 items) |
| STARD-AI | 2025 | Accuracy studies in which the index test is an **artificial intelligence** system; adds 18 new or modified items (datasets, training and validation, algorithmic bias and fairness) |
| TRIPOD+AI | 2024 | **Prediction** models (diagnostic or prognostic), with or without machine learning |
| PRISMA-DTA | 2018 | Systematic reviews of diagnostic accuracy (see [PRISMA](../prisma/)) |
| QUADAS-2 | 2011 | Not a reporting guideline but a tool to assess the **risk of bias** of these studies |

**STARD-AI** responds to the growth of algorithms that read X-rays, retinal images or electrocardiograms. Among other things, it asks authors to describe where training and test data came from, whether validation was external and whether performance was analysed by population subgroup. We also cover this under [artificial intelligence in epidemiology](../../novedades/inteligencia-artificial-en-epidemiologia/).

## How to use it

- **When designing**: recruit people with the **real clinical suspicion** in whom the test will be used, apply the reference standard to everyone and set cut-offs before seeing the data.
- **When writing**: complete the checklist and flow diagram, and always include the 2×2 table.
- **When reading**: ask who was studied, whether everyone received the reference standard and whether tests were interpreted blind. Assess risk of bias with QUADAS-2.
- **In population screening**: accuracy is only one part; you also need the [criteria for good screening](../../conceptos-y-metodos/criterios-de-un-buen-cribado/) and the risk of [overdiagnosis](../../conceptos-y-metodos/sobrediagnostico/).

## Common mistakes

- **Reporting only sensitivity and specificity** without confidence intervals or the 2×2 table.
- **Choosing the best-performing cut-off** after seeing the data (overestimates accuracy).
- **Presenting a study's PPV** as if it applied to any population.
- **Using a different reference standard** depending on the index test result (differential verification).
- **Excluding indeterminate results** or not saying how many there were.
- **Confusing diagnostic accuracy with clinical usefulness**: an accurate test does not improve health if its result does not change decisions.

## Official links

- EQUATOR Network, with STARD 2015 and STARD-AI: [equator-network.org](https://www.equator-network.org/reporting-guidelines/stard/)

## Sources

1. Bossuyt PM, Reitsma JB, Bruns DE, et al. STARD 2015: an updated list of essential items for reporting diagnostic accuracy studies. *BMJ*. 2015;351:h5527.
2. Cohen JF, Korevaar DA, Altman DG, et al. STARD 2015 guidelines for reporting diagnostic accuracy studies: explanation and elaboration. *BMJ Open*. 2016;6:e012799.
3. Cohen JF, Korevaar DA, Gatsonis CA, et al. STARD for Abstracts: essential items for reporting diagnostic accuracy studies in journal or conference abstracts. *BMJ*. 2017;358:j3751.
4. Sounderajah V, et al.; STARD-AI Steering Committee. The STARD-AI reporting guideline for diagnostic accuracy studies using artificial intelligence. *Nat Med*. 2025;31:3283-9. [doi:10.1038/s41591-025-03953-8](https://doi.org/10.1038/s41591-025-03953-8).
5. Collins GS, Moons KGM, Dhiman P, et al. TRIPOD+AI statement: updated guidance for reporting clinical prediction models that use regression or machine learning methods. *BMJ*. 2024;385:e078378.
6. Whiting PF, Rutjes AWS, Westwood ME, et al. QUADAS-2: a revised tool for the quality assessment of diagnostic accuracy studies. *Ann Intern Med*. 2011;155:529-36.
7. EQUATOR Network. [STARD-AI](https://www.equator-network.org/reporting-guidelines/the-stard-ai-reporting-guideline-for-diagnostic-accuracy-studies-using-artificial-intelligence/). Accessed November 2026.

*Sources reviewed and updated in December 2026.*
