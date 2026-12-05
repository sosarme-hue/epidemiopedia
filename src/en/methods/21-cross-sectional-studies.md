---
title: Cross-sectional studies
desc: A cross-sectional study takes a "snapshot" of a population at one point in time, measuring exposure and disease together. It underpins health surveys and prevalence estimates, but cannot tell which came first. Formulas, a worked example and common pitfalls.
img: concep-estudios-transversales
img_alt: Mobile unit of the NHANES national health and nutrition survey
img_pie: A cross-sectional study observes every participant at the same moment, like a photograph.
health: si
grupo: Study designs
rel: conceptos-y-metodos/incidencia-y-prevalencia, conceptos-y-metodos/estudios-de-cohortes, conceptos-y-metodos/sesgos-en-epidemiologia, guias-y-recursos/strobe, prevencion-y-salud-publica/desigualdades-sociales-en-salud
---
**In brief**

- **What it measures:** The **prevalence** of a disease, risk factor or behaviour in a population at a given moment, and whether that prevalence differs between groups (exposed and unexposed, men and women, higher and lower income).
- **How it is calculated:** Prevalence = existing cases / population studied. To compare groups: the **prevalence ratio (PR)** or the **prevalence odds ratio (POR)**.
- **How it is interpreted:** It describes "how much there is and where". A cross-sectional association generates hypotheses but **does not show that the exposure came before the disease**.
- **Common mistakes:** Reading a cross-sectional association as a cause; forgetting survival bias (cases that recover or die quickly are missed); treating a POR as if it were a PR when the disease is common.

## What a cross-sectional study is

A **cross-sectional study** (also called a "prevalence study") is an **observational** design in which a sample of the population is selected and both the exposure (for example smoking, low income or living in a polluted neighbourhood) and the health outcome (for example having [high blood pressure](../../enfermedades/hipertension-arterial/) or depressive symptoms) are measured **at a single point or over a short period**. There is no follow-up: each person is observed once.

That is why it is compared to a **photograph**, as opposed to the "film" of a [cohort study](../estudios-de-cohortes/). The photo tells you **how many people have** the disease today, not **how many start to have it** over time. It measures [prevalence, not incidence](../incidencia-y-prevalencia/).

It has two main uses:

- **Descriptive**: estimating the frequency of diseases, risk factors, service use or vaccination coverage. This is the basis of health planning.
- **Analytical**: comparing prevalence between groups and looking for associations to be confirmed later with longitudinal designs.

## What it is used for in public health

Major health surveys are repeated cross-sectional studies. In Spain, the **Spanish Health Survey 2023 (ESdE 2023)**, run by the Ministry of Health and the National Statistics Institute (INE), interviewed **24,673 people** between August 2023 and August 2024 and was published in May 2025. According to that survey, 74% of the population rate their health as good or very good, self-reported high blood pressure affects 20.2% and self-reported [obesity](../../enfermedades/obesidad/) in adults 15.2% (16.0% in 2020). Other examples include the European Health Interview Survey (EHIS), the Health Survey for England (which adds measured height, weight and blood pressure), the US NHANES (with physical examination and laboratory tests) and the Demographic and Health Surveys (DHS) in low-income countries.

An example of a cross-sectional study with biological testing is the Spanish **ENE-COVID** study (Pollán et al., *Lancet*, 2020): with more than 60,000 participants in its first round, it estimated that by May 2020 only around **5%** of the Spanish population had antibodies to SARS-CoV-2, very far from herd immunity. It was key to understanding the [COVID-19 pandemic](../../brotes-y-pandemias/pandemia-de-covid-19/) in Spain. The UK's ONS COVID-19 Infection Survey applied the same logic with repeated swabbing of random household samples.

Cross-sectional studies repeated over time (survey series) show **trends** and allow monitoring of [social inequalities in health](../../prevencion-y-salud-publica/desigualdades-sociales-en-salud/): they do not follow the same people, but take successive snapshots of the population.

## How it is calculated

Data are arranged in a [2×2 table](../../calculadoras/calculadora-de-tabla-2-2/):

| | Disease yes | Disease no | Total |
|---|---|---|---|
| **Exposed** | a | b | a + b |
| **Unexposed** | c | d | c + d |

- Prevalence in the exposed: `P1 = a / (a + b)`
- Prevalence in the unexposed: `P0 = c / (c + d)`
- **Prevalence ratio**: `PR = P1 / P0`
- **Prevalence odds ratio**: `POR = (a × d) / (b × c)`
- **Prevalence difference**: `PD = P1 − P0`

The PR is the cross-sectional counterpart of the [relative risk](../riesgo-relativo/); the POR is calculated like the [odds ratio](../odds-ratio/) of a case-control study. When the disease is rare (below 10%) the two are similar; when it is common, **the POR exaggerates** the association.

### Worked example (example, invented data)

A survey of 2,000 adults in a town asks about shift work and measures blood pressure.

| | Hypertension yes | Hypertension no | Total |
|---|---|---|---|
| **Shift work** | 150 | 350 | 500 |
| **Day work** | 300 | 1,200 | 1,500 |

1. Overall prevalence: 450 / 2,000 = **22.5%**.
2. P1 = 150 / 500 = 0.30 (30%).
3. P0 = 300 / 1,500 = 0.20 (20%).
4. PR = 0.30 / 0.20 = **1.5**: the prevalence of hypertension is 50% higher among shift workers.
5. PD = 0.30 − 0.20 = **10 percentage points**.
6. POR = (150 × 1,200) / (350 × 300) = 180,000 / 105,000 = **1.71**.

The POR (1.71) is clearly larger than the PR (1.5) because hypertension is common. That is why, in cross-sectional studies of common conditions, it is recommended to report the PR (for example with Poisson regression with robust variance or log-binomial regression) rather than the POR from logistic regression. Every estimate should come with its confidence interval.

And even so: does shift work raise blood pressure, or do people with certain characteristics (age, sex, education) cluster in those jobs? Adjustment for [confounding](../confusion-y-modificacion-del-efecto/) is needed, and even that does not solve the timing problem.

## How it is interpreted

| Result | What it means | What it does not mean |
|---|---|---|
| Prevalence 22.5% | At the time of the study, nearly 1 in 4 adults had the condition | That 1 in 4 will develop it each year |
| PR = 1.5 | The condition is 50% more frequent among the exposed at that moment | That the exposure causes 50% more cases |
| PR = 1 | Prevalence is the same in both groups | That there is no relationship at all (confounding or bias may hide it) |
| PR < 1 | The condition is less frequent among the exposed | That the exposure protects: perhaps people who fell ill gave up the exposure |

## Limitations and specific biases

**Important**: the cross-sectional study is the weakest analytical design for causal questions, because it does not establish **temporal sequence**, the only essential criterion among those of [Bradford Hill](../causalidad-y-criterios-de-bradford-hill/).

- **Reverse causation.** If people with chronic bronchitis in a survey smoke *less* than others, it may be because they stopped when they fell ill. The disease changed the exposure.
- **Prevalence-incidence bias (Neyman bias).** A prevalence study over-represents **long-lasting** cases. If an exposure shortens the disease (through rapid death or recovery), it will look "protective". A snapshot of people who have had a heart attack misses those who died within hours.
- **Non-response bias.** Survey response rates have been falling for years; if non-responders are sicker (or healthier), prevalence is distorted. Weighting corrects this only in part.
- **Information bias.** Much of the data is self-reported: weight is under-reported and height over-reported, so self-reported obesity is usually lower than measured obesity. Self-reported hypertension only captures diagnosed cases.
- **Short or rare diseases.** For brief acute illnesses, point prevalence is so low that the design is useless; a cohort or a [case-control study](../estudios-de-casos-y-controles/) is better.

These problems are reviewed in [bias in epidemiology](../sesgos-en-epidemiologia/).

## Advantages

- **Quick and relatively cheap**: no follow-up.
- Allows **many exposures and many outcomes** to be studied at once.
- With probability sampling, results are **generalisable** to the population (good external validity).
- It is the **only direct way to measure prevalence**, which is what a health manager needs to size services.

## Relationship with other designs

| Design | Unit | Time | Typical measure |
|---|---|---|---|
| Cross-sectional | Individual | One moment | Prevalence, PR, POR |
| [Ecological](../estudios-ecologicos/) | Group (country, region) | Variable | Correlation between rates |
| Case-control | Individual | Backwards | Odds ratio |
| Cohort | Individual | Forwards | Incidence, RR, HR |
| [Clinical trial](../ensayos-clinicos-aleatorizados/) | Individual | Forwards, with assigned intervention | RR, ARR, NNT |

A survey with individual data is cross-sectional; if only regional averages are published and correlated, it becomes an ecological study, with its own risks. Cross-sectional studies are reported using the [STROBE](../../guias-y-recursos/strobe/) guideline, and the number of people to survey can be estimated with the [sample size calculator](../../calculadoras/calculadora-de-tamano-muestral/).

## Common mistakes, including in the media

- "**People who do X have more Y, so X causes Y**". The classic error: [correlation is not causation](../correlacion-no-es-causalidad/). A headline about a survey should say "is associated with".
- **Confusing prevalence with risk**. "20% of adults have hypertension" is not "20% will get it this year".
- **Comparing surveys with different methods**: a switch from face-to-face to online interviews, or from self-report to measurement, can create a "trend" that is merely an artefact.
- **Forgetting the denominator**: "3,000 people with diabetes" is meaningless without knowing how many were surveyed.

## Typical exam questions

**1. Which measure of frequency does a cross-sectional study provide?** Prevalence (point or period). It cannot estimate incidence because there is no follow-up.

**2. A cross-sectional study finds that patients with COPD smoke less than the general population. What is the most likely explanation?** Reverse causation: many stopped smoking after diagnosis. A cross-sectional study cannot tell which came first.

**3. In a survey, prevalence of a disease is 40% in the exposed and 20% in the unexposed. What are the PR and the POR?** PR = 0.40 / 0.20 = 2. POR = (0.40/0.60) / (0.20/0.80) = 0.667 / 0.25 = 2.67. The POR overestimates the PR because the disease is common.

## Sources

1. Celentano DD, Szklo M, Farag YMK. *Gordis Epidemiology*. 7th ed. Philadelphia: Elsevier; 2024.
2. Spanish Ministry of Health and National Statistics Institute. [Spanish Health Survey 2023: press release of results](https://www.ine.es/dyngs/Prensa/ESdE2023.htm) (in Spanish). Madrid: INE; 27 May 2025.
3. Spanish Ministry of Health. [Spanish Health Survey (ESdE 2023)](https://www.sanidad.gob.es/estadEstudios/estadisticas/encuestaSaludEspana/home.htm) (in Spanish). 2025.
4. Pollán M, Pérez-Gómez B, Pastor-Barriuso R, et al. Prevalence of SARS-CoV-2 in Spain (ENE-COVID): a nationwide, population-based seroepidemiological study. *Lancet*. 2020;396(10250):535-544.
5. Rothman KJ, Greenland S, Lash TL, et al. *Modern Epidemiology*. 4th ed. Philadelphia: Wolters Kluwer; 2021.
6. von Elm E, Altman DG, Egger M, et al. The Strengthening the Reporting of Observational Studies in Epidemiology (STROBE) statement: guidelines for reporting observational studies. *Lancet*. 2007;370(9596):1453-1457.
7. Porta M, ed. *A Dictionary of Epidemiology*. 6th ed. New York: Oxford University Press; 2014.
