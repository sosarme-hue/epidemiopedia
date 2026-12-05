---
title: Excess mortality
desc: The difference between the deaths observed and those that would have been expected without an extraordinary event. How the baseline is calculated, what the P-score is, how it was used for COVID-19 and heatwaves, and the mistakes people make when reading it.
img: concep-exceso-de-mortalidad
img_alt: Chart of observed and expected daily mortality in Spain, 2018-2020
img_pie: Excess mortality compares observed deaths with those expected on the basis of previous years.
health: si
grupo: Measuring disease
rel: conceptos-y-metodos/tasas-de-mortalidad-y-letalidad, conceptos-y-metodos/esperanza-de-vida, enfermedades/calor-extremo-y-salud, brotes-y-pandemias/pandemia-de-covid-19, vigilancia-y-control/vigilancia-epidemiologica, enfermedades/gripe
---
**In brief**

- **What it measures:** How many **extra** deaths, from any cause, there have been in a period compared with those expected if nothing out of the ordinary had happened (an epidemic, a heatwave, a war).
- **How it is calculated:** Excess = observed deaths − expected deaths. Expected deaths come from a model built on previous years (trend, seasonality, population). The **P-score** expresses it as a percentage.
- **How to interpret it:** It captures at once the direct deaths from the event, undiagnosed deaths and indirect ones (for example, from delays in care), minus those that were avoided. The WHO estimated **14.9 million excess deaths** associated with the COVID-19 pandemic in 2020-2021.
- **Common mistakes:** Confusing the excess with deaths "caused by" a disease, forgetting that it depends on the chosen baseline, and reading the figures for the most recent weeks without allowing for reporting delays.

## What excess mortality is

**Excess mortality** is the difference between the number of deaths **observed** in a given population and period and the number of deaths **expected** in the absence of the event being studied. It is calculated on **all-cause mortality**, which makes it a robust indicator: it does not depend on doctors getting the cause of death right, on the availability of diagnostic tests, or on how each country defines a "case".

The idea is old. In the 19th century, [William Farr](../../personajes/william-farr/) was already comparing London's weekly deaths during influenza and cholera epidemics with those of normal years. In 1963, Robert Serfling of the CDC formalised a regression model with a seasonal term to estimate pneumonia and influenza deaths above expected levels, the basis of many current [influenza](../../enfermedades/gripe/) surveillance systems. The [1918 influenza pandemic](../../brotes-y-pandemias/gripe-de-1918/) has been studied retrospectively with this approach, and the [COVID-19 pandemic](../../brotes-y-pandemias/pandemia-de-covid-19/) turned it into an indicator followed daily by the press.

## How it is calculated

### Formulae

- **Absolute excess** = D(observed) − D(expected)
- **P-score (relative excess)** = [D(observed) − D(expected)] / D(expected) × 100
- **Excess rate** = absolute excess / population × 100,000 (allows populations of different sizes to be compared)
- **Z-score** = [D(observed) − D(expected)] / standard deviation of the baseline (used by EuroMOMO to compare countries)

### The baseline: what is expected

Everything depends on how expected deaths are calculated. The most widely used methods are:

| Method | How it works | Advantages | Drawbacks |
|---|---|---|---|
| Average of the previous 5 years | Mean deaths for the same week or month in earlier years | Very simple | Ignores ageing and population growth |
| Regression with trend and seasonality (Serfling type) | Fits a linear trend and sine-cosine waves to previous years | Captures trend and winter peaks | Sensitive to which years are excluded |
| Models with population and age | Calculate expected age- and sex-specific rates and apply them to the current population | Corrects for ageing | Needs good population data |
| Models with temperature | Include expected daily temperature (like the MoMo system in summer) | Separate out the effect of heat | More complex and subject to revision |

In Spain, the **MoMo system** of the National Centre of Epidemiology (ISCIII) estimates expected mortality daily using deaths from computerised civil registers, and in summer it calculates deaths attributable to extreme temperatures. In Europe, the **EuroMOMO** network publishes weekly excess mortality for several countries using a common method. In the UK, the ONS and the Office for Health Improvement and Disparities publish their own excess death estimates.

### Worked example (invented)

In a region, during one week in January, **9,800 deaths** are registered. The baseline model, fitted on the five previous winters and the current population, expected **8,000** (95% prediction interval: 7,600-8,400). The region has 5 million inhabitants.

1. **Absolute excess** = 9,800 − 8,000 = **1,800 deaths**.
2. **P-score** = 1,800 / 8,000 × 100 = **22.5%**.
3. **Excess rate** = 1,800 / 5,000,000 × 100,000 = **36 per 100,000 inhabitants**.
4. **Is it significant?** Yes: 9,800 is well above the upper limit of the prediction interval (8,400). Had 8,300 deaths been observed, the "excess" of 300 would lie within expected variability.
5. **Range of the excess:** using the ends of the interval, between 9,800 − 8,400 = 1,400 and 9,800 − 7,600 = 2,200 deaths.

If only 1,000 laboratory-confirmed influenza deaths have been reported that week, the other 800 may be due to undiagnosed influenza, cardiovascular complications triggered by the infection, overstretched services or other causes (cold, other viruses).

## How to interpret it

| Result | Reading |
|---|---|
| Positive excess outside the expected interval | Something has pushed mortality above its usual level |
| Negative excess (deficit) | Fewer people died than expected (for example, a mild influenza season, or the period after a large excess) |
| Excess much larger than reported deaths from the cause | Underdiagnosis, indirect effects or both |
| Excess followed by a deficit | Possible **harvesting effect**: the event brought forward by a few weeks the deaths of very frail people |

Excess mortality is a **net balance**: it adds direct and indirect deaths and subtracts those avoided. During the 2020 lockdowns, for instance, deaths from [road traffic injuries](../../enfermedades/lesiones-por-trafico/) and some infections fell, partly offsetting the total excess.

## Real examples

### COVID-19

- **World:** the WHO estimated around **14.9 million excess deaths** (range 13.3-16.6 million) associated with the pandemic in 2020 and 2021, compared with 5.4 million reported [COVID-19](../../enfermedades/covid-19/) deaths: almost three times as many (Msemburi et al., *Nature*, 2023).
- **Spain:** the INE counted 493,776 deaths in 2020, 17.9% more than in 2019. This crude increase is not exactly the excess, because an ageing population has slightly more expected deaths every year; that is why models give somewhat different figures.

### Heatwaves

- **Spain, summer 2025:** MoMo estimated **3,832 deaths attributable to heat** between 16 May and 30 September, compared with 2,042 in 2024; almost 96% were in people over 65. In the same period only 25 deaths from heatstroke were confirmed (Spanish Ministry of Health, October 2025). The gap shows why excess mortality is indispensable: heat kills mainly by **destabilising cardiovascular and respiratory disease**, and those deaths are certified under another cause. More in [extreme heat and health](../../enfermedades/calor-extremo-y-salud/) and [climate change and health](../../enfermedades/cambio-climatico-y-salud/).
- **Europe, summer 2024:** a study led by ISGlobal estimated **62,775 heat-related deaths** in 32 European countries (95% CI 36,765-84,379), 6,743 of them in Spain (Janoš et al., *Nature Medicine*, 2025). That this figure for Spain is more than three times MoMo's for the same summer does not mean either is wrong: they measure different things (the whole effect of temperature versus deaths attributable to days of extreme heat) with different models. It is the best lesson on **why the definition and the baseline matter**.

**Important**: excess mortality estimates for the latest weeks are always provisional. Registrations take time to arrive (reporting delay), so recent figures usually **rise** as they are consolidated, and systems such as MoMo themselves warn that their values may be revised.

## Common interpretation mistakes

1. **"The excess is the deaths caused by the virus."** No. It is a balance of all causes; it includes indirect effects and nets off deaths avoided. Attributing causes needs other analyses.
2. **Comparing countries with absolute figures.** A large country will always have more excess deaths. Use rates per 100,000, P-scores or, better still, [age-standardised](../estandarizacion-de-tasas/) rates.
3. **Ignoring the baseline.** Two teams with different methods may obtain very different excesses for the same country; a simple average of previous years tends to overestimate the excess in ageing populations.
4. **Reading the latest weeks as final** (see reporting delay).
5. **Forgetting the harvesting effect.** An excess followed by a deficit does not mean the problem "wasn't that bad": many of those people lost weeks or months of life, not days.
6. **Confusing excess mortality with [case fatality](../tasas-de-mortalidad-y-letalidad/).** Case fatality is the proportion of cases who die; the excess does not need to know the cases.

## Relationship with other measures

- It is the basis for estimating the burden of seasonal influenza when not every case can be confirmed, together with [syndromic and sentinel surveillance](../../vigilancia-y-control/vigilancia-sindromica-y-centinela/).
- Excess deaths translate into lost [life expectancy](../esperanza-de-vida/) and [disability-adjusted life years](../anos-de-vida-ajustados-por-discapacidad/).
- It relies on good [mortality registers](../../vigilancia-y-control/registros-de-cancer-y-de-mortalidad/) and is part of the [epidemiological surveillance](../../vigilancia-y-control/vigilancia-epidemiologica/) coordinated in Spain by the [CNE and RENAVE](../../guias-y-recursos/centro-nacional-de-epidemiologia-y-renave/).
- Communicating it well, with its uncertainty, is a challenge for [risk communication](../../vigilancia-y-control/comunicacion-de-riesgos/).

## Typical exam questions

**1. In one month 4,400 deaths are observed and 4,000 were expected. What is the P-score?**
(4,400 − 4,000) / 4,000 × 100 = **10%**.

**2. Why use all-cause mortality rather than only deaths attributed to the disease?**
Because it does not depend on diagnostic capacity or certification criteria, and it also captures indirect effects; so countries and periods can be compared.

**3. After a heatwave with excess mortality, the following weeks show mortality below expected levels. What is this phenomenon called?**
The harvesting effect (or mortality displacement).

## Sources

1. Msemburi W, Karlinsky A, Knutson V, et al. The WHO estimates of excess mortality associated with the COVID-19 pandemic. *Nature*. 2023;613:130-137. doi:10.1038/s41586-022-05522-2.
2. World Health Organization. [14.9 million excess deaths associated with the COVID-19 pandemic in 2020 and 2021](https://www.who.int/news/item/05-05-2022-14.9-million-excess-deaths-were-associated-with-the-COVID-19-pandemic-in-2020-and-2021). News release, 5 May 2022.
3. Ministerio de Sanidad (Spain). In 2025 heat-attributed mortality rose by 87% and extreme heat episodes by 73% compared with 2024. Press release (in Spanish), 2 October 2025.
4. Centro Nacional de Epidemiología, ISCIII. [MoMo: daily all-cause mortality surveillance](https://momo.isciii.es/). Accessed 2026.
5. Janoš T, et al. Heat-related mortality in Europe during 2024 and health emergency forecasting to reduce preventable deaths. *Nat Med*. 2025;31(12):4065-4074. doi:10.1038/s41591-025-03954-7.
6. Instituto Nacional de Estadística (INE). Deaths by cause of death. 2020. Press release, 2021.
7. Karlinsky A, Kobak D. Tracking excess mortality across countries during the COVID-19 pandemic with the World Mortality Dataset. *eLife*. 2021;10:e69336.
8. Serfling RE. Methods for current statistical analysis of excess pneumonia-influenza deaths. *Public Health Rep*. 1963;78:494-506.
9. Celentano DD, Szklo M, Farag Y. *Gordis Epidemiology*. 7th ed. Philadelphia: Elsevier; 2024.

*Sources reviewed and updated in December 2026.*
