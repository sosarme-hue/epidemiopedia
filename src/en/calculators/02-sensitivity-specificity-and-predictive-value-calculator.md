---
title: Sensitivity, specificity and predictive value calculator
desc: Calculate a test's sensitivity, specificity, positive and negative predictive values, likelihood ratios and accuracy, and see how the predictive value changes with prevalence. Formulas, a worked example and pitfalls.
img: calcul-calculadora-de-sensibilidad
img_alt: Malaria rapid diagnostic test
img_pie: The same test can be very useful in a specialist clinic and misleading in population screening.
health: si
grupo: Tools
rel: conceptos-y-metodos/sensibilidad-y-especificidad, conceptos-y-metodos/valores-predictivos-y-teorema-de-bayes, conceptos-y-metodos/criterios-de-un-buen-cribado, conceptos-y-metodos/sobrediagnostico, preguntas-frecuentes/un-positivo-en-un-cribado-significa-que-tengo-la-enfermedad
---
**In brief**

- **What it is for:** It measures how well a test separates people who have a disease from those who do not, and calculates the probability of disease after a positive or negative result.
- **What you need:** The four counts from a validation study (true and false positives and negatives), or the sensitivity, specificity and prevalence.
- **How to read the result:** Sensitivity and specificity are properties of the test; predictive values also depend on the prevalence in your population.
- **Watch out for:** **A positive test in a low-prevalence population is often a false positive.**

## What it is for

Before using a test (a rapid antigen test, a mammogram, a faecal occult blood test) we need to know **how often it is right**. The calculator summarises a diagnostic accuracy study and, above all, answers the question that matters to the person: **"my result is positive, so how likely is it that I have the disease?"**. It underpins the [criteria for good screening](../../conceptos-y-metodos/criterios-de-un-buen-cribado/).

## Formulas

| | Diseased | Healthy |
|---|---|---|
| **Test positive** | TP (true positives) | FP (false positives) |
| **Test negative** | FN (false negatives) | TN (true negatives) |

| Measure | Formula | What it answers |
|---|---|---|
| [Sensitivity](../../conceptos-y-metodos/sensibilidad-y-especificidad/) | TP / (TP + FN) | Of the diseased, how many does it detect? |
| Specificity | TN / (TN + FP) | Of the healthy, how many does it rule out? |
| [Positive predictive value](../../conceptos-y-metodos/valores-predictivos-y-teorema-de-bayes/) (PPV) | TP / (TP + FP) | If positive, probability of disease? |
| Negative predictive value (NPV) | TN / (TN + FN) | If negative, probability of being healthy? |
| Positive likelihood ratio (LR+) | Sensitivity / (1 − specificity) | How much a positive raises the odds of disease |
| Negative likelihood ratio (LR−) | (1 − sensitivity) / specificity | How much a negative lowers them |
| Accuracy | (TP + TN) / total | Proportion correct (misleading) |
| Youden index | Sensitivity + specificity − 1 | Summary from 0 to 1 |

If you start from sensitivity (Se), specificity (Sp) and prevalence (P):

- PPV = Se × P / [Se × P + (1 − Sp) × (1 − P)]
- NPV = Sp × (1 − P) / [Sp × (1 − P) + (1 − Se) × P]

This is **Bayes' theorem**. In odds form: post-test odds = pre-test odds × LR.

## What you need

- Either the **four counts** from a study that compared the test with a reference standard in the same people.
- Or the published **sensitivity and specificity** (from the product information, a Cochrane review or WHO) and the **prevalence** or prior probability in your population.

## Worked example

**Example (invented data).** A test with 90% sensitivity and 95% specificity is applied to 10,000 people.

**Scenario A: population screening, prevalence 1%.**

| | Diseased (100) | Healthy (9,900) | Total |
|---|---|---|---|
| Positive | 90 | 495 | 585 |
| Negative | 10 | 9,405 | 9,415 |

1. TP = 0.90 × 100 = 90; FN = 10. TN = 0.95 × 9,900 = 9,405; FP = 495.
2. **PPV = 90 / 585 = 15.4%**: of every 100 positives, only about 15 have the disease.
3. **NPV = 9,405 / 9,415 = 99.9%**.
4. LR+ = 0.90 / 0.05 = **18**; LR− = 0.10 / 0.95 = **0.11**.
5. Check with odds: 1/99 × 18 = 0.18 → probability 0.18 / 1.18 = 15.4%.

**Scenario B: symptomatic patients in clinic, prevalence 20%.** With the same test: 1,800 TP, 400 FP, 200 FN and 7,600 TN. **PPV = 1,800 / 2,200 = 81.8%**; NPV = 97.4%.

The test has not changed; the population has.

## How to read the result

| Likelihood ratio | Effect on probability |
|---|---|
| LR+ > 10 or LR− < 0.1 | Large: often changes the decision |
| LR+ 5-10 or LR− 0.1-0.2 | Moderate |
| LR+ 2-5 or LR− 0.2-0.5 | Small |
| Close to 1 | The test adds little |

- A **highly sensitive** test, when negative, helps to rule out.
- A **highly specific** test, when positive, helps to rule in.

**Important.** An accuracy of 95% looks excellent, but in scenario A it is achieved almost entirely by getting the healthy right. Always look at the PPV at the real prevalence. That is why a positive screening result needs confirmation, as explained in [does a positive screening test mean I have the disease?](../../preguntas-frecuentes/un-positivo-en-un-cribado-significa-que-tengo-la-enfermedad/), and why screening very low-risk populations produces many false positives and [overdiagnosis](../../conceptos-y-metodos/sobrediagnostico/).

## Limitations

- **Uncertainty:** with 100 diseased people, a sensitivity of 90% has an approximate 95% CI of 83% to 94% (Wilson method). Always ask for the [confidence intervals](../../conceptos-y-metodos/intervalos-de-confianza-y-valor-p/).
- **Spectrum:** a test validated in very ill patients and young healthy volunteers performs worse in real practice (spectrum bias); check the study population with QUADAS-2 and STARD.
- **Imperfect reference standard:** if the reference fails, every figure is distorted (see [bias in epidemiology](../../conceptos-y-metodos/sesgos-en-epidemiologia/)).
- **Threshold:** for quantitative tests, moving the cut-off shifts sensitivity and specificity in opposite directions.
- **Tests in series:** two tests in a row are not independent, and the simple formula may overestimate the final PPV.

In practice, [breast cancer screening](../../prevencion-y-salud-publica/cribado-de-cancer-de-mama/) and [colorectal cancer screening](../../prevencion-y-salud-publica/cribado-de-cancer-colorrectal/) illustrate these numbers well. To analyse a classic exposure-disease study, use the [2×2 table calculator](../calculadora-de-tabla-2-2/).

## Sources

1. Celentano DD, Szklo M, Farag YMK. *Gordis Epidemiology*. 7th ed. Philadelphia: Elsevier; 2024.
2. US Preventive Services Task Force. Screening for breast cancer: US Preventive Services Task Force recommendation statement. *JAMA*. 2024;331(22):1918-1930.
3. World Health Organization. *WHO consolidated guidelines on tuberculosis. Module 3: diagnosis. Rapid diagnostics for tuberculosis detection*. 3rd ed. Geneva: WHO; 2024.
4. Deeks JJ, Bossuyt PM, Leeflang MM, Takwoingi Y (eds.). *Cochrane Handbook for Systematic Reviews of Diagnostic Test Accuracy*. Version 2.0. Cochrane; 2023.
5. Bossuyt PM, Reitsma JB, Bruns DE, et al. STARD 2015: an updated list of essential items for reporting diagnostic accuracy studies. *BMJ*. 2015;351:h5527.
6. Whiting PF, Rutjes AWS, Westwood ME, et al. QUADAS-2: a revised tool for the quality assessment of diagnostic accuracy studies. *Ann Intern Med*. 2011;155(8):529-536.
7. Casscells W, Schoenberger A, Graboys TB. Interpretation by physicians of clinical laboratory results. *N Engl J Med*. 1978;299(18):999-1001.
