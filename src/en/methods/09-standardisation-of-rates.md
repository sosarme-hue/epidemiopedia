---
title: Standardisation of rates
desc: How to compare mortality or incidence between populations with different age structures. The direct method and the standardised rate, the indirect method and the standardised mortality ratio (SMR), standard populations, a step-by-step worked example and the pitfalls.
img: concep-estandarizacion-de-tasas
img_alt: Single-age population pyramid of Denmark, 2020
img_pie: Standardising means comparing two populations as if they had the same age structure.
health: si
grupo: Measuring disease
rel: conceptos-y-metodos/tasas-de-mortalidad-y-letalidad, calculadoras/calculadora-de-tasas-estandarizadas, conceptos-y-metodos/confusion-y-modificacion-del-efecto, conceptos-y-metodos/incidencia-y-prevalencia, conceptos-y-metodos/transicion-epidemiologica-y-demografica
---
**In brief**

- **What it measures:** A standardised rate is the rate a population would have **if its age (or sex) structure were that of a reference population**. It allows populations to be compared with the effect of age removed.
- **How it is calculated:** **Direct** method: each population's age-specific rates are applied to a standard population. **Indirect** method: reference rates are applied to the study population and observed deaths are divided by expected deaths (**SMR**).
- **How to interpret it:** It is for comparison, not description: the standardised figure is fictitious and changes with the standard chosen.
- **Common mistakes:** Comparing crude rates of old and young populations, comparing standardised rates that use different standards, or comparing several SMRs with each other.

## Why standardisation is needed

Age is the strongest determinant of the risk of death and of almost every chronic disease. An older population will have **more deaths per inhabitant** even if, at every age, people fare better than in a young population. If crude rates are compared, the age difference creeps into the comparison: it is a problem of [confounding](../confusion-y-modificacion-del-efecto/), with age as the confounder.

Common examples:

- Spain's crude death rate (about 9 per 1,000) is higher than that of many low-income countries with very young populations.
- Within Spain, older regions such as Asturias, Galicia or Castile and León have higher crude rates of mortality and [cancer](../../enfermedades/cancer/) than younger regions, mainly because of age. In the UK, coastal areas with many retired people show the same effect.
- The same region, compared with itself 30 years ago, has more deaths from [dementia](../../enfermedades/demencia/) or cancer, largely because there are more older people (the [demographic transition](../transicion-epidemiologica-y-demografica/)).

The solution is to compare **rate by rate across age groups** (the most informative, but hard to summarise) or to **summarise it in a single age-adjusted figure**: that is standardisation.

## Direct method

Take a **standard population** and apply to it the **age-specific rates** of each population being compared. The result is the number of deaths (or cases) the standard population would have if it had the study population's rates.

**Formula (plain text):**

Directly standardised rate = sum of (age-specific rate in age group i of the study population × standard population in age group i) / total standard population

**When to use it:** when populations are **large** and stable age-specific rates are available (countries, regions, time series).

## Indirect method

Take the **age-specific rates of a reference population** (for example, the whole country) and apply them to the age structure of the study population (for example, a town). This gives the **expected** deaths, which are compared with the **observed** deaths.

**Formulas (plain text):**

Expected deaths = sum of (reference rate in age group i × study population in age group i)

**SMR = observed deaths / expected deaths** (often × 100)

The **standardised mortality ratio (SMR)** is 1 (or 100) if the study population dies like the reference population; 1.25 (or 125) means 25% more deaths than expected for its age. For incidence, the standardised incidence ratio (SIR) is used.

**When to use it:** when populations are **small** (towns, cohorts of workers) and their age-specific rates are unstable, or when only the total number of deaths, not their age distribution, is known.

## Step-by-step worked example (invented example)

Two cities of 100,000 inhabitants. City A is young; city B is older.

| Age | Population A | Rate A (per 1,000) | Deaths A | Population B | Rate B (per 1,000) | Deaths B |
|---|---|---|---|---|---|---|
| 0-39 | 60,000 | 1.0 | 60 | 30,000 | 0.8 | 24 |
| 40-64 | 30,000 | 4.0 | 120 | 35,000 | 3.6 | 126 |
| 65 and over | 10,000 | 40.0 | 400 | 35,000 | 35.0 | 1,225 |
| **Total** | 100,000 | — | **580** | 100,000 | — | **1,375** |

**Crude rates:** A = 580 / 100,000 × 1,000 = **5.8 per 1,000**; B = 1,375 / 100,000 × 1,000 = **13.75 per 1,000**. At first sight, more than twice as many people die in B.

But **at every age B's rate is lower** than A's. The crude difference is entirely due to age.

**Step 1. Direct method.** Standard population (invented): 40,000 aged 0-39, 35,000 aged 40-64 and 25,000 aged 65 and over (total 100,000).

| Age | Standard population | Expected deaths with A's rates | Expected deaths with B's rates |
|---|---|---|---|
| 0-39 | 40,000 | 40,000 × 0.001 = 40 | 40,000 × 0.0008 = 32 |
| 40-64 | 35,000 | 35,000 × 0.004 = 140 | 35,000 × 0.0036 = 126 |
| 65 and over | 25,000 | 25,000 × 0.040 = 1,000 | 25,000 × 0.035 = 875 |
| **Total** | 100,000 | **1,180** | **1,033** |

Standardised rate of A = 1,180 / 100,000 × 1,000 = **11.8 per 1,000**.
Standardised rate of B = 1,033 / 100,000 × 1,000 = **10.3 per 1,000**.

The **comparative mortality figure** B/A = 10.33 / 11.8 = **0.88**: adjusting for age, mortality in B is 12% lower than in A. The comparison has been reversed.

**Step 2. Indirect method.** Suppose that for city B we know only the total number of deaths (1,375) and its population by age, and we use A's rates as the reference.

Expected deaths in B = 30,000 × 0.001 + 35,000 × 0.004 + 35,000 × 0.040 = 30 + 140 + 1,400 = **1,570**.

SMR of B = 1,375 / 1,570 = **0.88** (or 88): B has 12% fewer deaths than it would have with A's rates.

This example is a form of **Simpson's paradox**: an association seen in the total is reversed within each stratum. You can repeat the calculation with your own data in the [standardised rates calculator](../../calculadoras/calculadora-de-tasas-estandarizadas/).

## Most widely used standard populations

| Standard | Who uses it | Comment |
|---|---|---|
| **European Standard Population 2013** (ESP 2013) | Eurostat, ONS and many European bodies | Replaced the younger 1976 version; reflects European ageing |
| **WHO World Standard Population** (2000-2025) | WHO | Based on the world average; published by Ahmad et al. in 2001 |
| **Segi world population** (1960) | Cancer registries, IARC | Very young; traditional for comparing cancer incidence |
| **GBD's own standard** | Global Burden of Disease study | GBD 2023 reports all its "age-standardised" rates with its own population |
| National population or a specific year | National studies | Useful for internal time series |

**Important:** the standardised figure **depends on the standard**. With an older standard population, standardised rates are higher. That is why **only standardised rates using the same standard can be compared**, and the text must state which was used.

## Real examples

- **GBD 2023** (*Lancet*, 2025) shows why standardisation matters: total global [DALYs](../anos-de-vida-ajustados-por-discapacidad/) **rose** from 2.64 billion in 2010 to 2.80 billion in 2023 because of population growth and ageing, but the **age-standardised rate fell by 12.6%**. Both figures are true: they answer different questions (how much burden there is, and what the risk is at each age).
- Cardiovascular mortality in Spain has been falling for decades in standardised rates, although the absolute number of deaths has not fallen as much because there are many more older people; in 2024 and 2025 cancers were ahead of circulatory diseases as the leading cause of death, according to INE.
- In [occupational health](../../prevencion-y-salud-publica/salud-laboral/), SMRs are used to compare the mortality of a cohort of workers with that of the general population. They often come out below 1 because of the **healthy worker effect**: people in work are, from the outset, healthier than the general population, which includes people who are ill or disabled.
- Small-area mortality atlases (by municipality or census tract) use SMRs, often smoothed with Bayesian methods, to show [social inequalities in health](../../prevencion-y-salud-publica/desigualdades-sociales-en-salud/) within a single city.

## How to interpret it

| Result | Reading |
|---|---|
| Higher crude rate, same standardised rate | The difference is explained by age |
| Higher standardised rate | Greater risk at the same age (with the standard used) |
| SMR = 1.00 | Mortality as expected for age |
| SMR = 1.30 (95% CI 1.10-1.52) | 30% more deaths than expected; the interval excludes 1 |
| SMR = 1.30 (95% CI 0.85-1.90) | Compatible with no excess; small population |
| Age-specific rates that cross | Do not summarise in a single figure: there is [effect modification](../confusion-y-modificacion-del-efecto/) |

## Common errors of interpretation

- **Comparing crude rates** between regions or countries with different age pyramids. The most common error in the press ("the county with the most cancer deaths").
- **Presenting the standardised rate as "the real one".** It is a fictitious number that only serves for comparison.
- **Comparing standardised rates using different standards** (for example, one with the 1976 European population and another with the 2013 version).
- **Comparing several SMRs with each other.** Each SMR is weighted by its own population's age structure; two towns with SMRs of 1.10 and 1.20 cannot be ranked with confidence. The SMR compares each population with the reference, not with each other.
- **Forgetting chance:** in small populations a high SMR may be due to a handful of deaths. Look at the [confidence interval](../intervalos-de-confianza-y-valor-p/).
- **Standardising when age-specific rates cross:** the summary figure hides that one thing happens in the young and the opposite in the old.

## Relation to other measures

Standardisation is one way of controlling confounding in analysis, like stratification or regression. It is applied to [mortality rates](../tasas-de-mortalidad-y-letalidad/), [incidence and prevalence](../incidencia-y-prevalencia/) rates and burden indicators. [Life expectancy](../esperanza-de-vida/) is itself an indicator independent of age structure, because it is calculated from age-specific rates. The first age-adjusted comparisons of mortality between districts go back to [William Farr](../../personajes/william-farr/) in the 19th century.

## Typical exam questions

**1. You want to compare the mortality of a small village with that of the whole country. Which method do you use?**
The indirect method (SMR), because the village's age-specific rates would be very unstable.

**2. The crude cancer rate in county X is higher than in county Y, but the standardised rate is the same. What do you conclude?**
That the crude difference is due to different age structures (X is older).

**3. Why can two SMRs calculated for two different towns not be compared directly?**
Because each is weighted by the age structure of its own town.

## Sources

1. Celentano DD, Szklo M. *Gordis Epidemiology*. 7th ed. Philadelphia: Elsevier; 2024.
2. Rothman KJ, Lash TL, VanderWeele TJ, Haneuse S. *Modern Epidemiology*. 4th ed. Philadelphia: Wolters Kluwer; 2021.
3. Eurostat. *Revision of the European Standard Population. Report of Eurostat's task force*. Luxembourg: Publications Office of the European Union; 2013.
4. Ahmad OB, Boschi-Pinto C, Lopez AD, et al. *Age standardization of rates: a new WHO standard*. GPE Discussion Paper Series No. 31. Geneva: WHO; 2001.
5. GBD 2023 Disease and Injury and Risk Factor Collaborators. Burden of 375 diseases and injuries, risk-attributable burden of 88 risk factors, and healthy life expectancy in 204 countries and territories, 1990–2023. *Lancet*. 2025;406(10513).
6. Instituto Nacional de Estadística. [Deaths according to cause of death. 2024](https://ine.es/dyngs/Prensa/pEDCM2024.htm). Madrid: INE; 2025.
7. Instituto Nacional de Estadística. [Deaths according to cause of death. 2025 (provisional data)](https://ine.es/dyngs/Prensa/en/pEDCM2025.htm). Madrid: INE; 2026.
8. Porta M, ed. *A Dictionary of Epidemiology*. 6th ed. New York: Oxford University Press; 2014.
