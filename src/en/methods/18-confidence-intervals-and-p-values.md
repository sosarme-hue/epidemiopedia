---
title: Confidence intervals and p-values
desc: What a 95% confidence interval and a p-value really say, how to calculate them for a proportion and a relative risk, why "not significant" does not mean "no effect" and the most widespread misunderstandings in papers and headlines.
img: concep-intervalos-de-confianza-y-v
img_alt: Illustration of 95% confidence intervals from repeated sampling
img_pie: Each confidence interval shows the range of values compatible with the data around an estimate.
health: si
grupo: Measuring association
rel: calculadoras/calculadora-de-intervalos-de-confianza, conceptos-y-metodos/riesgo-relativo, conceptos-y-metodos/sesgos-en-epidemiologia, calculadoras/calculadora-de-tamano-muestral, preguntas-frecuentes/por-que-un-estudio-dice-una-cosa-y-otro-la-contraria, conceptos-y-metodos/revisiones-sistematicas-y-metaanalisis
---
**In brief**

- **What it measures:** The **confidence interval (CI)** expresses the **precision** of an estimate (a prevalence, a relative risk): the range of values compatible with the data. The **p-value** measures how incompatible the data are with a specific hypothesis, almost always that of "no effect".
- **How it is calculated:** For a proportion, 95% CI = p ± 1.96 × √[p(1 − p)/n]. For a relative risk, it is calculated on the log scale: exp[ln RR ± 1.96 × SE]. The p-value comes from the test statistic (for example, z = estimate / standard error).
- **How it is interpreted:** An RR of 2.0 (95% CI 1.1 to 3.7) indicates a probably increased risk of uncertain size, between just over 10% higher and almost four times higher. A p of 0.03 indicates that data this extreme would be uncommon if there were no effect (and everything else were correct).
- **Common mistakes:** Believing that p is the probability that the null hypothesis is true, that "not significant" proves no effect, that statistical significance equals clinical importance and that the CI protects against bias.

## Why we need them

Every epidemiological study works with a **sample**, not the whole population. If we repeated the study with another sample, we would get a slightly different result purely by chance: this is **random error**. The confidence interval and the p-value quantify that random error, and **only that**. They say nothing about systematic errors ([biases](../sesgos-en-epidemiologia/)) or [confounding](../confusion-y-modificacion-del-efecto/), which often matter more.

## The confidence interval

### Correct definition

A 95% CI is an interval calculated by a method that, if the study were repeated many times under the same conditions, **would contain the true value in 95% of repetitions**. In practice it is read as the **range of values reasonably compatible with the data**, given the model. What it is not: a 95% probability that the true value lies within *this* particular interval (that reading belongs to Bayesian credible intervals).

### Formulas

| Estimate | Standard error (SE) | 95% CI |
|---|---|---|
| Proportion p (n subjects) | √[p(1 − p)/n] | p ± 1.96 × SE |
| Mean (standard deviation s) | s / √n | mean ± 1.96 × SE |
| Risk difference | √[p1(1 − p1)/n1 + p2(1 − p2)/n2] | RD ± 1.96 × SE |
| Relative risk (2×2 table) | SE(ln RR) = √[1/a − 1/(a+b) + 1/c − 1/(c+d)] | exp(ln RR ± 1.96 × SE) |
| [Odds ratio](../odds-ratio/) | SE(ln OR) = √(1/a + 1/b + 1/c + 1/d) | exp(ln OR ± 1.96 × SE) |

The 1.96 corresponds to 95%; for 90% use 1.645 and for 99%, 2.576. With small samples or extreme proportions, exact methods or the Wilson method are used. The [confidence interval calculator](../../calculadoras/calculadora-de-intervalos-de-confianza/) applies these formulas.

### Worked example 1: a prevalence

**Example (invented data).** In a survey, 120 of 400 adults are overweight.

1. p = 120 / 400 = **0.30** (30%).
2. SE = √(0.30 × 0.70 / 400) = √0.000525 = **0.0229**.
3. 1.96 × 0.0229 = **0.045**.
4. 95% CI = 0.30 ± 0.045 → **25.5% to 34.5%**.

With 1,600 people and the same proportion, the SE halves (0.0115) and the CI would be 27.8% to 32.2%: **quadrupling the sample halves the width of the interval**. That is why the [sample size](../../calculadoras/calculadora-de-tamano-muestral/) is calculated before starting.

### Worked example 2: a relative risk

**Example (invented data).** In a cohort, 30 of 1,000 exposed and 15 of 1,000 unexposed people fall ill.

1. [RR](../riesgo-relativo/) = (30/1,000) / (15/1,000) = **2.0**; ln 2.0 = 0.693.
2. SE(ln RR) = √(1/30 − 1/1,000 + 1/15 − 1/1,000) = √(0.0333 − 0.001 + 0.0667 − 0.001) = √0.098 = **0.313**.
3. 1.96 × 0.313 = 0.614 → limits on the log scale: 0.693 − 0.614 = 0.080 and 0.693 + 0.614 = 1.307.
4. Back on the original scale: exp(0.080) = **1.08** and exp(1.307) = **3.69**.
5. Result: **RR = 2.0 (95% CI 1.08 to 3.69)**. The interval is not symmetrical around 2: this is normal for ratio measures.

## The p-value

### Correct definition

The p-value is the **probability of obtaining a result at least as extreme as the one observed if the null hypothesis were true** (for example, RR = 1) **and all the assumptions of the model held** (no bias, no selective analysis, correct model).

In the example above: z = ln RR / SE = 0.693 / 0.313 = 2.21, which corresponds to a **two-sided p ≈ 0.027**. If the factor had no effect at all, we would see an association this strong or stronger in 2.7% of similar studies.

### From the 0.05 threshold to today

Ronald Fisher popularised 0.05 as a rough benchmark in the 1920s; Jerzy Neyman and Egon Pearson later formalised hypothesis testing with type I errors (α, false positive) and type II errors (β, false negative; power is 1 − β). The blend of the two approaches produced the habit of splitting results into "significant" and "non-significant". The American Statistical Association (2016) warned that the p-value does not measure the size of an effect or the importance of a result, and that conclusions should not rest solely on whether it crosses a threshold. In 2019, more than 800 researchers signed a call in *Nature* to abandon the dichotomy of "statistical significance". Others proposed lowering the threshold to 0.005 for claims of new discoveries (Benjamin and colleagues, 2018). In epidemiology, the general recommendation is to **report the estimate with its confidence interval** and to use the p-value, if at all, as a continuous measure.

## How to read them together

| Result | Reading |
|---|---|
| RR 2.0 (95% CI 1.08-3.69); p = 0.03 | Association compatible with a small or a large effect; data not very compatible with RR = 1 |
| RR 1.05 (95% CI 1.01-1.09); p = 0.01 | Statistically significant but a small effect: does it matter clinically? (typical of huge samples) |
| RR 1.8 (95% CI 0.9-3.6); p = 0.10 | **Inconclusive**: compatible with no effect and with almost four times the risk; not precise enough |
| RR 1.0 (95% CI 0.95-1.05) | Evidence that there is no relevant effect: the interval is narrow around 1 |

The link between them: if the 95% CI of a ratio **does not include 1** (or that of a difference does not include 0), the two-sided p is below 0.05, and vice versa.

**Important**

"Not significant" **does not mean** "no effect". As Altman and Bland put it in the *BMJ* (1995), absence of evidence is not evidence of absence. A small study with RR 1.8 and p = 0.10 does not show that the exposure is harmless: it only shows that it lacks precision. Conversely, a tiny p in a sample of millions may go with a trivial effect or with bias.

## Common mistakes (including in the media)

Greenland and colleagues (2016) listed 25 common misinterpretations. The most frequent:

1. **"p = 0.03 means there is a 3% probability that the result is due to chance"** or that the null hypothesis is true. Wrong: p is calculated assuming the null is true.
2. **"p = 0.05 means a 95% probability that the effect is real".** Wrong.
3. **Comparing significance:** one study with p = 0.04 and another with p = 0.20 do not necessarily contradict each other; their intervals may overlap almost completely (see [why does one study say one thing and another the opposite?](../../preguntas-frecuentes/por-que-un-estudio-dice-una-cosa-y-otro-la-contraria/)).
4. **Multiple comparisons and p-hacking:** with 20 independent analyses and no real effect, on average one p < 0.05 is expected by chance. The main analysis must be pre-specified.
5. **Believing the CI reflects all uncertainty:** it does not include selection bias, information bias or confounding (see [internal and external validity](../validez-interna-y-externa/)).
6. **Confusing significance with causation:** a small p in an observational study does not turn [correlation into causation](../correlacion-no-es-causalidad/).

## Relationship with other measures and designs

- In [meta-analyses](../revisiones-sistematicas-y-metaanalisis/), the forest plot shows each study with its CI; pooling produces a narrower interval.
- The [GRADE](../piramide-de-la-evidencia-y-grade/) system rates down the certainty of evidence for **imprecision** when the CI is wide or includes both important benefit and harm.
- The interval of the [NNT](../numero-necesario-a-tratar/) is obtained by inverting that of the risk difference.
- The **CONSORT 2025** statement asks [randomised trials](../ensayos-clinicos-aleatorizados/) to report, for each outcome, the estimated effect size and its precision (such as the 95% CI).

## Typical exam questions

**1. A study obtains OR = 1.6 (95% CI 0.8 to 3.2). Is it significant at α = 0.05?**
No: the interval includes 1. The result is inconclusive; it does not show that there is no association.

**2. What happens to the width of the CI if the sample size is multiplied by 4?**
It roughly halves, because the standard error is proportional to 1/√n.

**3. What is a type II error?**
Failing to reject the null hypothesis when it is false (false negative). Its probability is β; power (1 − β) is usually set at 80% or 90% when calculating sample size.

## Sources

1. Greenland S, Senn SJ, Rothman KJ, et al. Statistical tests, P values, confidence intervals, and power: a guide to misinterpretations. *Eur J Epidemiol*. 2016;31(4):337-350.
2. Wasserstein RL, Lazar NA. The ASA statement on p-values: context, process, and purpose. *Am Stat*. 2016;70(2):129-133.
3. Amrhein V, Greenland S, McShane B. Scientists rise up against statistical significance. *Nature*. 2019;567(7748):305-307.
4. Benjamin DJ, Berger JO, Johannesson M, et al. Redefine statistical significance. *Nat Hum Behav*. 2018;2(1):6-10.
5. Altman DG, Bland JM. Absence of evidence is not evidence of absence. *BMJ*. 1995;311(7003):485.
6. Hopewell S, Chan AW, Collins GS, et al. CONSORT 2025 statement: updated guideline for reporting randomised trials. *BMJ*. 2025;389:e081123.
7. Celentano DD, Szklo M, Farag YMK. *Gordis Epidemiology*. 7th ed. Philadelphia: Elsevier; 2024.
8. Hernán MA, Robins JM. *Causal Inference: What If*. Boca Raton: Chapman & Hall/CRC; 2025 (revised online version, 2024).
9. Rothman KJ, Greenland S, Lash TL, VanderWeele TJ, Haneuse S. *Modern Epidemiology*. 4th ed. Philadelphia: Wolters Kluwer; 2021.
