---
title: Odds ratio
desc: The measure of association of case-control studies and logistic regression. What odds are, how the odds ratio is calculated with the 2×2 table, the real example of Doll and Hill in 1950, when it resembles the relative risk and when it misleads.
img: concep-odds-ratio
img_alt: Diagram showing how an odds ratio is calculated
img_pie: The odds ratio compares the odds of exposure between cases and controls.
health: si
grupo: Measuring association
rel: conceptos-y-metodos/riesgo-relativo, conceptos-y-metodos/estudios-de-casos-y-controles, conceptos-y-metodos/confusion-y-modificacion-del-efecto, calculadoras/calculadora-de-tabla-2-2, personajes/richard-doll-y-austin-bradford-hill, vacunas/eficacia-y-efectividad-vacunal
---
**In brief**

- **What it measures:** The strength of the association between an exposure and a disease, comparing the *odds* (the ratio between the probability that something happens and the probability that it does not) in two groups.
- **How it is calculated:** OR = (a × d) / (b × c) in a 2×2 table. It is the measure proper to case-control studies and the natural output of logistic regression.
- **How to interpret it:** OR = 1, no association; OR > 1, the exposure is more common among cases (risk factor); OR < 1, less common (protective factor). If the disease is rare, the OR approximates the relative risk.
- **Common mistakes:** Reading an OR as if it were a relative risk when the outcome is common (it exaggerates the effect) and confusing odds with probability.

## What odds are

The **odds** of an event are the ratio between the **probability that it happens** and the **probability that it does not**: odds = p / (1 − p). It is the language of betting: if a horse has a 20% probability of winning, its odds are 0.20 / 0.80 = 0.25, that is, "1 to 4".

| Probability (p) | Odds = p / (1 − p) |
|---|---|
| 1% | 0.0101 |
| 10% | 0.111 |
| 20% | 0.25 |
| 50% | 1 |
| 80% | 4 |

When the probability is small, **odds and probability are almost the same**; when it is large, they diverge sharply. Almost everything you need to know about the odds ratio follows from this.

## What the odds ratio is

The **odds ratio (OR)** is the ratio of two odds. In a [case-control study](../estudios-de-casos-y-controles/), the **odds of exposure** are compared between cases (people with the disease) and controls (people without it). Thanks to a mathematical property, that OR is identical to the ratio of the **odds of disease** between exposed and unexposed people, which is what we want to know. So although incidence and [relative risk](../riesgo-relativo/) cannot be calculated in a case-control study, the OR can be estimated.

### Formula

| | Cases | Controls |
|---|---|---|
| **Exposed** | a | b |
| **Unexposed** | c | d |

- Odds of exposure among cases = a / c
- Odds of exposure among controls = b / d
- **OR = (a/c) / (b/d) = (a × d) / (b × c)** (the "cross-product")

### 95% confidence interval (Woolf's method)

- SE[ln(OR)] = square root of (1/a + 1/b + 1/c + 1/d)
- 95% CI = exp[ln(OR) ± 1.96 × SE]

## A real worked example: Doll and Hill, 1950

In 1950, [Richard Doll and Austin Bradford Hill](../../personajes/richard-doll-y-austin-bradford-hill/) published in the *BMJ* a case-control study in London hospitals. Among **649 men with lung cancer**, only **2** were non-smokers; among **649 male controls** with other diseases, matched for age, **27** were non-smokers.

| | Cases (lung cancer) | Controls |
|---|---|---|
| **Smokers** | 647 | 622 |
| **Non-smokers** | 2 | 27 |

Step by step (our own calculation with the published data):

1. **Odds of smoking among cases** = 647 / 2 = 323.5.
2. **Odds of smoking among controls** = 622 / 27 = 23.0.
3. **OR** = 323.5 / 23.0 = (647 × 27) / (622 × 2) = 17,469 / 1,244 = **14.0**.
4. **95% CI**: 1/647 + 1/622 + 1/2 + 1/27 = 0.0015 + 0.0016 + 0.5000 + 0.0370 = 0.5402; square root = 0.735; 1.96 × 0.735 = 1.44. Since ln(14.0) = 2.64, the interval runs from exp(1.20) = **3.3** to exp(4.08) = **59**.

The interval is very wide because **there were only 2 non-smoking cases**: the smallest cell dominates precision. Even so, the lower limit (3.3) indicates a strong association. The British Doctors cohort study that the same authors began in 1951 later confirmed the finding. More context in [smoking](../../enfermedades/tabaquismo/).

## When it resembles the relative risk and when it does not

### Worked example (invented)

Two imaginary cohorts of 1,000 exposed and 1,000 unexposed people:

| Situation | Cases among exposed | Cases among unexposed | RR | OR |
|---|---|---|---|---|
| Rare disease | 20 (2%) | 10 (1%) | 2.0 | (20 × 990) / (980 × 10) = **2.02** |
| Common disease | 400 (40%) | 200 (20%) | 2.0 | (400 × 800) / (600 × 200) = **2.67** |

With a rare outcome (below 10%, as a rule of thumb), OR ≈ RR. With a common outcome, the OR **moves further from 1 than the RR** and exaggerates the impression of effect. If the risk among the unexposed (P0) is known, the RR can be approximated with Zhang and Yu's formula: **RR ≈ OR / (1 − P0 + P0 × OR)**. In the second example: 2.67 / (1 − 0.2 + 0.2 × 2.67) = 2.67 / 1.334 = **2.0**.

Moreover, if controls in a case-control study are selected by **incidence density sampling** (from people at risk at the time each case occurs), the OR directly estimates the **rate ratio**, even if the disease is not rare.

## How to interpret it

| OR value | Interpretation |
|---|---|
| OR = 1 | No association |
| OR > 1 | The exposure is associated with higher odds of disease |
| OR < 1 | The exposure is associated with lower odds (possible protective effect) |
| 95% CI includes 1 | Compatible with no association |

## Where the odds ratio appears

- **Case-control studies**, especially in [outbreak investigation](../../vigilancia-y-control/investigacion-de-un-brote-paso-a-paso/): what the ill and healthy guests at a banquet ate is compared. Case-control studies helped link denatured rapeseed oil to the [toxic oil syndrome of 1981](../../brotes-y-pandemias/sindrome-del-aceite-toxico-1981/) in Spain.
- **Logistic regression:** the exponential of each coefficient is an OR **adjusted** for the other variables, the usual tool for controlling [confounding](../confusion-y-modificacion-del-efecto/).
- **Matched case-control studies:** the OR is calculated from the discordant pairs: OR = pairs in which only the case is exposed / pairs in which only the control is exposed.
- **Test-negative design for vaccines:** people with symptoms who test positive are compared with those who test negative; [vaccine effectiveness](../../vacunas/eficacia-y-efectividad-vacunal/) is (1 − OR) × 100. European networks use this method every season for influenza and COVID-19.
- **Meta-analyses** of binary outcomes, where the OR has convenient mathematical properties (see [systematic reviews and meta-analysis](../revisiones-sistematicas-y-metaanalisis/)).

## Common interpretation mistakes

1. **"OR = 3: three times the risk."** Only roughly true if the disease is rare. With common outcomes, the OR overestimates the RR.
2. **Confusing odds with probability.** Odds of 1 equal a probability of 50%, not 100%.
3. **Forgetting the biases specific to case-control studies**: selection of controls and recall by cases (see [bias in epidemiology](../sesgos-en-epidemiologia/)). A very precise OR can still be biased.
4. **Comparing ORs adjusted for different variables** across studies as if they measured the same thing: the OR changes when variables are added to the model even without confounding (it is "non-collapsible").
5. **Ignoring the confidence interval**, especially when a cell has very few cases, as in the 1950 example. The [confidence interval calculator](../../calculadoras/calculadora-de-intervalos-de-confianza/) helps to see this.

The [STROBE](../../guias-y-recursos/strobe/) guideline recommends presenting unadjusted and adjusted estimates, stating which variables were adjusted for and, where relevant, also giving absolute risks.

## Typical exam questions

**1. In a case-control study, 40 of 100 cases and 20 of 100 controls were exposed. Calculate the OR.**
OR = (40 × 80) / (60 × 20) = 3,200 / 1,200 = **2.67**.

**2. Why is the OR calculated in a case-control study rather than the RR?**
Because the proportion of cases is set by the researcher; incidence is unknown, but the exposure OR equals the disease OR and, if the disease is rare, it approximates the RR.

**3. A trial with an outcome occurring in 30% of the control group gives OR = 0.5. Does the drug halve the risk?**
No: with a common outcome the OR exaggerates the effect. Using Zhang and Yu's formula, RR ≈ 0.5 / (1 − 0.3 + 0.3 × 0.5) = 0.5 / 0.85 ≈ **0.59**, a relative reduction of about 41%.

## Sources

1. Celentano DD, Szklo M, Farag Y. *Gordis Epidemiology*. 7th ed. Philadelphia: Elsevier; 2024.
2. Hopewell S, Chan AW, Collins GS, et al. CONSORT 2025 statement: updated guideline for reporting randomised trials. *BMJ*. 2025;389:e081123.
3. Rothman KJ, Greenland S, Lash TL, et al. *Modern Epidemiology*. 4th ed. Philadelphia: Wolters Kluwer; 2021.
4. Doll R, Hill AB. Smoking and carcinoma of the lung: preliminary report. *BMJ*. 1950;2:739-748.
5. Zhang J, Yu KF. What's the relative risk? A method of correcting the odds ratio in cohort studies of common outcomes. *JAMA*. 1998;280:1690-1691.
6. Von Elm E, Altman DG, Egger M, et al. The Strengthening the Reporting of Observational Studies in Epidemiology (STROBE) statement: guidelines for reporting observational studies. *Lancet*. 2007;370:1453-1457.
7. European Centre for Disease Prevention and Control. *Field Epidemiology Manual* (FEM Wiki). Stockholm: ECDC.

*Sources reviewed and updated in December 2026.*
