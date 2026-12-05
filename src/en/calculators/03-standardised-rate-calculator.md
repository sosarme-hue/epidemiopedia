---
title: Standardised rate calculator
desc: Age-adjust the mortality or incidence of two populations so they can be compared fairly. Direct method (standardised rate) and indirect method (standardised mortality ratio, SMR), with formulas, a worked example and confidence interval.
img: calcul-calculadora-de-tasas-estand
img_alt: Population pyramid of Toronto, 2021
img_pie: Standardisation lets us compare populations as if they had the same age structure.
health: si
grupo: Tools
rel: conceptos-y-metodos/estandarizacion-de-tasas, conceptos-y-metodos/tasas-de-mortalidad-y-letalidad, conceptos-y-metodos/confusion-y-modificacion-del-efecto, conceptos-y-metodos/transicion-epidemiologica-y-demografica, vigilancia-y-control/registros-de-cancer-y-de-mortalidad
---
**In brief**

- **What it is for:** It compares mortality or incidence rates between populations (countries, regions, years) after removing the effect of one being older than the other.
- **What you need:** Direct method: cases and population by age group for each population, plus a standard population. Indirect method: population by age of the study group, total observed cases and reference rates by age.
- **How to read the result:** The standardised rate is a fictitious figure that is only useful for comparison. An SMR of 1.20 means 20% more deaths than expected for the population's age.
- **Watch out for:** Only compare standardised rates that use the **same** standard population, and do not compare several SMRs with each other.

## What it is for

Age is the strongest determinant of the risk of dying. An older region has more deaths per head even if people at each age live as well or better. Comparing crude rates mixes that age difference with the effect we are interested in: it is a problem of [confounding](../../conceptos-y-metodos/confusion-y-modificacion-del-efecto/). The full theory is in the entry on [standardisation of rates](../../conceptos-y-metodos/estandarizacion-de-tasas/); here we explain how to do the calculation.

## Formulas

**Direct method** (large populations, stable age-specific rates):

- Age-specific rate for age group i = cases_i / population_i
- Expected cases in the standard = sum of (rate_i × standard population_i)
- Directly standardised rate (DSR) = expected cases / total standard population
- Standardised rate ratio = DSR of A / DSR of B

**Indirect method** (small populations or few cases per group):

- Expected cases (E) = sum of (reference rate_i × study population_i)
- **Standardised mortality (or incidence) ratio, SMR = observed (O) / expected (E)**
- Byar's approximate 95% CI: lower limit = O × [1 − 1/(9O) − 1.96/(3√O)]³ / E; upper limit = (O+1) × [1 − 1/(9(O+1)) + 1.96/(3√(O+1))]³ / E

Common standard populations: the **2013 European Standard Population** (Eurostat), also used by the UK's ONS, and the **WHO World Standard** (2001), common in international comparisons; GBD uses its own standard.

## What you need

| Data | Direct | Indirect |
|---|---|---|
| Population by age group in each study population | Yes | Yes |
| Cases or deaths by age group | Yes | No (the total is enough) |
| Standard population by age | Yes | No |
| Reference rates by age | No | Yes |

Use the same age groups and the same units across all sources.

## Worked example

**Example (invented data).** Two regions of 100,000 people each. Region B is older.

| Age | Population A | Deaths A | Rate A (‰) | Population B | Deaths B | Rate B (‰) | Standard |
|---|---|---|---|---|---|---|---|
| 0-44 | 70,000 | 35 | 0.5 | 40,000 | 16 | 0.4 | 60,000 |
| 45-64 | 20,000 | 100 | 5 | 30,000 | 120 | 4 | 25,000 |
| 65 and over | 10,000 | 400 | 40 | 30,000 | 1,050 | 35 | 15,000 |
| Total | 100,000 | 535 | **5.35** | 100,000 | 1,186 | **11.86** | 100,000 |

1. Crude rates: B (11.86 ‰) looks more than twice as bad as A (5.35 ‰).
2. Expected deaths in the standard using A's rates: 0.5 × 60 + 5 × 25 + 40 × 15 = 30 + 125 + 600 = 755 → **DSR A = 7.55 ‰**.
3. Using B's rates: 0.4 × 60 + 4 × 25 + 35 × 15 = 24 + 100 + 525 = 649 → **DSR B = 6.49 ‰**.
4. Standardised rate ratio B/A = 6.49 / 7.55 = **0.86**: at equal age, B has 14% lower mortality. The crude difference was due to age.

**Indirect method (example).** Town C has 2,000 residents aged 0-44, 1,000 aged 45-64 and 1,000 aged 65 and over, and 50 deaths. Using A's rates as reference: E = 2 × 0.5 + 1 × 5 + 1 × 40 = 1 + 5 + 40 = 46. **SMR = 50 / 46 = 1.09** (Byar 95% CI: 0.81 to 1.43). There are 9% more deaths than expected, but the interval is compatible with no excess.

## How to read the result

| Result | Reading |
|---|---|
| DSR of A higher than DSR of B | A has higher mortality at equal age structure |
| Rate ratio or SMR = 1 | Same as the reference |
| SMR > 1 | More cases than expected for age |
| SMR < 1 | Fewer than expected |

**Important.** The absolute value of a DSR depends on the chosen standard: a rate standardised to the European population cannot be compared with one standardised to the world population. And two SMRs from different towns should not be compared with each other, because each is weighted by its own age structure.

## Limitations

- Standardisation **summarises**; if age-specific rate ratios point in opposite directions (effect modification), the summary hides information and the specific rates should be shown.
- With few cases per age group, direct rates are unstable: use the indirect method or merge age groups.
- It adjusts only for the variables included (age, sex), not for socioeconomic position or other [inequalities](../../prevencion-y-salud-publica/desigualdades-sociales-en-salud/).
- Quality depends on the numerators (death certificates, [cancer and mortality registries](../../vigilancia-y-control/registros-de-cancer-y-de-mortalidad/)) and on population registers.

Spain's INE publishes deaths by cause every year (the 2024 data in 2025), with age breakdowns that allow regions to be standardised and compared; in the UK, ONS publishes age-standardised mortality rates. Related: [mortality and case fatality rates](../../conceptos-y-metodos/tasas-de-mortalidad-y-letalidad/), [demographic transition](../../conceptos-y-metodos/transicion-epidemiologica-y-demografica/), [excess mortality](../../conceptos-y-metodos/exceso-de-mortalidad/) and [DALYs](../../conceptos-y-metodos/anos-de-vida-ajustados-por-discapacidad/). To compare two groups in a simple table, use the [2×2 table calculator](../calculadora-de-tabla-2-2/).

## Sources

1. Celentano DD, Szklo M, Farag YMK. *Gordis Epidemiology*. 7th ed. Philadelphia: Elsevier; 2024.
2. Instituto Nacional de Estadística. [Deaths by cause of death statistics. Year 2024](https://ine.es/dyngs/Prensa/pEDCM2024.htm). Madrid: INE; 2025.
3. GBD 2023 Disease and Injury and Risk Factor Collaborators. Burden of 375 diseases and injuries, risk-attributable burden of 88 risk factors, and healthy life expectancy in 204 countries and territories, 1990–2023. *Lancet*. 2025;406(10513).
4. Eurostat. *Revision of the European Standard Population. Report of Eurostat's task force*. Luxembourg: Publications Office of the European Union; 2013.
5. Ahmad OB, Boschi-Pinto C, Lopez AD, et al. *Age standardization of rates: a new WHO standard*. GPE Discussion Paper Series No. 31. Geneva: WHO; 2001.
6. Breslow NE, Day NE. *Statistical Methods in Cancer Research. Volume II: The Design and Analysis of Cohort Studies*. IARC Scientific Publications No. 82. Lyon: IARC; 1987.
