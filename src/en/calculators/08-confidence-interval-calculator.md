---
title: Confidence interval calculator
desc: Calculate the 95% confidence interval for a mean, a proportion, a risk ratio or an odds ratio. Formulae, step-by-step worked examples and how to interpret the result (and how not to).
img: calcul-calculadora-de-intervalos-d
img_alt: Normal distribution with the 68-95-99.7 rule
img_pie: A confidence interval shows how precise an estimate is, not just whether it is "significant".
health: si
grupo: Tools
rel: conceptos-y-metodos/intervalos-de-confianza-y-valor-p, calculadoras/calculadora-de-tabla-2-2, calculadoras/calculadora-de-tamano-muestral, conceptos-y-metodos/riesgo-relativo, conceptos-y-metodos/odds-ratio
---
**In brief**

- **What it is for:** To express the **precision** of an estimate (a prevalence, a mean, a risk ratio) as a range of values compatible with the data.
- **What data you need:** Depending on the case, the number of cases and the sample size; or the mean and standard deviation; or the four cells of a 2×2 table.
- **How to read the result:** A narrow interval means a precise estimate; a wide one, a lot of uncertainty. If the 95% CI of an RR or OR includes 1, the data are compatible with no association.
- **Watch out for:** The interval only reflects **random error**. It does not correct [bias](../../conceptos-y-metodos/sesgos-en-epidemiologia/) or [confounding](../../conceptos-y-metodos/confusion-y-modificacion-del-efecto/).

## What it is for

Any figure calculated in a sample (the 15% prevalence in a survey, the RR of 3 in a [cohort study](../../conceptos-y-metodos/estudios-de-cohortes/)) would have come out slightly differently in another sample. The **confidence interval (CI)** captures that variability. Reporting guidelines such as [STROBE](../../guias-y-recursos/strobe/) and [CONSORT](../../guias-y-recursos/consort/) ask authors always to give the estimate with its CI, not just a p-value. The theory is in [confidence intervals and p-values](../../conceptos-y-metodos/intervalos-de-confianza-y-valor-p/); here, the calculation.

## Formulae

For a 95% CI, z = 1.96 (for 90%, 1.645; for 99%, 2.576).

| What you estimate | Standard error (SE) | CI |
|---|---|---|
| Mean | SE = s / √n | mean ± t · SE (with large n, t ≈ 1.96) |
| Proportion (Wald) | SE = √[p(1 − p) / n] | p ± 1.96 · SE |
| Proportion (Wilson) | — | [p + z²/2n ± z · √(p(1 − p)/n + z²/4n²)] / (1 + z²/n) |
| Risk ratio | SE(ln RR) = √[1/a − 1/(a+b) + 1/c − 1/(c+d)] | exp(ln RR ± 1.96 · SE) |
| Odds ratio | SE(ln OR) = √(1/a + 1/b + 1/c + 1/d) | exp(ln OR ± 1.96 · SE) |

In the 2×2 table, a and b are exposed people with and without the outcome, and c and d unexposed people with and without it (as in the [2×2 table calculator](../calculadora-de-tabla-2-2/)). RR and OR are calculated on the **log scale** because their distribution is skewed; that is why their CI is not symmetrical around the estimate.

## What data you need

- **Mean:** mean, standard deviation (s) and sample size (n).
- **Proportion:** number of cases (x) and sample size (n).
- **RR or OR:** the four cells a, b, c and d.

## Worked examples

**Example 1: prevalence** (made-up data). In a survey, 30 of 200 people have undiagnosed hypertension.

1. p = 30/200 = 0.15.
2. SE = √(0.15 · 0.85 / 200) = √0.000638 = 0.0252.
3. 95% CI (Wald) = 0.15 ± 1.96 · 0.0252 = 0.15 ± 0.049 → **10.1% to 19.9%**.
4. With the Wilson method: **10.7% to 20.6%**.

**Example 2: small proportion.** 2 cases in 40 people (5%). Wald gives −1.8% to 11.8%: a **negative** lower limit, which is impossible. Wilson gives **1.4% to 16.5%**. This is why, with proportions near 0 or 1 or with small samples, the calculator uses Wilson or an exact method (Clopper-Pearson).

**Example 3: risk ratio** (made-up cohort). Of 100 exposed people, 30 fall ill (a = 30, b = 70); of 150 unexposed, 15 fall ill (c = 15, d = 135).

1. Risk in exposed = 30/100 = 0.30; in unexposed = 15/150 = 0.10. **RR = 3.0**.
2. ln RR = ln 3 = 1.099.
3. SE = √(1/30 − 1/100 + 1/15 − 1/150) = √0.0833 = 0.289.
4. ln RR ± 1.96 · 0.289 = 1.099 ± 0.566 → 0.533 to 1.665.
5. Exponentiating: **95% CI 1.70 to 5.28**. It excludes 1, although it is wide.

With the same data, the [odds ratio](../../conceptos-y-metodos/odds-ratio/) is (30 · 135)/(70 · 15) = 3.86, 95% CI 1.95 to 7.64: further from 1 than the RR because the outcome is not rare.

## How to read the result

| Result | Interpretation |
|---|---|
| Narrow CI | Precise estimate (large sample) |
| Wide CI | Imprecise estimate: more data are needed |
| CI of the RR or OR excludes 1 | Statistically significant association at the chosen level |
| CI of the RR or OR includes 1 | The data are compatible both with no effect and with effects of some size |
| CI of a difference includes 0 | The same for differences in means or risks |

Always look at **both ends**. An RR of 1.05 with a CI of 1.01 to 1.09 is "significant" but clinically small; an RR of 2.0 with a CI of 0.9 to 4.5 is not significant, but does not rule out an important effect. The [risk difference and NNT](../calculadora-de-nnt/) complete the picture on the absolute scale.

**Important**: a 95% CI does **not** mean there is a 95% probability that the true value lies within *this particular* interval. It means that, if the study were repeated many times, 95% of the intervals calculated this way would contain the true value. And overlapping intervals do not prove there is no difference between the groups.

## Limitations

- **Random error only**: a large, biased study gives a narrow interval around the wrong value. See [internal and external validity](../../conceptos-y-metodos/validez-interna-y-externa/).
- **Approximations**: normal-based formulae break down with small samples or cells containing zero; exact methods are then used, or 0.5 is added to each cell, with caution.
- **Sample size is decided beforehand**: if you want an interval of a given width, use the [sample size calculator](../calculadora-de-tamano-muestral/).

## Sources

1. Altman DG, Machin D, Bryant TN, Gardner MJ, eds. *Statistics with Confidence*. 2nd ed. BMJ Books; 2000.
2. Newcombe RG. Two-sided confidence intervals for the single proportion: comparison of seven methods. *Stat Med*. 1998;17(8):857-872.
3. Brown LD, Cai TT, DasGupta A. Interval estimation for a binomial proportion. *Stat Sci*. 2001;16(2):101-133.
4. Greenland S, Senn SJ, Rothman KJ, et al. Statistical tests, P values, confidence intervals, and power: a guide to misinterpretations. *Eur J Epidemiol*. 2016;31(4):337-350.
5. Celentano DD, Szklo M. *Gordis Epidemiology*. 7th ed. Elsevier; 2024.
6. Higgins JPT, Thomas J, Chandler J, et al., eds. [*Cochrane Handbook for Systematic Reviews of Interventions*, version 6.5](https://training.cochrane.org/handbook). Cochrane; 2024.
