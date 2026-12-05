---
title: Systematic reviews and meta-analyses
desc: A systematic review gathers all the studies on a question using an explicit, reproducible method; a meta-analysis combines their results into a single estimate. How they are done, how to read a forest plot, what heterogeneity is and when to be wary.
img: concep-revisiones-sistematicas-y-m
img_alt: Forest plot from a meta-analysis
img_pie: A forest plot summarises the results of each study and their combination in one figure.
health: si
grupo: Study designs
rel: conceptos-y-metodos/ensayos-clinicos-aleatorizados, conceptos-y-metodos/piramide-de-la-evidencia-y-grade, conceptos-y-metodos/sesgos-en-epidemiologia, guias-y-recursos/prisma, preguntas-frecuentes/por-que-un-estudio-dice-una-cosa-y-otro-la-contraria
---
**In brief**

- **What it measures:** What **the body of evidence as a whole** says about a specific question (for example, whether a vaccine prevents hospital admissions), rather than what a single study says.
- **How it is calculated:** The systematic review searches for, selects and appraises all studies following a prior protocol; the meta-analysis combines them as a **weighted average** (more weight for more precise studies) and measures **heterogeneity** (I²).
- **How it is interpreted:** With the **forest plot**: each study is a square with its interval; the final diamond is the pooled effect. Its reliability depends on the quality of the included studies and how consistent they are.
- **Common mistakes:** Believing a meta-analysis is always the best evidence ("garbage in, garbage out"), ignoring publication bias and pooling studies that are too different.

## What they are

A **systematic review** is a synthesis of evidence that answers a **well-defined question** (PICO format: population, intervention or exposure, comparator, outcome) using **explicit, pre-specified and reproducible methods** to search for, select, appraise and summarise all relevant studies. It differs from the classic **narrative review**, in which an expert chooses the articles they know and consider relevant, at the risk of their opinion driving the selection.

A **meta-analysis** is the **statistical** technique that combines the numerical results of several studies into an overall estimate. There can be systematic reviews without meta-analysis (when studies are too different to combine) and meta-analyses without a systematic review (for example, of a single laboratory's studies), though the latter are much less reliable.

Well-conducted systematic reviews of [randomised controlled trials](../ensayos-clinicos-aleatorizados/) sit at the top of the [evidence hierarchy](../piramide-de-la-evidencia-y-grade/) for questions about interventions. They are also carried out on observational studies ([cohort](../estudios-de-cohortes/) and [case-control](../estudios-de-casos-y-controles/) studies), diagnostic tests, prognosis and prevalence.

## Why they are needed

- **A single study can be wrong** through chance or bias; many small studies lack the power to detect a moderate effect. That is why [one study says one thing and another the opposite](../../preguntas-frecuentes/por-que-un-estudio-dice-una-cosa-y-otro-la-contraria/).
- **The literature is overwhelming**: nobody can read every trial on a subject.
- **A historical example**: a cumulative meta-analysis of streptokinase trials in myocardial infarction (Lau et al., *NEJM*, 1992) showed that its mortality benefit was clear by the early 1970s, many years before textbooks widely recommended it.
- The logo of **Cochrane**, founded in 1993, is a forest plot of trials of antenatal corticosteroids in preterm birth: a treatment that reduced newborn deaths and took years to become standard because nobody had brought the evidence together.

## How it is done, step by step

| Step | What is done | Tool or standard |
|---|---|---|
| 1. Question | Define PICO and inclusion criteria | — |
| 2. Protocol | Register methods before starting | PROSPERO, Cochrane protocols |
| 3. Search | Several databases (PubMed/MEDLINE, Embase, CENTRAL), trial registers, grey literature, no language restriction if possible | Reproducible strategy |
| 4. Selection | Two independent reviewers, by title and abstract, then full text | PRISMA flow diagram |
| 5. Extraction | Data from each study, in duplicate | Standardised forms |
| 6. Risk of bias | Appraise each study | RoB 2 (trials), ROBINS-I (non-randomised interventions), ROBINS-E (exposures) |
| 7. Synthesis | Meta-analysis if appropriate; otherwise structured narrative synthesis | Forest plot |
| 8. Certainty | Rate confidence in each result | [GRADE](../piramide-de-la-evidencia-y-grade/) |
| 9. Reporting | Complete, transparent report | [PRISMA 2020](../../guias-y-recursos/prisma/) (27 items) |

The reference manual is the *Cochrane Handbook for Systematic Reviews of Interventions*, whose current online version is 6.5 (2024). AMSTAR 2 is used to appraise the quality of a published review.

## How a meta-analysis is calculated

The basic method is the **inverse-variance weighted average**: each study carries more weight the more precise it is (more participants and more events). Ratios ([relative risk](../riesgo-relativo/), [odds ratio](../odds-ratio/), hazard ratio) are pooled on the **log** scale.

- Weight of each study: `w = 1 / SE²` (SE: standard error of the log RR)
- Pooled effect: `ln RRp = Σ(w × ln RR) / Σw`
- Pooled standard error: `SEp = 1 / √Σw`
- Heterogeneity: `Q = Σ w × (ln RR − ln RRp)²`, with k − 1 degrees of freedom
- `I² = (Q − df) / Q`, expressed as a percentage (0 if Q < df)

### Worked example (example, invented data)

Three trials evaluate a home-visit programme to reduce hospital readmissions.

| Study | RR | ln RR | SE | Weight w = 1/SE² | Weight (%) |
|---|---|---|---|---|---|
| A | 0.80 | −0.223 | 0.20 | 25.0 | 14.8% |
| B | 0.70 | −0.357 | 0.10 | 100.0 | 59.0% |
| C | 0.90 | −0.105 | 0.15 | 44.4 | 26.2% |
| **Total** | | | | **169.4** | 100% |

1. Σ(w × ln RR) = (25 × −0.223) + (100 × −0.357) + (44.4 × −0.105) = −5.58 − 35.67 − 4.68 = −45.93.
2. ln RRp = −45.93 / 169.4 = −0.271 → **RRp = e^−0.271 = 0.76**.
3. SEp = 1 / √169.4 = 0.077.
4. 95% CI: −0.271 ± 1.96 × 0.077 = −0.422 to −0.121 → **0.66 to 0.89**.
5. Q = 25 × (0.048)² + 100 × (−0.086)² + 44.4 × (0.166)² ≈ 0.06 + 0.73 + 1.22 = 2.01; with 2 degrees of freedom.
6. I² = (2.01 − 2) / 2.01 ≈ **0%**: no appreciable heterogeneity beyond chance.

Conclusion of the example: the programme is associated with a 24% reduction in readmissions (RR 0.76; 95% CI 0.66 to 0.89). Study B, the largest, contributes almost 60% of the weight. Turning this into a number of patients requires the baseline risk and the [number needed to treat](../numero-necesario-a-tratar/).

### Fixed and random effects

- **Fixed (common) effect**: assumes all studies estimate the same true effect and differences are due to chance alone.
- **Random effects** (for example DerSimonian-Laird or REML): assumes the true effect varies between studies (by population, dose, setting) and estimates its mean. It gives relatively more weight to small studies and a wider interval.

When heterogeneity is close to zero, both give almost identical results, as in the example.

## How it is interpreted

### The forest plot

Each row is a study: the **square** marks its estimate (its size, the weight) and the **horizontal line** its [confidence interval](../intervalos-de-confianza-y-valor-p/). The **vertical line** marks no effect (RR = 1). The final **diamond** is the pooled effect: its centre is the estimate and its width the interval. If the diamond does not touch the vertical line, the pooled result is statistically significant.

### Heterogeneity

| I² | Rough guide (Cochrane Handbook) |
|---|---|
| 0 to 40% | Might not be important |
| 30 to 60% | Moderate |
| 50 to 90% | Substantial |
| 75 to 100% | Considerable |

The bands overlap on purpose: I² is interpreted together with the number of studies and the direction of effects. When there is heterogeneity, the question is not "what is the average?" but "**why do they differ?**" (subgroup analysis or meta-regression; see [confounding and effect modification](../confusion-y-modificacion-del-efecto/)).

### Publication bias

Studies with favourable, significant results are published more often, sooner and in more widely read journals. The **funnel plot** shows each study by its effect and precision: without bias it forms a symmetrical funnel; if small studies with null results are missing, it becomes asymmetrical. Egger's test quantifies this, though with fewer than ten studies it has little power. Mandatory trial registration helps to find unpublished studies.

## Real examples

- **MMR and autism.** A meta-analysis of cohort and case-control studies including more than 1.2 million children (Taylor et al., *Vaccine*, 2014) found no association between vaccination and autism (see [MMR vaccine](../../vacunas/vacuna-triple-virica/) and [vaccine myths](../../vacunas/mitos-sobre-las-vacunas/)).
- **Rosiglitazone.** The meta-analysis by Nissen and Wolski (*NEJM*, 2007) suggested an increased risk of myocardial infarction with this diabetes drug (OR 1.43), triggering regulatory reviews in Europe and the United States and showing the value of pooling trials to detect adverse effects.
- **Vaccine efficacy.** WHO and national recommendations rely on systematic reviews of [vaccine efficacy and effectiveness](../../vacunas/eficacia-y-efectividad-vacunal/).

## Common mistakes

- **"Garbage in, garbage out"**: pooling biased studies gives a biased result, but with a narrow interval that looks precise.
- **Mixing apples and oranges**: pooling very different populations, interventions or outcomes.
- **Double counting** the same patients published in several papers.
- **Meta-analyses of observational studies treated as if they were trials**: confounding does not disappear by adding studies; it just becomes more precise.
- **Redundant reviews**: some topics have dozens of near-identical meta-analyses, often with conflicts of interest.

Modern variants: **network meta-analysis** (compares several treatments at once, even without head-to-head trials), **individual participant data meta-analysis**, **umbrella reviews** (reviews of reviews), **rapid reviews** and **living reviews**, which are updated continuously, as many were during COVID-19.

## Typical exam questions

**1. What does an I² of 85% indicate in a meta-analysis?** Considerable heterogeneity: most of the variability between studies is not explained by chance. Its causes must be explored and the pooled effect treated with caution.

**2. Which plot is used to explore publication bias?** The funnel plot; asymmetry suggests that small studies with negative results are missing.

**3. Which guideline covers the reporting of a systematic review?** PRISMA 2020, with 27 items and a flow diagram of study selection.

## Sources

1. Higgins JPT, Thomas J, Chandler J, et al., eds. [*Cochrane Handbook for Systematic Reviews of Interventions*, version 6.5](https://www.cochrane.org/authors/handbooks-and-manuals/handbook/current). Cochrane; 2024.
2. Page MJ, McKenzie JE, Bossuyt PM, et al. The PRISMA 2020 statement: an updated guideline for reporting systematic reviews. *BMJ*. 2021;372:n71.
3. Guyatt G, et al. Core GRADE 1: overview of the Core GRADE approach. *BMJ*. 2025. [doi:10.1136/bmj-2024-081903](https://doi.org/10.1136/bmj-2024-081903).
4. Celentano DD, Szklo M, Farag YMK. *Gordis Epidemiology*. 7th ed. Philadelphia: Elsevier; 2024.
5. Lau J, Antman EM, Jimenez-Silva J, et al. Cumulative meta-analysis of therapeutic trials for myocardial infarction. *N Engl J Med*. 1992;327(4):248-254.
6. Taylor LE, Swerdfeger AL, Eslick GD. Vaccines are not associated with autism: an evidence-based meta-analysis of case-control and cohort studies. *Vaccine*. 2014;32(29):3623-3629.
7. Nissen SE, Wolski K. Effect of rosiglitazone on the risk of myocardial infarction and death from cardiovascular causes. *N Engl J Med*. 2007;356(24):2457-2471.
8. Shea BJ, Reeves BC, Wells G, et al. AMSTAR 2: a critical appraisal tool for systematic reviews that include randomised or non-randomised studies of healthcare interventions, or both. *BMJ*. 2017;358:j4008.
