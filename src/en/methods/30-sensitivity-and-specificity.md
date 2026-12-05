---
title: Sensitivity and specificity
desc: Sensitivity is a test's ability to detect people who have the disease; specificity, its ability to rule it out in people who do not. Formulas, a worked 2×2 table, likelihood ratios, the ROC curve, tests in series and in parallel, and why they are not enough to know what a positive result means.
img: concep-sensibilidad-y-especificida
img_alt: Malaria rapid diagnostic test at a health centre
img_pie: Every diagnostic or screening test is sometimes wrong; sensitivity and specificity measure how often and in which direction.
health: si
grupo: Tests and screening
rel: conceptos-y-metodos/valores-predictivos-y-teorema-de-bayes, conceptos-y-metodos/criterios-de-un-buen-cribado, calculadoras/calculadora-de-sensibilidad-especificidad-y-valores-predictivos, preguntas-frecuentes/un-positivo-en-un-cribado-significa-que-tengo-la-enfermedad, guias-y-recursos/stard, conceptos-y-metodos/sobrediagnostico
---
**In brief**

- **What it measures:** **Sensitivity** is the proportion of people **with** the disease who test positive; **specificity**, the proportion of people **without** the disease who test negative.
- **How it is calculated:** With a 2×2 table against a reference standard: sensitivity = TP / (TP + FN); specificity = TN / (TN + FP).
- **How it is interpreted:** A highly sensitive test, if negative, helps to **rule out**; a highly specific one, if positive, helps to **rule in**. To know what a result means for a particular person you need the [predictive values](../valores-predictivos-y-teorema-de-bayes/), which depend on prevalence.
- **Common mistakes:** Mixing up sensitivity with positive predictive value ("the test is 99% reliable, so my positive is 99% certain"); believing they are fixed properties of a test in any population; forgetting that they depend on the cut-off.

## What they are

No diagnostic or [screening](../criterios-de-un-buen-cribado/) test is perfect. When it is compared with a **reference standard** (the "gold standard", such as biopsy or culture), each person falls into one of four cells:

| | Disease present | Disease absent |
|---|---|---|
| **Test positive** | True positives (TP) | False positives (FP) |
| **Test negative** | False negatives (FN) | True negatives (TN) |

- **Sensitivity** = TP / (TP + FN): of those who have the disease, how many does it detect? Its complement is the **false negative rate**.
- **Specificity** = TN / (TN + FP): of those who do not have it, how many does it classify correctly? Its complement is the **false positive rate**.

The terms were introduced in 1947 by the biostatistician Jacob Yerushalmy while studying disagreements between radiologists reading chest X-rays for [tuberculosis](../../enfermedades/tuberculosis/) screening. Today they are the common language for describing any test: a PCR, an antigen test, a mammogram or a case definition in [epidemiological surveillance](../../vigilancia-y-control/vigilancia-epidemiologica/).

## Worked numerical example (invented example)

A test with **90% sensitivity** and **95% specificity** is applied to 1,000 people with a prevalence of 10%.

1. People with the disease: 1,000 × 0.10 = **100**; without: **900**.
2. TP = 100 × 0.90 = **90**; FN = 100 − 90 = **10**.
3. TN = 900 × 0.95 = **855**; FP = 900 − 855 = **45**.

| | Diseased | Healthy | Total |
|---|---|---|---|
| Positive | 90 | 45 | 135 |
| Negative | 10 | 855 | 865 |
| Total | 100 | 900 | 1,000 |

- Sensitivity = 90 / 100 = **90%**. Specificity = 855 / 900 = **95%**.
- Positive predictive value (PPV) = 90 / 135 = **66.7%**: one in three positives is a false positive.
- Negative predictive value (NPV) = 855 / 865 = **98.8%**.

**Same test, prevalence 1%** (10,000 people: 100 with the disease and 9,900 without): TP = 90, FN = 10, TN = 9,405, FP = 495. PPV = 90 / 585 = **15.4%**. Sensitivity and specificity have not changed, but now **more than eight in ten positives are false**. This is why **a positive test in a low-prevalence population is often a false positive**, and why [a positive screening result does not mean you have the disease](../../preguntas-frecuentes/un-positivo-en-un-cribado-significa-que-tengo-la-enfermedad/). You can repeat the calculation with the [sensitivity, specificity and predictive values calculator](../../calculadoras/calculadora-de-sensibilidad-especificidad-y-valores-predictivos/).

## How they are interpreted

| Measure | Formula | Question it answers | Depends on prevalence |
|---|---|---|---|
| Sensitivity | TP / (TP + FN) | If I have the disease, will it detect it? | In principle no* |
| Specificity | TN / (TN + FP) | If I do not, will it be negative? | In principle no* |
| PPV | TP / (TP + FP) | If I tested positive, do I have it? | **Yes** |
| NPV | TN / (TN + FN) | If I tested negative, am I clear? | **Yes** |
| LR+ (positive likelihood ratio) | Sensitivity / (1 − specificity) | How much does a positive raise the probability of disease? | No |
| LR− | (1 − sensitivity) / specificity | How much does a negative lower it? | No |

\* They can vary with the disease **spectrum**: a test detects severe cases better than mild ones, so its sensitivity will be higher in hospital than in primary care.

In the example: LR+ = 0.90 / 0.05 = **18**; LR− = 0.10 / 0.95 = **0.11**. An LR+ above 10 or an LR− below 0.1 changes the probability of disease substantially. **Youden's index** (sensitivity + specificity − 1 = 0.85) summarises performance in a single number.

Two handy mnemonics: **SnNout** (with a highly **s**e**n**sitive test, a **n**egative rules **out**) and **SpPin** (with a highly **sp**ecific test, a **p**ositive rules **in**). They are approximations: the result also depends on the pre-test probability.

## The cut-off and the ROC curve

Many tests give a continuous value (glucose, PSA, an antibody level). Choosing where to set the "positive" threshold gains sensitivity at the cost of specificity, or vice versa:

- **Low threshold:** detects almost all cases (high sensitivity), with more false positives.
- **High threshold:** few false positives (high specificity), but cases are missed.

The **ROC curve** plots sensitivity against (1 − specificity) for every possible threshold. The **area under the curve** (AUC) ranges from 0.5 (no better than tossing a coin) to 1 (a perfect test). Choosing the threshold is not only a statistical decision: it depends on what costs more, a false negative (missing a cancer or an [HIV infection](../../enfermedades/vih-y-sida/)) or a false positive (anxiety, invasive tests, [overdiagnosis](../sobrediagnostico/)).

## Tests in series and in parallel

| Strategy | How | Effect | Example |
|---|---|---|---|
| **In series** | The second test is done only if the first is positive; positive if both are | Raises specificity, lowers sensitivity | HIV screening with a confirmatory test; [bowel cancer screening](../../prevencion-y-salud-publica/cribado-de-cancer-colorrectal/) with a faecal immunochemical test followed by colonoscopy |
| **In parallel** | Both are done; positive if either is | Raises sensitivity, lowers specificity | Emergency settings, when no case can be missed |

**Example** (invented, assuming independent tests): test A with sensitivity 0.90 and specificity 0.95; test B with 0.80 and 0.90.

- In series: sensitivity = 0.90 × 0.80 = **0.72**; specificity = 1 − (0.05 × 0.10) = **0.995**.
- In parallel: sensitivity = 1 − (0.10 × 0.20) = **0.98**; specificity = 0.95 × 0.90 = **0.855**.

## Real examples

- **Rapid SARS-CoV-2 antigen tests.** The Cochrane review by Dinnes and colleagues (2022) estimated an average sensitivity of around 73% in people with symptoms, and considerably lower in people without symptoms, with specificity above 99%. That is why a negative result in a symptomatic person at the height of a [COVID-19](../../enfermedades/covid-19/) wave did not rule out infection, whereas a positive was very reliable.
- **Tuberculosis.** WHO regularly reviews the accuracy of rapid molecular tests; its consolidated diagnostic guidance was updated in 2024 and again in 2025, and recommends rapid molecular tests as the initial test instead of sputum smear microscopy, because of their higher sensitivity.
- **Population screening.** In [breast screening](../../prevencion-y-salud-publica/cribado-de-cancer-de-mama/) and [newborn screening](../../prevencion-y-salud-publica/cribado-neonatal/), low prevalence means that most initial positives are false and need confirmatory tests.

**Important**: a diagnostic accuracy study can overestimate sensitivity if only people who tested positive are checked with the reference standard (**verification bias**) or if severe cases are compared with very healthy people (**spectrum bias**). The [STARD](../../guias-y-recursos/stard/) guideline sets out how to report such studies, and the QUADAS-2 tool how to assess their risk of [bias](../sesgos-en-epidemiologia/).

## Common mistakes, including in the media

- "**The test is 99% reliable**": sensitivity, specificity or PPV? They are not the same.
- Applying to the general population a sensitivity obtained in hospital inpatients.
- Thinking that repeating the same test corrects a false positive: if the error is systematic (cross-reaction), it will recur.
- Forgetting the confidence interval: a 95% sensitivity calculated from 20 patients is very imprecise (see [confidence intervals](../intervalos-de-confianza-y-valor-p/)).

## Typical exam questions

**1. Of 200 people with the disease, 180 test positive; of 800 without it, 40 test positive. Calculate sensitivity and specificity.** Answer: sensitivity 180 / 200 = **90%**; specificity 760 / 800 = **95%**.

**2. Which measure changes if the same test is used in a population with lower prevalence?** Answer: the **predictive values** (PPV falls and NPV rises).

**3. For screening in which no case should be missed, is sensitivity or specificity prioritised?** Answer: **sensitivity**, with positives then confirmed by a more specific test.

## Sources

1. Celentano DD, Szklo M, Farag YMK. *Gordis Epidemiology*. 7th ed. Philadelphia: Elsevier; 2024.
2. World Health Organization. WHO consolidated guidelines on tuberculosis. Module 3: diagnosis. Geneva: WHO; 2025.
3. World Health Organization. WHO consolidated guidelines on tuberculosis. Module 3: diagnosis. Rapid diagnostics for tuberculosis detection. 3rd ed. Geneva: WHO; 2024.
4. Deeks JJ, Bossuyt PM, Leeflang MM, Takwoingi Y (eds). *Cochrane Handbook for Systematic Reviews of Diagnostic Test Accuracy*. Version 2.0. Cochrane; 2023.
5. Dinnes J, Sharma P, Berhane S, et al. Rapid, point-of-care antigen tests for diagnosis of SARS-CoV-2 infection. *Cochrane Database Syst Rev*. 2022;7:CD013705.
6. Bossuyt PM, Reitsma JB, Bruns DE, et al. STARD 2015: an updated list of essential items for reporting diagnostic accuracy studies. *BMJ*. 2015;351:h5527.
7. Whiting PF, Rutjes AWS, Westwood ME, et al. QUADAS-2: a revised tool for the quality assessment of diagnostic accuracy studies. *Ann Intern Med*. 2011;155(8):529-536.
8. Yerushalmy J. Statistical problems in assessing methods of medical diagnosis, with special reference to X-ray techniques. *Public Health Rep*. 1947;62(40):1432-1449.
