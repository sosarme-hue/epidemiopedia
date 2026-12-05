---
title: Number needed to treat (NNT)
desc: How many people must be treated, vaccinated or screened to prevent one event. How the NNT is calculated from the absolute risk reduction, why it depends on baseline risk and time frame, the NNH for harms and the usual mistakes when reading a trial.
img: concep-numero-necesario-a-tratar
img_alt: Spilled bottle of pills
img_pie: The NNT turns the benefit of an intervention into people: how many must be treated for one to benefit.
health: si
grupo: Measuring association
rel: conceptos-y-metodos/riesgo-atribuible-y-fraccion-atribuible, conceptos-y-metodos/ensayos-clinicos-aleatorizados, conceptos-y-metodos/riesgo-relativo, calculadoras/calculadora-de-nnt, vacunas/eficacia-y-efectividad-vacunal, vigilancia-y-control/comunicacion-de-riesgos
---
**In brief**

- **What it measures:** How many people need to be treated (or vaccinated, or screened) for a given period to prevent **one** more adverse event than without the intervention.
- **How it is calculated:** NNT = 1 / absolute risk reduction (ARR), where ARR = risk in the control group − risk in the treated group. It is always rounded up.
- **How it is interpreted:** The lower, the more effective. An NNT of 40 over 5 years means that for every 40 people treated for 5 years, one avoids the event; the other 39 gain nothing for that outcome (either they would not have had it, or they have it anyway).
- **Common mistakes:** Giving it without a time frame or outcome, forgetting that it depends on baseline risk, ignoring the number needed to harm (NNH) and calculating it from non-significant differences without its confidence interval.

## What it is

The **number needed to treat** (NNT) was proposed by Andreas Laupacis, David Sackett and Robin Roberts in the *New England Journal of Medicine* in 1988. They wanted a way to express the result of a [randomised controlled trial](../ensayos-clinicos-aleatorizados/) that doctors and patients could understand and that, unlike the [relative risk](../riesgo-relativo/), reflected the **absolute benefit**.

It is the inverse of the risk difference, the same measure that in exposure studies is called [attributable risk](../riesgo-atribuible-y-fraccion-atribuible/). It fits one of the central ideas of this site: **a relative risk without the absolute risk tells you nothing**.

Variants you will see:

| Abbreviation | Name | Use |
|---|---|---|
| **NNT** or NNTB | Number needed to treat to benefit | Treatments and prevention |
| **NNH** or NNTH | Number needed to harm | Adverse effects (bleeding, reactions) |
| **NNV** | Number needed to vaccinate | Vaccines (see [vaccine efficacy and effectiveness](../../vacunas/eficacia-y-efectividad-vacunal/)) |
| **NNS** | Number needed to screen | Screening programmes |

## How it is calculated

- Control event rate: **CER = events in controls / total controls**
- Experimental event rate: **EER = events in treated / total treated**
- **Absolute risk reduction: ARR = CER − EER**
- **Relative risk reduction: RRR = (CER − EER) / CER = 1 − RR**
- **NNT = 1 / ARR** (with ARR as a proportion; if it is in %, NNT = 100 / ARR%)
- If the treatment increases a harm: **absolute risk increase (ARI) = EER − CER** and **NNH = 1 / ARI**
- If you only know the RR and the baseline risk: **NNT = 1 / [CER × (1 − RR)]**

The NNT is rounded **up** (12.3 → 13), so as not to overstate the benefit.

## Worked example, step by step

**Example (invented data).** A trial compares a preventive drug with placebo for 5 years in 4,000 people at high cardiovascular risk.

| Group | Myocardial infarctions | Total | 5-year risk |
|---|---|---|---|
| Placebo | 200 | 2,000 | 10.0% |
| Drug | 150 | 2,000 | 7.5% |

1. **RR** = 7.5 / 10 = **0.75**.
2. **RRR** = 1 − 0.75 = **25%** (the headline: "cuts heart attacks by 25%").
3. **ARR** = 10.0 − 7.5 = **2.5 percentage points** (0.025).
4. **NNT** = 1 / 0.025 = **40**. Forty people must be treated for 5 years to prevent one heart attack.
5. **Harms:** the drug causes a serious adverse effect in 0.5% versus 0.1% with placebo. ARI = 0.4% → **NNH** = 1 / 0.004 = **250**.

Reading: for every 250 people treated for 5 years, about 6 heart attacks are prevented (250 / 40) and one serious adverse effect occurs. You can reproduce this with the [NNT calculator](../../calculadoras/calculadora-de-nnt/).

### The same drug in low-risk people

**Example (invented data).** If the same drug (RRR 25%) is given to people with a 5-year baseline risk of 2%, the treated risk is 1.5%, the ARR is 0.5% and the **NNT rises to 200**. The NNH, which does not depend on cardiovascular risk, stays at 250: **now harms come close to benefits**. This is why guidelines for preventing [cardiovascular disease](../../enfermedades/enfermedad-cardiovascular/) recommend treating according to absolute risk rather than a single factor.

## How it is interpreted

| NNT (rough guide) | Usual reading | Nuances |
|---|---|---|
| 2-5 | Very large effect | Typical of treatments for infections or short-term symptom relief |
| 10-50 | Important effect | Common for treatments of established disease (secondary prevention) |
| 50-200 | Moderate effect | Usual in primary prevention; may be worthwhile if the event is serious and the treatment safe and cheap |
| Over 500 | Small effect per person | In vaccines and screening it may still be very valuable at population level |

There is no universal "good" NNT: it depends on the **severity of the outcome** (preventing a death is not preventing a headache), the **time frame**, the **harms** (NNH), the **cost** and the person's **preferences**. A high NNV is to be expected for vaccines against uncommon diseases, and yet at population level they prevent thousands of cases: this is [Rose's prevention paradox](../../prevencion-y-salud-publica/paradoja-de-la-prevencion-de-rose/).

**Important**

One NNT can only be compared with another if both refer to the **same outcome, the same time frame and populations with similar baseline risk**. "NNT = 40" without "to prevent one heart attack over 5 years in people with a 10% risk" means nothing.

## Confidence interval of the NNT

The NNT is an estimate with uncertainty. Its [confidence interval](../intervalos-de-confianza-y-valor-p/) is obtained by inverting the limits of the ARR interval (Altman, *BMJ*, 1998).

**Example (invented data).** ARR = 2.5% (95% CI 0.7% to 4.3%). NNT = 40 (95% CI: 1/0.043 = 23.3 → **24** to 1/0.007 = 142.9 → **143**).

If the ARR interval **crosses zero** (for example −0.5% to 5.5%), the NNT interval runs from an NNT for benefit of 19 to **infinity** and back from an NNH of 200: it is written "NNTB 19 to ∞ to NNTH 200". It means the data are compatible with benefit, with no effect and with harm.

## Common mistakes (including in the media)

1. **Giving only the relative reduction.** "Halves the risk" may mean going from 2 to 1 per 10,000 (NNT 10,000). Gigerenzer and colleagues (2007) showed that relative formats lead people, including professionals, to overestimate benefit. See [risk communication](../../vigilancia-y-control/comunicacion-de-riesgos/) and [what does it mean when a risk doubles?](../../preguntas-frecuentes/que-significa-que-un-riesgo-se-duplique/).
2. **Leaving out the time frame.** An NNT of 50 over 1 year is not the same as 50 over 10 years.
3. **Transferring a trial's NNT to another population** with a different baseline risk.
4. **Pooling NNTs in meta-analyses by adding events** from studies with different baseline risks; the correct approach is to pool the RR or ARR and then apply the baseline risk of the population of interest (see [systematic reviews and meta-analysis](../revisiones-sistematicas-y-metaanalisis/)).
5. **Ignoring harms** and [overdiagnosis](../sobrediagnostico/) in screening: the NNS of a screening programme should come with the number of false positives and overdiagnosed cases (see [breast cancer screening](../../prevencion-y-salud-publica/cribado-de-cancer-de-mama/)).
6. **Using it with time-to-event outcomes** without adjustment: with unequal follow-up it must be calculated from survival curves at a fixed time point (see [hazard ratio and survival analysis](../hazard-ratio-y-analisis-de-supervivencia/)).

## A historical example: ISIS-2

The **ISIS-2** trial (*Lancet*, 1988) randomised more than 17,000 people with suspected acute myocardial infarction. Five-week vascular mortality was **9.4% with aspirin versus 11.8% with placebo**. ARR = 2.4 points → **NNT ≈ 42**: treating 42 people having a heart attack with aspirin prevented one death in the first 5 weeks, with a cheap drug that is safe in the short term. It is a classic example of how a modest relative effect (around 20-25%) can have a large impact when baseline risk is high.

The **CONSORT 2025** statement for reporting trials recommends presenting both **absolute** and **relative** effects for binary outcomes, which makes it easy to calculate the NNT (see [CONSORT](../../guias-y-recursos/consort/)).

## Relationship with other measures

- NNT = 1 / ARR; NNH = 1 / ARI.
- ARR = CER × RRR: with the same RRR, the NNT is inversely proportional to baseline risk.
- It can also be estimated from an [odds ratio](../odds-ratio/) if the baseline risk of the control group is known.
- For vaccines: NNV = 1 / (risk in the unvaccinated × vaccine efficacy).

## Typical exam questions

**1. In a trial, mortality is 20% with placebo and 15% with treatment. What is the NNT?**
ARR = 5% → NNT = 1 / 0.05 = **20**.

**2. A drug reduces relative risk by 50%. What will its NNT be in a population with a baseline risk of 1%?**
ARR = 0.01 × 0.5 = 0.005 → NNT = **200**.

**3. What does an NNT interval of "NNTB 10 to ∞ to NNTH 50" mean?**
That the confidence interval of the risk difference includes zero: the result is inconclusive and compatible with benefit, with no effect and with harm.

## Sources

1. Laupacis A, Sackett DL, Roberts RS. An assessment of clinically useful measures of the consequences of treatment. *N Engl J Med*. 1988;318(26):1728-1733.
2. Cook RJ, Sackett DL. The number needed to treat: a clinically useful measure of treatment effect. *BMJ*. 1995;310(6977):452-454.
3. Altman DG. Confidence intervals for the number needed to treat. *BMJ*. 1998;317(7168):1309-1312.
4. ISIS-2 (Second International Study of Infarct Survival) Collaborative Group. Randomised trial of intravenous streptokinase, oral aspirin, both, or neither among 17,187 cases of suspected acute myocardial infarction: ISIS-2. *Lancet*. 1988;2(8607):349-360.
5. Gigerenzer G, Gaissmaier W, Kurz-Milcke E, Schwartz LM, Woloshin S. Helping doctors and patients make sense of health statistics. *Psychol Sci Public Interest*. 2007;8(2):53-96.
6. Hopewell S, Chan AW, Collins GS, et al. CONSORT 2025 statement: updated guideline for reporting randomised trials. *BMJ*. 2025;389:e081123.
7. Celentano DD, Szklo M, Farag YMK. *Gordis Epidemiology*. 7th ed. Philadelphia: Elsevier; 2024.
8. Hernán MA, Robins JM. *Causal Inference: What If*. Boca Raton: Chapman & Hall/CRC; 2025 (revised online version, 2024).
