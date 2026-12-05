---
title: 2×2 table calculator
desc: Enter the four numbers of a contingency table and get the relative risk, odds ratio, risk difference, NNT, attributable fraction and chi-squared, with their confidence intervals. Formulas, a worked example and when to use each measure.
img: calcul-calculadora-de-tabla-2-2
img_alt: Scientific calculator
img_pie: The 2×2 table cross-tabulates exposure against outcome and underpins almost every measure of association.
health: si
grupo: Tools
rel: conceptos-y-metodos/riesgo-relativo, conceptos-y-metodos/odds-ratio, conceptos-y-metodos/riesgo-atribuible-y-fraccion-atribuible, conceptos-y-metodos/intervalos-de-confianza-y-valor-p, calculadoras/calculadora-de-nnt, conceptos-y-metodos/estudios-de-cohortes
---
**In brief**

- **What it is for:** It calculates, in one go, the measures of association between an exposure (smoking, a vaccine, a food) and an outcome (falling ill, dying) from a four-cell table.
- **What you need:** The counts a, b, c and d: exposed people with and without the outcome, and unexposed people with and without the outcome.
- **How to read the result:** An RR or OR of 1 means no association; above 1, the exposure is associated with more risk; below 1, with less. Always look at the **confidence interval** and the **absolute risk**.
- **Watch out for:** In a case-control study only the odds ratio is valid; and an association does not prove causation.

## What it is for

The 2×2 table is the most widely used tool in epidemiology. It is used to analyse a [cohort study](../../conceptos-y-metodos/estudios-de-cohortes/), a [randomised trial](../../conceptos-y-metodos/ensayos-clinicos-aleatorizados/), a [case-control study](../../conceptos-y-metodos/estudios-de-casos-y-controles/) or the questionnaire from a food-borne outbreak at a wedding (the attack-rate table of an [outbreak investigation](../../vigilancia-y-control/investigacion-de-un-brote-paso-a-paso/)).

## How the table is laid out

| | Outcome | No outcome | Total |
|---|---|---|---|
| **Exposed** | a | b | a + b |
| **Unexposed** | c | d | c + d |
| **Total** | a + c | b + d | N |

Convention: **exposure in rows, outcome in columns**, with the exposed on top. If you swap the rows or the columns, the RR and the OR are inverted (you get 1/RR and 1/OR).

## Formulas

| Measure | Formula | Valid in |
|---|---|---|
| Risk in the exposed (Re) | a / (a + b) | Cohorts, trials, outbreaks |
| Risk in the unexposed (Ru) | c / (c + d) | Cohorts, trials, outbreaks |
| [Relative risk](../../conceptos-y-metodos/riesgo-relativo/) (RR) | Re / Ru | Cohorts, trials |
| Risk difference (RD) | Re − Ru | Cohorts, trials |
| [NNT or NNH](../calculadora-de-nnt/) | 1 / \|RD\| | Cohorts, trials |
| [Odds ratio](../../conceptos-y-metodos/odds-ratio/) (OR) | (a × d) / (b × c) | All designs, including case-control |
| [Attributable fraction](../../conceptos-y-metodos/riesgo-atribuible-y-fraccion-atribuible/) in the exposed | (RR − 1) / RR | If the association is causal |
| Chi-squared | N × (ad − bc)² / [(a+b)(c+d)(a+c)(b+d)] | Test of independence |

The 95% confidence intervals are calculated on the log scale:

- Standard error of ln(RR) = square root of [1/a − 1/(a+b) + 1/c − 1/(c+d)]
- Standard error of ln(OR) = square root of (1/a + 1/b + 1/c + 1/d)
- 95% CI = exp[ln(measure) ± 1.96 × standard error]

If a cell is 0, many calculators add 0.5 to every cell (Haldane correction); this should be reported.

## What you need

Just four **counts of people** (not percentages or rates). If follow-up differed between people and you have person-years, the right tool is an [incidence](../../conceptos-y-metodos/incidencia-y-prevalencia/) rate ratio, not this table.

## Worked example

**Example (invented data).** A cohort of 2,000 workers: 1,000 exposed to a solvent and 1,000 unexposed. Over five years, 30 exposed and 10 unexposed workers develop liver disease.

| | Ill | Not ill | Total |
|---|---|---|---|
| Exposed | 30 | 970 | 1,000 |
| Unexposed | 10 | 990 | 1,000 |

1. Re = 30 / 1,000 = 0.030 (3%). Ru = 10 / 1,000 = 0.010 (1%).
2. **RR = 0.030 / 0.010 = 3.0.** Standard error of ln(RR) = square root of (1/30 − 1/1,000 + 1/10 − 1/1,000) = 0.362. 95% CI: exp(1.099 ± 0.710) = **1.47 to 6.10**.
3. **RD = 0.030 − 0.010 = 0.020** (2 percentage points over five years). **NNH = 1 / 0.020 = 50**: for every 50 workers exposed for five years, one extra case occurs.
4. **OR = (30 × 990) / (970 × 10) = 3.06** (95% CI 1.49 to 6.30). It is close to the RR because the disease is uncommon.
5. Attributable fraction in the exposed = (3 − 1) / 3 = **67%**: if the relationship is causal, two in every three cases among the exposed are due to the solvent.
6. Chi-squared = 10.2 (1 degree of freedom), p ≈ 0.001.

## How to read the result

| Result | Reading |
|---|---|
| RR or OR = 1 | No association |
| RR or OR > 1 | The exposure is associated with more of the outcome (risk factor) |
| RR or OR < 1 | It is associated with less of the outcome (protective factor) |
| [95% CI](../../conceptos-y-metodos/intervalos-de-confianza-y-valor-p/) including 1 | The data are compatible with no effect |
| Wide 95% CI | Much imprecision: few events |

**Important.** An RR of 3 with a baseline risk of 0.01% means 2 extra cases per 10,000 people; with a baseline risk of 10%, it means 2,000. That is why this site keeps repeating it: **a relative risk without the absolute risk tells you nothing**. Always report both, as the CONSORT 2025 guideline requires for trials.

## Limitations

- **Design:** in a case-control study the investigator decides how many cases and controls are enrolled, so the row "risks" do not exist and only the OR is valid.
- **OR versus RR:** when the outcome is common (over 10%), the OR exaggerates the RR and the two must not be confused.
- **Confounding:** the crude table does not adjust for age, sex or other factors; a third variable can create or erase the association (see [confounding and effect modification](../../conceptos-y-metodos/confusion-y-modificacion-del-efecto/)). Adjustment: Mantel-Haenszel or regression.
- **Bias:** no formula corrects selection or information bias ([bias in epidemiology](../../conceptos-y-metodos/sesgos-en-epidemiologia/)).
- **Causation:** a CI that excludes 1 does not prove that the exposure causes the outcome: [correlation is not causation](../../conceptos-y-metodos/correlacion-no-es-causalidad/), and the [Bradford Hill criteria](../../conceptos-y-metodos/causalidad-y-criterios-de-bradford-hill/) help to judge it.
- **Small samples:** when expected cell counts are below 5, use Fisher's exact test instead of chi-squared.

## Sources

1. Celentano DD, Szklo M, Farag YMK. *Gordis Epidemiology*. 7th ed. Philadelphia: Elsevier; 2024.
2. Hopewell S, Chan AW, Collins GS, et al. CONSORT 2025 statement: updated guideline for reporting randomised trials. *BMJ*. 2025;389:e081123.
3. Hernán MA, Robins JM. *Causal Inference: What If*. Boca Raton: Chapman & Hall/CRC; 2020 (online revision 2024).
4. Rothman KJ, Greenland S, Lash TL, VanderWeele TJ, Haneuse S. *Modern Epidemiology*. 4th ed. Philadelphia: Wolters Kluwer; 2021.
5. Centers for Disease Control and Prevention. *Principles of Epidemiology in Public Health Practice*. 3rd ed. Atlanta: CDC; 2012. Lesson 3: measures of risk.
