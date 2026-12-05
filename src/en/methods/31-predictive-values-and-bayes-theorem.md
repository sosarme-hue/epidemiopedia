---
title: Predictive values and Bayes' theorem
desc: Why a positive result does not mean the same in screening as in the clinic: positive and negative predictive value, the role of prevalence, Bayes' theorem and likelihood ratios, with worked examples step by step.
img: concep-valores-predictivos-y-teore
img_alt: Positive COVID-19 rapid antigen test
img_pie: The meaning of a result depends both on the test and on how common the disease is in the person tested.
health: si
grupo: Tests and screening
rel: conceptos-y-metodos/sensibilidad-y-especificidad, calculadoras/calculadora-de-sensibilidad-especificidad-y-valores-predictivos, conceptos-y-metodos/criterios-de-un-buen-cribado, conceptos-y-metodos/sobrediagnostico, preguntas-frecuentes/un-positivo-en-un-cribado-significa-que-tengo-la-enfermedad
---
**In brief**

- **What it measures:** The positive predictive value (PPV) is the probability of having the disease when the test is positive; the negative predictive value (NPV) is the probability of not having it when the test is negative. They answer the question patients actually ask.
- **How it is calculated:** From the 2×2 table (PPV = true positives / all positives) or with Bayes' theorem, which combines sensitivity, specificity and **prevalence** (prior probability).
- **How it is interpreted:** The same test has a high PPV where the disease is common and a low PPV where it is rare. In low-prevalence screening, **many positives are false positives**.
- **Common mistakes:** Confusing sensitivity with PPV, transferring predictive values from one study population to another, and forgetting that a negative result in someone with high suspicion rules nothing out.

## What predictive values are

[Sensitivity and specificity](../sensibilidad-y-especificidad/) describe the test: how many people with the disease it detects and how many healthy people it classifies correctly. But someone who has just received a result wants to know something else: **"given that I tested positive, how likely am I to have the disease?"** That is the question predictive values answer.

- **Positive predictive value (PPV):** the proportion of people with a positive result who really have the disease.
- **Negative predictive value (NPV):** the proportion of people with a negative result who really do not have it.

The difference is one of direction. Sensitivity starts from the people with the disease and looks at the result; PPV starts from the result and looks for the disease. Mixing them up is what logicians call the **fallacy of the inverted conditional**, known in court as the "prosecutor's fallacy".

## Formulae

Using the classic 2×2 table:

| | Disease | No disease | Total |
|---|---|---|---|
| Test positive | a (true positives, TP) | b (false positives, FP) | a + b |
| Test negative | c (false negatives, FN) | d (true negatives, TN) | c + d |
| Total | a + c | b + d | N |

- Sensitivity (Se) = a / (a + c)
- Specificity (Sp) = d / (b + d)
- **PPV = a / (a + b)**
- **NPV = d / (c + d)**
- Prevalence (P) = (a + c) / N

When we do not have the table, only the sensitivity and specificity reported by a study and the prevalence in our own population, we use **Bayes' theorem**:

- **PPV = (Se × P) / [Se × P + (1 − Sp) × (1 − P)]**
- **NPV = [Sp × (1 − P)] / [Sp × (1 − P) + (1 − Se) × P]**

[Prevalence](../incidencia-y-prevalencia/) enters the formula as the **prior (pre-test) probability**: what we knew before testing. The result is the **posterior (post-test) probability**.

## Worked numerical example

**Example (invented data).** A test has a sensitivity of 90% and a specificity of 95%. We apply it to 10,000 people in two settings.

### Setting A: population screening (prevalence 1%)

1. With disease: 1% of 10,000 = **100**. Without: **9,900**.
2. True positives: 90% of 100 = **90**. False negatives: **10**.
3. True negatives: 95% of 9,900 = **9,405**. False positives: 9,900 − 9,405 = **495**.
4. All positives: 90 + 495 = 585. **PPV = 90 / 585 = 15.4%**.
5. All negatives: 10 + 9,405 = 9,415. **NPV = 9,405 / 9,415 = 99.9%**.

Out of every 100 positives, **only about 15 have the disease**. The other 85 are false positives who will need confirmatory tests, with the anxiety and cost that entails.

### Setting B: symptomatic patients in clinic (prevalence 30%)

1. With disease: **3,000**. Without: **7,000**.
2. TP = 2,700; FN = 300.
3. TN = 6,650; FP = 350.
4. **PPV = 2,700 / 3,050 = 88.5%**.
5. **NPV = 6,650 / 6,950 = 95.7%**.

| | Prevalence 1% | Prevalence 30% |
|---|---|---|
| Sensitivity | 90% | 90% |
| Specificity | 95% | 95% |
| PPV | 15.4% | 88.5% |
| NPV | 99.9% | 95.7% |

**Same test, same laboratory, opposite conclusions.** As prevalence rises, PPV rises and NPV falls. That is why one of the ideas this site keeps repeating is that **a positive test in a low-prevalence population is often a false positive**. You can repeat the calculation with your own figures in the [sensitivity, specificity and predictive value calculator](../../calculadoras/calculadora-de-sensibilidad-especificidad-y-valores-predictivos/).

## Likelihood ratios: Bayes in odds form

Clinicians often prefer **likelihood ratios**, because they do not depend on prevalence and can be chained easily:

- **LR+ = Se / (1 − Sp)**: how much more likely a positive result is in someone with the disease than in someone without it.
- **LR− = (1 − Se) / Sp**: how much more likely a negative result is in someone with the disease than in someone without it.

Bayes' theorem is then written in terms of odds, as with the [odds ratio](../odds-ratio/):

- Prior odds = P / (1 − P)
- **Posterior odds = prior odds × LR**
- Posterior probability = posterior odds / (1 + posterior odds)

**Example (continued).** LR+ = 0.90 / 0.05 = **18**. LR− = 0.10 / 0.95 = **0.105**. With a prevalence of 1%: prior odds = 0.01 / 0.99 = 0.0101; posterior odds = 0.0101 × 18 = 0.182; probability = 0.182 / 1.182 = **15.4%**, the same PPV as before.

| Likelihood ratio | Effect on suspicion |
|---|---|
| LR+ > 10 | Large change: usually rules in unless the prior probability was very low |
| LR+ 5-10 | Moderate change |
| LR+ 2-5 | Small change |
| LR 0.5-2 | Practically no change |
| LR− 0.1-0.2 | Moderate decrease |
| LR− < 0.1 | Large decrease: usually rules out unless the prior probability was high |

Fagan's nomogram (1975) lets you do this calculation with a ruler on paper.

## How to interpret them

- **PPV depends on prevalence, on specificity and, to a lesser extent, on sensitivity.** For rare diseases, even a specificity of 99% produces more false positives than true ones.
- **NPV is almost always high when the disease is rare**, even if the test is not very sensitive: nearly everyone was healthy before testing.
- **Serial testing.** If positives undergo a second, independent test, the posterior probability after the first becomes the prior probability for the second. This is the logic behind confirmation algorithms for [HIV](../../enfermedades/vih-y-sida/) or [newborn screening](../../prevencion-y-salud-publica/cribado-neonatal/): a highly sensitive test to screen and a highly specific one to confirm.
- **Prevalence is not just a population figure**: it is the prior probability for *that* person, which depends on their symptoms, age or exposure. A close contact of a case does not have the same prior probability as someone picked at random.

## A real example: COVID-19 antigen tests

The Cochrane review of rapid SARS-CoV-2 antigen tests in **asymptomatic** people, updated in 2025, estimated an average sensitivity of **55.0%** and a specificity of **99.5%**. Let us apply Bayes (an **example** calculation with those figures):

- With a prevalence of 0.5% (100,000 people): 500 infected → 275 true positives; 99,500 uninfected → about 498 false positives. **PPV ≈ 36%**.
- With a prevalence of 5% at the height of a wave: 5,000 infected → 2,750 true positives; 95,000 uninfected → 475 false positives. **PPV ≈ 85%**.

A specificity of 99.5% sounds excellent, but when hardly anyone is infected, that 0.5% error outweighs the true cases. The same happens with mammography in [breast cancer screening](../../prevencion-y-salud-publica/cribado-de-cancer-de-mama/): most women recalled after a mammogram do not have cancer.

## The Harvard experiment (1978)

Casscells, Schoenberger and Graboys asked 60 students and doctors at Harvard teaching hospitals: "If a test for a disease with a prevalence of 1/1,000 has a false positive rate of 5%, what is the chance that a person with a positive result has the disease?" The most common answer, given by almost half, was **95%**. The correct answer, assuming perfect sensitivity, is **about 2%** (1 true positive against some 50 false positives), and only 11 participants gave it. Decades later, Gerd Gigerenzer and colleagues showed that the error falls sharply when data are presented as **natural frequencies** ("out of every 1,000 people…") instead of conditional percentages: this is the recommended format in [risk communication](../../vigilancia-y-control/comunicacion-de-riesgos/).

## Common misinterpretations

**Important:** when you read headlines such as "a test that is 99% accurate", remember that without the prevalence in the population where it will be used, that number does not tell you how many positives will be false.

- **Confusing sensitivity with PPV.** "The test detects 90% of cases" does not mean "90% of positives have the disease".
- **Transferring predictive values** from a hospital study (high prevalence) to population screening (low prevalence). That is why the [STARD](../../guias-y-recursos/stard/) guideline asks authors to describe participants in detail.
- **Considering the disease ruled out after a negative** in someone with typical symptoms: with a high prior probability, NPV may be mediocre.
- **Forgetting the disease spectrum.** Sensitivity is usually higher in advanced cases than in the mild ones that screening looks for ([spectrum bias](../sesgos-en-epidemiologia/)).
- **Piling up tests without thinking.** Every extra test in a healthy person adds opportunities for false positives and [overdiagnosis](../sobrediagnostico/).

## Relationship with other measures

- With **sensitivity and specificity**: they are the "intrinsic properties" which, together with prevalence, determine predictive values.
- With the **principles of screening**: a programme is only acceptable if the PPV is reasonable and safe diagnostic confirmation exists ([principles of screening](../criterios-de-un-buen-cribado/)).
- With **Bayesian inference** in general: the same logic (prior probability × likelihood) helps interpret a [p-value](../intervalos-de-confianza-y-valor-p/) or a single study with a surprising result.

## Typical exam questions

**1. A test with Se 80% and Sp 90% is applied to a population with a prevalence of 10%. What is the PPV?**
Per 1,000 people: 100 with disease → 80 TP; 900 without → 90 FP. PPV = 80 / 170 = **47%**.

**2. If prevalence falls, what happens to sensitivity, specificity, PPV and NPV?**
Sensitivity and specificity do not change (in theory); **PPV falls and NPV rises**.

**3. A test has LR+ = 10. The prior probability is 20%. What is the posterior probability?**
Prior odds = 0.25; posterior odds = 2.5; probability = 2.5 / 3.5 = **71%**.

## Sources

1. Celentano DD, Szklo M. *Gordis Epidemiology*. 7th ed. Philadelphia: Elsevier; 2024.
2. Rapid, point-of-care antigen tests for diagnosis of SARS-CoV-2 infection. *Cochrane Database Syst Rev*. 2025; CD013705.pub4. [PubMed record](https://pubmed.ncbi.nlm.nih.gov/41312797/).
3. Casscells W, Schoenberger A, Graboys TB. Interpretation by physicians of clinical laboratory results. *N Engl J Med*. 1978;299(18):999-1001.
4. Gigerenzer G, Gaissmaier W, Kurz-Milcke E, Schwartz LM, Woloshin S. Helping doctors and patients make sense of health statistics. *Psychol Sci Public Interest*. 2007;8(2):53-96.
5. Fagan TJ. Nomogram for Bayes's theorem. *N Engl J Med*. 1975;293(5):257.
6. US Preventive Services Task Force. Screening for breast cancer: US Preventive Services Task Force recommendation statement. *JAMA*. 2024;331(22):1918-1930.
7. Porta M, ed. *A Dictionary of Epidemiology*. 6th ed. Oxford University Press; 2014.
