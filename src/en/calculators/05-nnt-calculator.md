---
title: NNT calculator
desc: Calculate the number needed to treat (NNT) and the number needed to harm (NNH) from the risks in two groups, with the absolute and relative risk reduction and its confidence interval. Formulas, a worked example and pitfalls.
img: calcul-calculadora-de-nnt
img_alt: Placebo and drug pills on a plate
img_pie: The NNT translates the effect of a treatment or vaccine into real people.
health: si
grupo: Tools
rel: conceptos-y-metodos/numero-necesario-a-tratar, conceptos-y-metodos/riesgo-relativo, conceptos-y-metodos/ensayos-clinicos-aleatorizados, calculadoras/calculadora-de-tabla-2-2, preguntas-frecuentes/que-significa-que-un-riesgo-se-duplique
---
**In brief**

- **What it is for:** It turns the result of a trial or a preventive programme into an intuitive figure: how many people must be treated, vaccinated or screened over a period to prevent **one** event.
- **What you need:** The risk of the outcome in the control group and in the treated group (or the counts in each group) and the length of follow-up.
- **How to read the result:** The lower the NNT, the greater the absolute benefit. It always comes with a **time period**, a **population** and an **outcome**.
- **Watch out for:** Comparing NNTs from studies with different baseline risks or follow-up; and forgetting the NNH for adverse effects.

## What it is for

Saying that a drug "cuts the risk by 25%" sounds just as good in a high-risk person as in a very low-risk one. The [number needed to treat](../../conceptos-y-metodos/numero-necesario-a-tratar/) forces us to look at the **absolute benefit**, which is what really changes people's lives. It applies directly one of this site's core ideas: **a relative risk without the absolute risk tells you nothing**. It works for treatments, for vaccines (number needed to vaccinate) and for screening (number needed to screen).

## Formulas

| Measure | Formula |
|---|---|
| Control group risk (CR) | control events / control total |
| Treated group risk (TR) | treated events / treated total |
| Absolute risk reduction (ARR) | CR − TR |
| [Relative risk](../../conceptos-y-metodos/riesgo-relativo/) (RR) | TR / CR |
| Relative risk reduction (RRR) | (CR − TR) / CR = 1 − RR |
| **NNT** | 1 / ARR (rounded up) |
| Absolute risk increase of an adverse effect (ARI) | TR adverse − CR adverse |
| **NNH** (number needed to harm) | 1 / ARI |
| NNT from the RR and baseline risk | 1 / [CR × (1 − RR)] |

95% CI of the ARR = ARR ± 1.96 × square root of [CR(1 − CR)/nC + TR(1 − TR)/nT]. The CI of the NNT is obtained by inverting both limits of the ARR (Altman's method).

## What you need

- The **number of events and participants** in each group, or their risks directly.
- The **follow-up time** over which they were measured (an NNT at 1 year is not the same as one at 5 years).
- If you want to apply a trial to your own population, that population's **baseline risk**: the RR tends to be fairly stable, but the NNT changes with baseline risk.

## Worked example

**Example (invented data).** A trial randomises 4,000 people: 2,000 receive a preventive drug and 2,000 placebo for 5 years. A stroke occurs in 200 people in the placebo group (10%) and 150 in the treated group (7.5%).

1. CR = 200 / 2,000 = 0.100. TR = 150 / 2,000 = 0.075.
2. RR = 0.075 / 0.100 = 0.75 → **RRR = 25%**.
3. **ARR = 0.100 − 0.075 = 0.025** (2.5 percentage points).
4. **NNT = 1 / 0.025 = 40**: 40 people must be treated for 5 years to prevent one stroke.
5. Standard error of the ARR = square root of (0.1 × 0.9 / 2,000 + 0.075 × 0.925 / 2,000) = 0.0089. 95% CI of the ARR: 0.025 ± 0.0175 = 0.0075 to 0.0425. **95% CI of the NNT: 24 to 134.**
6. The drug causes gastrointestinal haemorrhage in 3% of those treated versus 1% on placebo: ARI = 0.02 → **NNH = 50**.

For every 50 people treated for 5 years, about 1.25 strokes are prevented and 1 haemorrhage is caused: the decision depends on how serious each outcome is and on each person's preferences.

**The same drug in another population (example).** If the 5-year baseline risk is 1% and the RR is still 0.75: ARR = 0.01 × 0.25 = 0.0025 → **NNT = 400**. With the same NNH of 50, in that population harm outweighs benefit.

## How to read the result

| NNT | Rough reading |
|---|---|
| 1 | Everyone treated benefits (almost never happens) |
| 2-10 | Large absolute benefit (e.g. treatments for acute infections) |
| 10-100 | Typical of secondary prevention |
| Hundreds or thousands | Typical of primary prevention and vaccines against uncommon diseases |

A high NNT does not mean an intervention is useless: in population prevention, a small individual benefit applied to millions of people prevents many cases. This is [Rose's prevention paradox](../../prevencion-y-salud-publica/paradoja-de-la-prevencion-de-rose/).

**Important.** If the CI of the ARR includes 0, the CI of the NNT runs from an NNT for benefit to an NNH by way of infinity; many papers hide this by reporting only the point estimate. And the NNT from a short trial cannot simply be extrapolated to another time frame.

## Limitations

- It depends on the **baseline risk**, the **time** and the **outcome**: it is not a fixed property of the drug.
- It should come from a [randomised trial](../../conceptos-y-metodos/ensayos-clinicos-aleatorizados/) or a good-quality [meta-analysis](../../conceptos-y-metodos/revisiones-sistematicas-y-metaanalisis/); with observational data, [confounding](../../conceptos-y-metodos/confusion-y-modificacion-del-efecto/) can invent a benefit.
- Pooling NNTs from several studies directly is wrong; risk differences or RRs are pooled and the NNT is then calculated.
- Survival data with variable follow-up need specific methods ([hazard ratio](../../conceptos-y-metodos/hazard-ratio-y-analisis-de-supervivencia/)).

If you have the four counts, the [2×2 table calculator](../calculadora-de-tabla-2-2/) gives the RR, OR and NNT together. How to translate the relative risks seen in the press is explained in [what does it mean when a risk doubles?](../../preguntas-frecuentes/que-significa-que-un-riesgo-se-duplique/), and vaccine efficacy in [vaccine efficacy and effectiveness](../../vacunas/eficacia-y-efectividad-vacunal/).

## Sources

1. Laupacis A, Sackett DL, Roberts RS. An assessment of clinically useful measures of the consequences of treatment. *N Engl J Med*. 1988;318(26):1728-1733.
2. Cook RJ, Sackett DL. The number needed to treat: a clinically useful measure of treatment effect. *BMJ*. 1995;310(6977):452-454.
3. Altman DG. Confidence intervals for the number needed to treat. *BMJ*. 1998;317(7168):1309-1312.
4. Higgins JPT, Thomas J, Chandler J, et al. (eds.). *Cochrane Handbook for Systematic Reviews of Interventions*. Version 6.5. Cochrane; 2024. Chapter 15.
5. Hopewell S, Chan AW, Collins GS, et al. CONSORT 2025 statement: updated guideline for reporting randomised trials. *BMJ*. 2025;389:e081123.
6. Celentano DD, Szklo M, Farag YMK. *Gordis Epidemiology*. 7th ed. Philadelphia: Elsevier; 2024.
