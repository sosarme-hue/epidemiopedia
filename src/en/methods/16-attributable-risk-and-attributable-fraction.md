---
title: Attributable risk and attributable fraction
desc: How many cases are really due to an exposure, and how many would be avoided if it disappeared. Risk difference, attributable fraction in the exposed and in the population (Levin's formula), with worked examples and the most common misinterpretations.
img: concep-riesgo-atribuible-y-fraccio
img_alt: No smoking sign
img_pie: Attributable risk separates the cases caused by the exposure from those that would have occurred anyway.
health: si
grupo: Measuring association
rel: conceptos-y-metodos/riesgo-relativo, conceptos-y-metodos/numero-necesario-a-tratar, enfermedades/tabaquismo, guias-y-recursos/carga-mundial-de-enfermedad, prevencion-y-salud-publica/paradoja-de-la-prevencion-de-rose, calculadoras/calculadora-de-tabla-2-2
---
**In brief**

- **What it measures:** The excess disease due to an exposure (smoking, air pollution, high blood pressure), among the exposed and across the whole population. It answers the public health question "how many cases could we prevent?".
- **How it is calculated:** Attributable risk = incidence in the exposed − incidence in the unexposed. Attributable fraction in the exposed = (RR − 1) / RR. Population attributable fraction (Levin) = Pe(RR − 1) / [1 + Pe(RR − 1)].
- **How it is interpreted:** An attributable risk of 13 per 1,000 means 13 extra cases for every 1,000 exposed people. A population attributable fraction of 30% means that, if the exposure disappeared (and the relationship were causal), 30% of cases would be prevented.
- **Common mistakes:** Interpreting it without established causation, ignoring confounding, adding up the fractions of several factors and expecting 100%, and confusing "attributable" with "preventable in the short term".

## What attributable risk is

The [relative risk](../riesgo-relativo/) tells us **how many times** more often exposed people fall ill than unexposed people. It is the preferred measure for judging whether an association may be causal, but it does not tell us **how much disease** the exposure produces. That is the job of **impact measures**, which work with differences rather than ratios:

| Measure | Other names | Question it answers |
|---|---|---|
| **Attributable risk (AR)** | Risk difference, excess risk, attributable risk in the exposed | How many extra cases are there per 1,000 exposed people? |
| **Attributable fraction in the exposed (AFe)** | Attributable proportion, AR%, aetiological fraction | Of the cases among the exposed, what proportion is due to the exposure? |
| **Population attributable risk (PAR)** | Population risk difference | How many extra cases are there per 1,000 people in the general population? |
| **Population attributable fraction (PAF)** | Population attributable proportion | Of all cases in the population, what proportion is due to the exposure? |

They are the basic tool of health planning: the [Global Burden of Disease](../../guias-y-recursos/carga-mundial-de-enfermedad/) study uses them to share out deaths and [DALYs](../anos-de-vida-ajustados-por-discapacidad/) among risk factors. All of them are based on [incidence](../incidencia-y-prevalencia/), so they need data from a [cohort study](../estudios-de-cohortes/) or a trial, or a relative risk combined with the prevalence of exposure.

## The formulas

Using the classic 2×2 table (a, b: exposed ill and well; c, d: unexposed ill and well):

- Incidence in the exposed: **Ie = a / (a + b)**
- Incidence in the unexposed: **Io = c / (c + d)**
- Incidence in the whole population: **It = (a + c) / N**
- **AR = Ie − Io**
- **AFe = (Ie − Io) / Ie = (RR − 1) / RR**
- **PAR = It − Io = AR × Pe** (Pe: proportion of the population exposed)
- **PAF = (It − Io) / It**, equivalent to **Levin's formula (1953): PAF = Pe(RR − 1) / [1 + Pe(RR − 1)]**
- **Miettinen's formula (1974): PAF = pc × (RR − 1) / RR**, where pc is the proportion of **cases** who were exposed. It is preferred when there is [confounding](../confusion-y-modificacion-del-efecto/), because it accepts an adjusted RR; Levin's formula with an adjusted RR gives a biased result (Rockhill and colleagues, 1998).

When the exposure is protective (RR < 1), we speak of the **prevented fraction**: PF = 1 − RR among the exposed.

## Worked example, step by step

**Example (invented data).** A cohort follows 10,000 smokers and 10,000 non-smokers for 10 years. There are 140 lung cancers among smokers and 10 among non-smokers. In this population, 25% of adults smoke.

| | Lung cancer | No cancer | Total | 10-year incidence |
|---|---|---|---|---|
| Smokers | 140 | 9,860 | 10,000 | 1.4% (14 per 1,000) |
| Non-smokers | 10 | 9,990 | 10,000 | 0.1% (1 per 1,000) |

1. **Relative risk:** RR = 14 / 1 = **14**.
2. **Attributable risk:** AR = 14 − 1 = **13 cases per 1,000 smokers over 10 years**.
3. **Attributable fraction in the exposed:** AFe = (14 − 1) / 14 = **0.929 → 92.9%**. Of every 100 lung cancers in smokers, about 93 would not have happened without tobacco.
4. **Incidence in the general population** (25% smokers): It = 0.25 × 14 + 0.75 × 1 = 3.5 + 0.75 = **4.25 per 1,000**.
5. **Population attributable risk:** PAR = 4.25 − 1 = **3.25 per 1,000** (also 13 × 0.25).
6. **Population attributable fraction:** PAF = 3.25 / 4.25 = **76.5%**. With Levin: 0.25 × 13 / (1 + 0.25 × 13) = 3.25 / 4.25 = **76.5%**. They agree.

Conclusion of the example: if nobody smoked, and assuming the relationship is causal and unconfounded, three in four lung cancers in that population would be prevented. You can check the figures with the [2×2 table calculator](../../calculadoras/calculadora-de-tabla-2-2/).

## How it is interpreted

| Measure | Value | Correct reading |
|---|---|---|
| AR | 0 | The exposure adds no cases |
| AR | 13 per 1,000 over 10 years | 13 extra cases per 1,000 exposed people in that period |
| AFe | 93% | 93% of cases among the exposed are due to the exposure |
| PAF | 76% | 76% of cases in the population would be prevented by removing the exposure |
| PAF | 3% | A factor with little population weight, even if its RR is high (rare exposure) |

### A high relative risk is not the same as a large impact

**Example (invented data).** One exposure multiplies the risk of a rare disease by 5 (from 1 to 5 per 100,000 a year): AR = 4 per 100,000. Another only multiplies it by 1.5, but the disease is common (from 1,000 to 1,500 per 100,000): AR = 500 per 100,000. The second produces **125 times more cases**. This is what happens with tobacco: its RR for lung cancer is far higher than for coronary heart disease, but because cardiovascular disease is so common, tobacco causes a similar or larger number of cardiovascular deaths, as the British doctors cohort showed.

### The population fraction depends on how many people are exposed

With the same RR = 14, if 5% of the population smoked, the PAF would be 0.05 × 13 / (1 + 0.65) = **39%**; if 50% smoked, it would be **87%**. That is why [tobacco](../../enfermedades/tabaquismo/) control policies that lower prevalence directly lower the attributable fraction.

**Important**

The attributable fraction only makes sense if the relationship is **causal** (see the [Bradford Hill criteria](../causalidad-y-criterios-de-bradford-hill/)) and if the RR is free from bias and confounding. And "attributable" does not mean "preventable tomorrow": when an exposure accumulated over decades is removed, risk takes years to fall, and removing a factor may not be fully possible (there is no such thing as zero air pollution) or may shift the burden elsewhere.

## Common mistakes (including in the media)

1. **Adding attributable fractions and expecting 100%.** A disease has several causes acting together. If tobacco and asbestos interact, a single case of lung cancer is "due" to both and can be prevented by removing either. That is why the PAFs of different factors **can add up to more than 100%** (Rothman, Greenland and Lash). It is not a calculation error.
2. **Using Levin's formula with an adjusted RR.** When there is confounding, use Miettinen's formula with the proportion of exposed cases, or regression methods.
3. **Confusing AFe with PAF.** The fact that 93% of lung cancers in smokers are due to tobacco does not mean that 93% of all lung cancers are.
4. **Reading the AR without a time frame.** "13 per 1,000" without saying over how many years tells you nothing.
5. **Headlines such as "X causes 20% of..."** based on cross-sectional or ecological studies without established causation (see [correlation is not causation](../correlacion-no-es-causalidad/)).
6. **Applying it to an individual.** The AFe is a proportion of cases in a group; it does not tell you whether a particular person's cancer was caused by their exposure (although it is used, cautiously, in occupational disease compensation).

## Relationship with other measures

- The **[number needed to treat](../numero-necesario-a-tratar/)** is the inverse of the risk difference when the exposure is a treatment: NNT = 1 / AR. With AR = 13 per 1,000, the "number needed to be exposed to cause one case" would be 1,000 / 13 ≈ 77.
- The **[odds ratio](../odds-ratio/)** from a case-control study does not allow the AR to be calculated (there are no incidences), but it does allow the PAF to be estimated with Miettinen's formula if the disease is rare.
- **[Rose's prevention paradox](../../prevencion-y-salud-publica/paradoja-de-la-prevencion-de-rose/)** is explained by these measures: many people at moderate risk generate more cases than a few people at high risk, because their PAR is greater.

## Real examples

- **Global Burden of Disease.** The GBD 2021 risk factor analysis (*Lancet*, 2024) calculated attributable fractions for 88 risk factors in 204 countries. The leading factor in 2021 was particulate matter pollution, accounting for 8.0% of global DALYs, followed by high systolic blood pressure and smoking (see [air pollution](../../enfermedades/contaminacion-del-aire/) and [high blood pressure](../../enfermedades/hipertension-arterial/)).
- **Tobacco.** WHO estimates that tobacco causes more than 7 million deaths a year worldwide, around 1.6 million of them among non-smokers exposed to second-hand smoke. These are, in essence, attributable deaths calculated with attributable fractions.
- **The British doctors cohort.** Started in 1951 by [Richard Doll and Austin Bradford Hill](../../personajes/richard-doll-y-austin-bradford-hill/), it made it possible to calculate not just the RR of smoking for lung cancer but the absolute excess of deaths; its 50-year follow-up (Doll and colleagues, *BMJ*, 2004) showed that lifelong smokers died about 10 years earlier.
- **Cardiovascular disease.** Much of the burden of [cardiovascular disease](../../enfermedades/enfermedad-cardiovascular/) is attributed to a handful of modifiable factors (blood pressure, cholesterol, tobacco, glucose, obesity), which guides prevention strategies.

## Typical exam questions

**1. In a cohort, the incidence of myocardial infarction is 12 per 1,000 in people with hypertension and 4 per 1,000 in people without. What is the attributable fraction in the exposed?**
RR = 3; AFe = (3 − 1) / 3 = **66.7%**. Two in three infarctions among people with hypertension are due to hypertension (if the relationship is causal).

**2. A factor has RR = 2 and is present in 40% of the population. What is the population attributable fraction?**
Levin: 0.4 × 1 / (1 + 0.4) = 0.4 / 1.4 = **28.6%**.

**3. Why can the attributable fractions of several factors add up to more than 100%?**
Because the factors act jointly in the same case (multifactorial causation): each case can be prevented by removing any of its causes, so it is counted in the fraction of each one.

## Sources

1. Levin ML. The occurrence of lung cancer in man. *Acta Unio Int Contra Cancrum*. 1953;9(3):531-541.
2. Miettinen OS. Proportion of disease caused or prevented by a given exposure, trait or intervention. *Am J Epidemiol*. 1974;99(5):325-332.
3. Rockhill B, Newman B, Weinberg C. Use and misuse of population attributable fractions. *Am J Public Health*. 1998;88(1):15-19.
4. Doll R, Peto R, Boreham J, Sutherland I. Mortality in relation to smoking: 50 years' observations on male British doctors. *BMJ*. 2004;328(7455):1519.
5. GBD 2021 Risk Factors Collaborators. Global burden and strength of evidence for 88 risk factors in 204 countries and 811 subnational locations, 1990–2021: a systematic analysis for the Global Burden of Disease Study 2021. *Lancet*. 2024;403(10440):2162-2203.
6. World Health Organization. [Tobacco: fact sheet](https://www.who.int/news-room/fact-sheets/detail/tobacco) (accessed 2026).
7. Celentano DD, Szklo M, Farag YMK. *Gordis Epidemiology*. 7th ed. Philadelphia: Elsevier; 2024.
8. Rothman KJ, Greenland S, Lash TL, VanderWeele TJ, Haneuse S. *Modern Epidemiology*. 4th ed. Philadelphia: Wolters Kluwer; 2021.
9. Hernán MA, Robins JM. *Causal Inference: What If*. Boca Raton: Chapman & Hall/CRC; 2025 (revised online version, 2024).
