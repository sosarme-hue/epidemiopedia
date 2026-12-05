---
title: Hazard ratio and survival analysis
desc: How "time-to-event" data are analysed: censoring, Kaplan-Meier curves, the log-rank test, the Cox model and the hazard ratio. A step-by-step worked example, how to read an HR, its pitfalls and why five-year survival misleads when screening is involved.
img: concep-hazard-ratio-y-analisis-de-
img_alt: Kaplan-Meier survival curves
img_pie: Kaplan-Meier curves show the proportion of people free of the event throughout follow-up.
health: si
grupo: Measuring association
rel: conceptos-y-metodos/riesgo-relativo, conceptos-y-metodos/estudios-de-cohortes, conceptos-y-metodos/ensayos-clinicos-aleatorizados, conceptos-y-metodos/sesgos-en-epidemiologia, guias-y-recursos/consort, enfermedades/cancer
---
**In brief**

- **What it measures:** Survival analysis studies **how long** it takes for an event (death, relapse, infection) to occur, making use of information from people who have not had it by the end of follow-up. The **hazard ratio (HR)** compares the instantaneous speed at which the event occurs in two groups.
- **How it is calculated:** The **Kaplan-Meier** curve multiplies, at each time an event occurs, the proportion of survivors among those still at risk. The HR is almost always estimated with the **Cox regression model**.
- **How to interpret it:** HR = 1, no difference; HR = 0.7, at any moment the event occurs 30% more slowly in the treated group; HR = 2, twice as fast. Always with its confidence interval and alongside the curves.
- **Common mistakes:** Reading the HR as a cumulative relative risk, forgetting that it assumes proportional hazards, ignoring informative censoring and comparing five-year survival between populations with and without screening.

## What survival analysis is for

In many studies it is not enough to know **whether** an event occurs: **when** matters. Two treatments may have the same ten-year mortality, but one may delay death by several years. Moreover, in [cohort studies](../estudios-de-cohortes/) and [clinical trials](../ensayos-clinicos-aleatorizados/), participants enter at different times, some drop out and others are still alive at the end of the study.

Participants of whom we only know that they **remained free of the event up to a certain time** are **censored**. They cannot be discarded (information would be lost and the result biased), nor counted as if they had survived for ever. Survival analysis solves the problem: each person contributes information while under observation. It descends directly from the demographic [life table](../esperanza-de-vida/) and from the concept of person-time that underlies [incidence](../incidencia-y-prevalencia/) rates.

**Important**: the methods assume that **censoring is non-informative**, that is, that those who leave the study have the same prognosis as those who stay. If patients drop out because they get worse, survival is overestimated.

## The Kaplan-Meier curve

Published by Edward Kaplan and Paul Meier in 1958, it estimates the probability of remaining event-free over time. At each time at which at least one event occurs:

- **S(t) = S(previous t) × (1 − d / n)**, where **d** is the number of events at that time and **n** the number of people still at risk just before.

Censored people do not count as events, but they leave the at-risk group from the time they are censored.

### Worked example (invented)

Ten patients followed up in months. Times: 2, 3+, 4, 5, 5, 7+, 8, 9+, 10, 12+ (the + sign indicates censoring: the patient was still alive when lost to follow-up or when the study ended).

| Month | At risk (n) | Events (d) | Calculation | S(t) |
|---|---|---|---|---|
| 2 | 10 | 1 | 1 × 9/10 | **0.900** |
| 3 | — | censored | 1 leaves the at-risk group | 0.900 |
| 4 | 8 | 1 | 0.900 × 7/8 | **0.788** |
| 5 | 7 | 2 | 0.788 × 5/7 | **0.563** |
| 7 | — | censored | 1 leaves | 0.563 |
| 8 | 4 | 1 | 0.563 × 3/4 | **0.422** |
| 9 | — | censored | 1 leaves | 0.422 |
| 10 | 2 | 1 | 0.422 × 1/2 | **0.211** |
| 12 | — | censored | 1 leaves | 0.211 |

Reading: the estimated probability of being alive at 6 months is 56%; the **median survival** (the first time the curve falls below 50%) is **8 months**. Had the censored patients been discarded, or counted as survivors, the result would have been different and biased.

Two curves are compared with the **log-rank test**, which contrasts the events observed and expected at each time if there were no differences between groups.

## The hazard and the hazard ratio

The **hazard** (instantaneous risk function) is the **speed** at which the event occurs at a given instant among those who have not yet had it: something like an [incidence rate](../incidencia-y-prevalencia/) over a very short interval. The **hazard ratio** is the ratio of the hazards of two groups:

- **HR = hazard in group A / hazard in group B**

In 1972, David Cox proposed the **proportional hazards model**, which estimates the HR while adjusting for other variables (age, sex, severity) without having to specify the shape of the baseline hazard. It is by far the most widely used model in clinical and epidemiological research.

### Worked example (invented)

In a trial, the hazard of death is constant: **0.02 per month** with the drug and **0.04 per month** with placebo.

1. **HR** = 0.02 / 0.04 = **0.5**: at any moment, treated patients die at half the speed.
2. With a constant hazard, median survival is ln(2) / hazard: with placebo, 0.693 / 0.04 = **17.3 months**; with the drug, 0.693 / 0.02 = **34.7 months**.
3. **Proportion dead at 12 months** = 1 − exp(−hazard × 12): with placebo, 1 − exp(−0.48) = **38%**; with the drug, 1 − exp(−0.24) = **21%**.
4. The 12-month **relative risk** is 21 / 38 = **0.56**, not 0.5: the HR and the cumulative RR are similar but not equal, and they diverge further the more common the event.

## How to interpret it

| HR value | Interpretation |
|---|---|
| HR = 1 | Same speed of events in both groups |
| HR < 1 | Events occur more slowly in the group of interest (e.g. HR 0.75: 25% lower hazard) |
| HR > 1 | Events occur faster (e.g. HR 1.26: 26% higher hazard) |
| 95% CI includes 1 | Compatible with no difference |

The HR of 1.26 for invasive breast cancer in the Women's Health Initiative trial (2002) was estimated with a Cox model; its absolute translation was 38 versus 30 cases per 10,000 women per year, the classic example of why relative measures must be accompanied by absolute ones (see [relative risk](../riesgo-relativo/)).

**Important**: an HR summarises the whole follow-up in a single number **only if hazards are proportional**, that is, if the ratio stays constant over time. If the curves cross (for example, surgery with high early mortality and later benefit), the average HR may represent nobody.

## Common mistakes and pitfalls

1. **Reading the HR as a cumulative relative risk.** An HR of 0.5 does not mean that "half as many" die by the end of the study; the cumulative percentage depends on the duration and on how common the event is.
2. **Saying the treatment "doubles survival".** Only with a constant hazard does the median double; in general this cannot be deduced.
3. **Not checking proportional hazards** (Schoenfeld residuals, log-log curves). If the assumption fails, it is better to show HRs by period or to use the **restricted mean survival time (RMST)**, the area under the curve up to a given time, which is expressed in months gained and is easier to explain.
4. **The HR has built-in selection bias.** Over time, the frailest people in the group with the worse prognosis die first and the survivors in both groups are no longer comparable; that is why Miguel Hernán warned of "the hazards of hazard ratios" and recommends presenting curves and absolute risks.
5. **Immortal time bias.** In observational studies, classifying as "treated" from baseline someone who started treatment months later credits that group with time during which, by definition, they could not die, and creates spurious benefits (see [bias in epidemiology](../sesgos-en-epidemiologia/)).
6. **Competing risks.** When studying cancer death in older people, death from other causes prevents the event from being observed; treating it as censoring overestimates the risk. There are specific methods (cumulative incidence, the Fine and Gray model).
7. **Five-year survival and screening.** [Screening](../criterios-de-un-buen-cribado/) brings diagnosis forward (**lead-time bias**) and detects slow-growing tumours or ones that would never cause symptoms ([overdiagnosis](../sobrediagnostico/)). Five-year survival rises even if nobody lives longer. To evaluate a screening programme, such as [breast cancer screening](../../prevencion-y-salud-publica/cribado-de-cancer-de-mama/), look at **mortality** from that cause in the population, not at survival among those diagnosed.

## Relationship with other measures

- [Cancer registries](../../vigilancia-y-control/registros-de-cancer-y-de-mortalidad/) publish the **net survival** for each tumour, which corrects for the expected mortality of the general population; it underpins international comparisons on [cancer](../../enfermedades/cancer/).
- From the curves, risk differences at a given time and the [number needed to treat](../numero-necesario-a-tratar/) over that period can be calculated.
- The [CONSORT](../../guias-y-recursos/consort/) guideline, updated in 2025, asks trials to report, for each outcome, the effect size with its precision and, for binary outcomes, both relative and absolute measures.
- HRs, like any observational association, may reflect [confounding](../confusion-y-modificacion-del-efecto/); the Cox model adjusts for measured variables, not for unknown ones.

## Typical exam questions

**1. What is a censored observation and why can it not be removed from the analysis?**
A person of whom we only know that they had not had the event by their last contact. Removing them wastes information and biases the estimate, because it mainly removes people with long event-free follow-up.

**2. A trial gives HR = 0.80 (95% CI 0.68-0.94) for mortality. How do you interpret it?**
At any point during follow-up, the hazard of death is 20% lower with treatment; the interval does not include 1, so the difference is statistically significant. Absolute risks are needed to judge its practical importance.

**3. After a screening programme is introduced, five-year survival for a cancer rises from 60% to 80%, but mortality from that cancer does not change. What has happened?**
Most likely lead-time bias and overdiagnosis: diagnosis is made earlier and indolent tumours are detected, without any deaths being prevented.

## Sources

1. Celentano DD, Szklo M, Farag Y. *Gordis Epidemiology*. 7th ed. Philadelphia: Elsevier; 2024.
2. Hopewell S, Chan AW, Collins GS, et al. CONSORT 2025 statement: updated guideline for reporting randomised trials. *BMJ*. 2025;389:e081123.
3. Kaplan EL, Meier P. Nonparametric estimation from incomplete observations. *J Am Stat Assoc*. 1958;53:457-481.
4. Cox DR. Regression models and life-tables. *J R Stat Soc Series B*. 1972;34:187-220.
5. Hernán MA. The hazards of hazard ratios. *Epidemiology*. 2010;21:13-15.
6. Royston P, Parmar MK. Restricted mean survival time: an alternative to the hazard ratio for the design and analysis of randomized trials with a time-to-event outcome. *BMC Med Res Methodol*. 2013;13:152.
7. Suissa S. Immortal time bias in pharmaco-epidemiology. *Am J Epidemiol*. 2008;167:492-499.
8. Fine JP, Gray RJ. A proportional hazards model for the subdistribution of a competing risk. *J Am Stat Assoc*. 1999;94:496-509.
9. Writing Group for the Women's Health Initiative Investigators. Risks and benefits of estrogen plus progestin in healthy postmenopausal women. *JAMA*. 2002;288:321-333.

*Sources reviewed and updated in December 2026.*
