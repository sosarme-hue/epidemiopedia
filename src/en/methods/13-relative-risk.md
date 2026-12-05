---
title: Relative risk
desc: How many times more (or less) common a disease is among exposed people than among unexposed people. Formula with the 2×2 table, a worked example with its confidence interval, how to interpret it and why a relative risk without the absolute risk tells you nothing.
img: concep-riesgo-relativo
img_alt: Chart of smoking and lung cancer mortality in the United States
img_pie: Relative risk compares the incidence of disease in two groups.
health: si
grupo: Measuring association
rel: conceptos-y-metodos/odds-ratio, conceptos-y-metodos/riesgo-atribuible-y-fraccion-atribuible, conceptos-y-metodos/numero-necesario-a-tratar, conceptos-y-metodos/estudios-de-cohortes, calculadoras/calculadora-de-tabla-2-2, enfermedades/tabaquismo
---
**In brief**

- **What it measures:** The strength of the association between an exposure (smoking, a vaccine, a drug) and an outcome: how many times higher (or lower) the risk of disease is among exposed people than among unexposed people.
- **How it is calculated:** RR = incidence in the exposed / incidence in the unexposed = [a/(a+b)] / [c/(c+d)], from a 2×2 table of a cohort study or a clinical trial.
- **How to interpret it:** RR = 1, no association; RR > 1, the exposure is associated with higher risk; RR < 1, with lower risk (protective effect). Always with its confidence interval.
- **Common mistakes:** Giving it without the absolute risk, saying "300% higher" when the RR is 3 (it is 200% higher), calculating it in a case-control study, or taking it as proof of causation.

## What relative risk is

**Relative risk (RR)**, also called the **risk ratio**, is the ratio between the **cumulative incidence** (the risk) of an outcome in the exposed group and in the unexposed group over the same follow-up period. It answers the question: **how many times more likely is disease if one is exposed?**

It is the natural measure of association in [cohort studies](../estudios-de-cohortes/) and [randomised controlled trials](../ensayos-clinicos-aleatorizados/), which start with healthy people, know who is exposed and count new cases (the [incidence](../incidencia-y-prevalencia/)). When two incidence **rates** (cases per person-time) are divided, it is strictly called a **rate ratio**; in practice both are often called relative risk.

## How it is calculated

### The 2×2 table

| | Ill | Healthy | Total |
|---|---|---|---|
| **Exposed** | a | b | a + b |
| **Unexposed** | c | d | c + d |

- Risk in the exposed (Ie) = a / (a + b)
- Risk in the unexposed (Io) = c / (c + d)
- **RR = Ie / Io = [a/(a+b)] / [c/(c+d)]**
- **Risk difference (attributable risk)** = Ie − Io
- **Number needed to harm (or treat)** = 1 / |Ie − Io|

### Worked example (invented)

A cohort follows **1,000 workers exposed** to a solvent and **2,000 unexposed** workers for 10 years. The disease develops in 30 exposed and 20 unexposed workers.

| | Ill | Healthy | Total |
|---|---|---|---|
| **Exposed** | 30 | 970 | 1,000 |
| **Unexposed** | 20 | 1,980 | 2,000 |

1. **Risk in the exposed** = 30 / 1,000 = 0.03 (**3%**).
2. **Risk in the unexposed** = 20 / 2,000 = 0.01 (**1%**).
3. **RR** = 0.03 / 0.01 = **3**. Exposed workers have **three times the risk**.
4. **Risk difference** = 0.03 − 0.01 = 0.02: **20 extra cases per 1,000 exposed** over 10 years (see [attributable risk](../riesgo-atribuible-y-fraccion-atribuible/)).
5. **Number needed to harm** = 1 / 0.02 = **50**: for every 50 people exposed for 10 years, one additional case appears.

### 95% confidence interval

It is calculated on the logarithmic scale:

- SE[ln(RR)] = square root of [1/a − 1/(a+b) + 1/c − 1/(c+d)]
- 95% CI = exp[ln(RR) ± 1.96 × SE]

With the example data: 1/30 − 1/1,000 + 1/20 − 1/2,000 = 0.0333 − 0.0010 + 0.0500 − 0.0005 = 0.0818. The square root is 0.286 and 1.96 × 0.286 = 0.561. Since ln(3) = 1.099, the interval runs from exp(0.538) = **1.71** to exp(1.659) = **5.26**.

**RR = 3 (95% CI 1.71-5.26)**. As the interval does not include 1, the association is statistically significant at the 5% level. More in [confidence intervals and p-values](../intervalos-de-confianza-y-valor-p/); you can do these calculations with the [2×2 table calculator](../../calculadoras/calculadora-de-tabla-2-2/).

## How to interpret it

| RR value | Interpretation | How to read it |
|---|---|---|
| RR = 1 | No association | The risk is the same in both groups |
| RR > 1 | Positive association (risk factor) | RR = 1.5: 50% higher risk |
| RR = 2 | The risk doubles | 100% higher risk |
| RR < 1 | Negative association (protective factor) | RR = 0.7: 30% lower risk |
| 95% CI includes 1 | Compatible with no effect | Chance cannot be ruled out |

When the RR is below 1, **1 − RR** is the **relative risk reduction**. For vaccines, the same formula gives [vaccine efficacy](../../vacunas/eficacia-y-efectividad-vacunal/): if the risk is 0.1% in vaccinated people and 1% in unvaccinated people, RR = 0.1 and efficacy is 1 − 0.1 = **90%**.

### Relative risk and absolute risk

**Important**: a relative risk on its own does not tell you how much the real probability of disease changes. An RR of 2 may mean going from 1 to 2 cases per million (irrelevant for an individual) or from 10% to 20% (huge). Decisions also need the **absolute risk** and the risk difference, or the [number needed to treat](../numero-necesario-a-tratar/).

## Real examples

### Tobacco and lung cancer

The British Doctors Study, begun in 1951 by [Richard Doll and Austin Bradford Hill](../../personajes/richard-doll-y-austin-bradford-hill/), followed some 34,000 male doctors for 50 years. It showed that lung cancer mortality rose with the number of cigarettes smoked and was many times higher in smokers than in non-smokers, and that habitual smokers died on average about **10 years earlier** (Doll et al., *BMJ*, 2004). Such a high RR, with a dose-response gradient, is one of the arguments of the [Bradford Hill criteria](../causalidad-y-criterios-de-bradford-hill/) for inferring causation. See also [smoking](../../enfermedades/tabaquismo/) and cancer.

### Hormone therapy and breast cancer: relative risk in the press

In 2002, the Women's Health Initiative trial reported that oestrogen plus progestogen therapy increased the risk of invasive breast cancer by **26%** (hazard ratio 1.26, a measure closely related to the RR). In absolute terms, there were **38 versus 30 cases per 10,000 women per year**: 8 extra cases for every 10,000 women treated for a year. Both figures are true, but headlines with "26%" and headlines with "8 in 10,000" give very different impressions. That is why [risk communication](../../vigilancia-y-control/comunicacion-de-riesgos/) recommends always giving both.

### Processed meat

In 2015, the International Agency for Research on Cancer (IARC) estimated that each 50 g of processed meat a day increases the risk of colorectal cancer by **18%** (RR 1.18). Illustrative calculation: if the baseline lifetime risk were 5%, it would rise to just under 6% (5 × 1.18 = 5.9%). The relative message is correct, but the absolute one is what allows an individual decision to be weighed up.

## Common interpretation mistakes

1. **Giving the RR without the baseline risk.** This is the most common error in press releases and advertising. Always ask: "50% more than what?". See [what does it mean when a risk doubles?](../../preguntas-frecuentes/que-significa-que-un-riesgo-se-duplique/).
2. **Confusing the RR with the percentage increase.** RR = 3 means a **200% increase** in risk (three times the risk), not 300%.
3. **Calculating it in a case-control study.** In that design the researcher decides how many cases and controls to include, so incidence cannot be calculated: the correct measure is the [odds ratio](../odds-ratio/), which approximates the RR only when the disease is rare.
4. **Taking it as proof of causation.** A strong association may be due to [confounding](../confusion-y-modificacion-del-efecto/) or [bias](../sesgos-en-epidemiologia/). [Correlation is not causation](../correlacion-no-es-causalidad/).
5. **Confusing it with the hazard ratio.** The [hazard ratio](../hazard-ratio-y-analisis-de-supervivencia/) compares the instantaneous speed at which events occur; it resembles the RR when the outcome is rare, but it is not the same thing.
6. **Comparing RRs from studies with different follow-up.** A 1-year risk and a 10-year risk are not comparable.

## Typical exam questions

**1. In a trial, mortality is 4% with placebo and 3% with the drug. Calculate the RR, the relative risk reduction, the absolute risk reduction and the NNT.**
RR = 3/4 = **0.75**; relative reduction = 1 − 0.75 = **25%**; absolute reduction = 4% − 3% = **1 percentage point**; NNT = 1 / 0.01 = **100**.

**2. Why can't a relative risk be calculated in a case-control study?**
Because the numbers of cases and controls are set by the researcher and do not reflect incidence in the population; the odds ratio is calculated instead.

**3. A cohort study gives RR = 1.4 (95% CI 0.9-2.2). What do you conclude?**
That the result is compatible both with increased risk and with no effect (the interval includes 1); it is not statistically significant and more data are needed.

## Sources

1. Celentano DD, Szklo M, Farag Y. *Gordis Epidemiology*. 7th ed. Philadelphia: Elsevier; 2024.
2. Hernán MA, Robins JM. *Causal Inference: What If*. Boca Raton: Chapman & Hall/CRC; 2020 (with revised online versions).
3. Hopewell S, Chan AW, Collins GS, et al. CONSORT 2025 statement: updated guideline for reporting randomised trials. *BMJ*. 2025;389:e081123.
4. Rothman KJ, Greenland S, Lash TL, et al. *Modern Epidemiology*. 4th ed. Philadelphia: Wolters Kluwer; 2021.
5. Doll R, Peto R, Boreham J, Sutherland I. Mortality in relation to smoking: 50 years' observations on male British doctors. *BMJ*. 2004;328:1519.
6. Writing Group for the Women's Health Initiative Investigators. Risks and benefits of estrogen plus progestin in healthy postmenopausal women. *JAMA*. 2002;288:321-333.
7. Bouvard V, Loomis D, Guyton KZ, et al. Carcinogenicity of consumption of red and processed meat. *Lancet Oncol*. 2015;16:1599-1600.
8. Centers for Disease Control and Prevention. *Principles of Epidemiology in Public Health Practice*. 3rd ed. Atlanta: CDC; 2012. Lesson 3: measures of risk.

*Sources reviewed and updated in December 2026.*
