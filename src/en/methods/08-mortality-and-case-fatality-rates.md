---
title: Mortality and case fatality rates
desc: Mortality measures how many people die in a population; case fatality measures what proportion of people with a disease die of it. Types of rate, formulas, a worked example, why case fatality during an ongoing epidemic misleads, and how to read mortality figures.
img: concep-tasas-de-mortalidad-y-letal
img_alt: London Bill of Mortality from August 1665
img_pie: Mortality rates allow populations of different sizes to be compared.
health: si
grupo: Measuring disease
rel: conceptos-y-metodos/incidencia-y-prevalencia, conceptos-y-metodos/estandarizacion-de-tasas, conceptos-y-metodos/exceso-de-mortalidad, conceptos-y-metodos/esperanza-de-vida, vigilancia-y-control/registros-de-cancer-y-de-mortalidad
---
**In brief**

- **What it measures:** The **mortality rate** measures how often death occurs in a **whole population** over a period; **case fatality** measures the proportion of **people with a disease** who die of it.
- **How it is calculated:** Mortality = deaths / mid-period population (per 1,000 or 100,000 per year); case fatality = deaths from the disease / cases of that disease × 100.
- **How to interpret it:** Mortality depends on how many people fall ill and how many of them die; case fatality reflects the severity of the disease.
- **Common mistakes:** Confusing the two, comparing crude rates between populations with different age structures, and calculating case fatality during an ongoing epidemic without allowing for undetected cases and deaths that have not yet happened.

## What they are

Deaths are the oldest, most complete and most reliable health data there are. Since the London bills of mortality analysed by [John Graunt](../../personajes/john-graunt/) (1662) and the civil registration organised by [William Farr](../../personajes/william-farr/) in England, counting deaths and their causes has been the foundation of public health. In Spain they are collected by the National Statistics Institute (**INE**) from the medical death certificate and statistical bulletin; in England and Wales, by the ONS. They feed the [mortality registries](../../vigilancia-y-control/registros-de-cancer-y-de-mortalidad/).

Two ideas that must not be mixed up:

- **Mortality:** what proportion of the **population** dies (of one cause or all causes) over a period? The denominator is the whole population.
- **Case fatality:** what proportion of **people with the disease** die of it? The denominator is the cases.

A disease can be highly lethal yet cause little mortality ([rabies](../../enfermedades/rabia/): almost every symptomatic case dies, but there are very few cases in Europe) or have low case fatality yet cause high mortality ([influenza](../../enfermedades/gripe/): low case fatality, but millions of cases every winter).

## The formulas

| Measure | Formula (plain text) | Usual multiplier |
|---|---|---|
| **Crude death rate** | all deaths in year / mid-year population | × 1,000 |
| **Cause-specific mortality rate** | deaths from the cause / mid-year population | × 100,000 |
| **Age- (and sex-) specific rate** | deaths in that age group / population of that group | × 100,000 |
| **Proportional mortality** | deaths from the cause / all deaths | × 100 (%) |
| **Infant mortality rate** | deaths under 1 year / live births in the year | × 1,000 live births |
| **Neonatal mortality** | deaths in the first 28 days / live births | × 1,000 live births |
| **Maternal mortality ratio** | maternal deaths / live births | × 100,000 live births |
| **Case fatality** (case fatality rate, CFR) | deaths from the disease / cases of the disease (over a period) | × 100 (%) |
| **Infection fatality ratio** (IFR) | deaths / **all** infections (including asymptomatic) | × 100 (%) |

Points to note:

- The mid-year (1 July) population approximates the person-years lived by the population, so mortality is strictly a **rate** (an [incidence](../incidencia-y-prevalencia/) of death).
- Case fatality, although called a "rate", is a **proportion**: there is no time in the denominator. Many epidemiologists therefore prefer "case fatality ratio" or "case fatality proportion".
- Infant and maternal mortality use **live births**, not the population, as the denominator: technically they are ratios.
- **Proportional mortality** says nothing about risk: 26% of deaths being from cancer does not mean that 26% of the population dies of cancer each year.

A useful relationship, approximate for acute diseases: **cause-specific mortality ≈ incidence × case fatality**.

## Worked example (invented example)

A province has 500,000 inhabitants on 1 July. During the year:

- 5,000 people die of all causes; 1,300 of them from cancer.
- 2,000 cases of a severe pneumonia are notified, of whom 150 die.
- 3,500 babies are born alive; 9 die before their first birthday.

1. Crude death rate = 5,000 / 500,000 × 1,000 = **10 per 1,000 population per year**.
2. Cancer mortality = 1,300 / 500,000 × 100,000 = **260 per 100,000**.
3. Proportional mortality from cancer = 1,300 / 5,000 × 100 = **26%**.
4. Case fatality of the pneumonia = 150 / 2,000 × 100 = **7.5%**.
5. Pneumonia mortality = 150 / 500,000 × 100,000 = **30 per 100,000**. Check the relationship: incidence (2,000 / 500,000 = 400 per 100,000) × case fatality (0.075) = 30 per 100,000.
6. Infant mortality = 9 / 3,500 × 1,000 = **2.6 per 1,000 live births**.

## Real figures: Spain and the world

According to **INE's deaths by cause statistics**, in **2024** **cancers** (rate **236.4 per 100,000**) were ahead of **circulatory diseases** (**231.8 per 100,000**) as the leading cause of death; in the final data, cancers accounted for **26.5%** of deaths and circulatory diseases **26.1%**. In **2025** (provisional data published in June 2026), cancers reached **26.3%** and circulatory diseases fell to **25.7%**; lung cancer was the cancer causing most deaths (**23,479**).

In 2025, **444,945 people** died in Spain (provisional vital statistics). With a population of about 49 million, the crude rate is around **9 per 1,000**. That is higher than in many poor, young countries, and not because Spaniards die more at each age: it is the effect of an older population. To compare, rates must be [age-standardised](../estandarizacion-de-tasas/). The same applies to the UK, whose crude death rate is also inflated by an ageing population.

Worldwide, the **GBD 2023** study (*Lancet*, 2025) again places ischaemic heart disease and stroke as the leading age-standardised causes of death; COVID-19, top of the list in 2021, fell to 20th place in 2023.

## Case fatality in epidemics: why it misleads

Case fatality looks simple, but during an ongoing epidemic it is almost always **poorly estimated**:

| Problem | What happens | Effect on "crude" case fatality |
|---|---|---|
| **Under-detection of mild cases** | Only severe or hospitalised cases are diagnosed | **Overestimates** it |
| **Delay between case and death** | Some recent cases will die later | **Underestimates** it early on |
| **Unattributed deaths** | Deaths without a diagnostic test | Underestimates it |
| **Different age of cases** | An older population has higher case fatality | Makes countries and waves non-comparable |
| **Changes in testing** | More tests = more mild cases in the denominator | Lowers case fatality without any change in the virus |

A real example: in the first wave of [COVID-19](../../enfermedades/covid-19/) in Spain, case fatality calculated from confirmed cases exceeded 10% at times, because only severe cases were being tested. The **ENE-COVID** seroprevalence study made it possible to estimate all infections: the **infection fatality risk** was **0.8%** using confirmed deaths and **1.1%** using excess deaths, with a huge age gradient (11.6% to 16.4% in men aged 80 or over; Pastor-Barriuso et al., *BMJ*, 2020). That is why [excess mortality](../exceso-de-mortalidad/) is often the best measure of an epidemic's real impact.

Other reference values: [Ebola virus disease](../../enfermedades/enfermedad-por-el-virus-del-ebola/) has an average case fatality of around **50%**, ranging from 25% to 90% depending on the outbreak, according to WHO; symptomatic rabies is almost always fatal. In the [West African Ebola epidemic](../../brotes-y-pandemias/ebola-en-africa-occidental-2014-2016/), case fatality was estimated using only closed cases (those who had died or recovered).

**Important:** case fatality depends on **access to care**. The same disease kills more where there are no hospitals, oxygen or intensive care.

## How to interpret them

| Question | Appropriate measure |
|---|---|
| How heavy is this cause of death in the country? | Cause-specific rate (and standardised rate) |
| How important is it relative to all deaths? | Proportional mortality |
| How serious is the disease for those who have it? | Case fatality (better, infection fatality) |
| Are more people dying than expected this winter? | [Excess mortality](../exceso-de-mortalidad/) |
| Are people living longer than before? | [Life expectancy](../esperanza-de-vida/), calculated from age-specific rates |
| What is the level of health development? | Infant and maternal mortality |

## Common errors of interpretation (including in the press)

- **"Disease X has a mortality of 2%"**, when case fatality is meant. A 2% mortality would mean one in 50 inhabitants dying.
- **Comparing crude rates** of regions or countries with different age pyramids: in Spain, Asturias and Galicia have higher crude rates than younger regions, mainly because of age.
- **Reading proportional mortality as risk:** if cardiovascular deaths fall, the percentage of deaths from cancer rises even if the risk of dying of cancer does not change.
- **Comparing case fatality** between countries in a pandemic without considering testing and the age of cases.
- **Forgetting the quality of certification:** death certificates contain errors; the "underlying cause" depends on how they are completed and coded (ICD-10).

## Relation to other measures

Mortality is an [incidence](../incidencia-y-prevalencia/) rate of death. Age-specific rates build the [life table](../esperanza-de-vida/); deaths and the age at which they occur give the years of life lost that form part of [DALYs](../anos-de-vida-ajustados-por-discapacidad/); a standard population gives [standardised](../estandarizacion-de-tasas/) rates, also available in the [standardised rates calculator](../../calculadoras/calculadora-de-tasas-estandarizadas/). Patient survival analysis uses the [hazard ratio](../hazard-ratio-y-analisis-de-supervivencia/).

## Typical exam questions

**1. A disease has an incidence of 50 per 100,000 and a case fatality of 20%. What is its approximate mortality?**
50 × 0.20 = 10 per 100,000.

**2. Why does case fatality calculated from confirmed cases early in an epidemic usually overestimate severity?**
Because mostly severe cases are detected; mild and asymptomatic cases do not enter the denominator.

**3. What denominator does the infant mortality rate use?**
Live births in the same year, not the total population.

## Sources

1. Instituto Nacional de Estadística. [Deaths according to cause of death. 2024](https://ine.es/dyngs/Prensa/pEDCM2024.htm). Madrid: INE; 2025.
2. Instituto Nacional de Estadística. [Deaths according to cause of death. 2025 (provisional data)](https://ine.es/dyngs/Prensa/en/pEDCM2025.htm). Madrid: INE; 2026.
3. GBD 2023 Causes of Death Collaborators. Global burden of 292 causes of death in 204 countries and territories, 1990–2023. *Lancet*. 2025;406(10513).
4. Pastor-Barriuso R, Pérez-Gómez B, Hernán MA, et al. Infection fatality risk for SARS-CoV-2 in community dwelling population of Spain: nationwide seroepidemiological study. *BMJ*. 2020;371:m4509.
5. World Health Organization. [Ebola virus disease. Fact sheet](https://www.who.int/news-room/fact-sheets/detail/ebola-virus-disease). Geneva: WHO.
6. Celentano DD, Szklo M. *Gordis Epidemiology*. 7th ed. Philadelphia: Elsevier; 2024.
7. Porta M, ed. *A Dictionary of Epidemiology*. 6th ed. New York: Oxford University Press; 2014.
8. World Health Organization. [World health statistics 2025: monitoring health for the SDGs](https://www.who.int/data/gho/publications/world-health-statistics). Geneva: WHO; 2025.
