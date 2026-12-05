---
title: Life expectancy
desc: How many years a person would live on average if today's death rates stayed the same throughout their life. How it is calculated with a life table, how to interpret it, why it is not a forecast and which mistakes keep appearing in the press.
img: concep-esperanza-de-vida
img_alt: World map of life expectancy in 2020
img_pie: Life expectancy sums up the mortality of every age group in a population in a single figure.
health: si
grupo: Measuring disease
rel: conceptos-y-metodos/tasas-de-mortalidad-y-letalidad, conceptos-y-metodos/estandarizacion-de-tasas, conceptos-y-metodos/anos-de-vida-ajustados-por-discapacidad, conceptos-y-metodos/exceso-de-mortalidad, prevencion-y-salud-publica/desigualdades-sociales-en-salud, personajes/john-graunt
---
**In brief**

- **What it measures:** The average number of years a person of a given age would live if, for the rest of their life, they experienced the age-specific death rates observed in a particular period. At birth, it sums up the mortality of every age in one figure.
- **How it is calculated:** With a **life table**: age-specific death rates are applied to a fictitious cohort (for example, 100,000 births), the years lived by all its members are added up and divided by the survivors at each age.
- **How to interpret it:** It is a summary indicator of a population's health that does not depend on its age structure. In Spain it was **84.01 years in 2024** (INE, 2025).
- **Common mistakes:** Reading it as a forecast of how long a newborn will live, or believing that a life expectancy of 35 means adults used to die at 35.

## What life expectancy is

**Life expectancy at age x** (ex) is the average number of years still to be lived by a person who has reached that age, **assuming that the age-specific death rates of the period studied remain constant** for the rest of their life. The most quoted figure is **life expectancy at birth** (e0), but it can be calculated for any age: at 65, for instance, it tells us how many years of retirement can be expected on average.

It grew out of the mortality tables that [John Graunt](../../personajes/john-graunt/) built in 1662 from the London Bills of Mortality, and the life table that the astronomer Edmond Halley published in 1693 using data from Breslau. In the 19th century, [William Farr](../../personajes/william-farr/) turned it into a routine tool of the English General Register Office to compare the health of rich and poor districts.

Its great advantage over the [crude death rate](../tasas-de-mortalidad-y-letalidad/) is that it **does not depend on the population's age structure**: an ageing country has a high crude death rate even if its people live long lives, whereas life expectancy, built from age-specific rates, allows countries and periods to be compared without needing to [standardise](../estandarizacion-de-tasas/).

## How it is calculated: the life table

### Period and cohort life expectancy

- **Period life expectancy:** uses the age-specific death rates of one year (or a three-year period) and applies them to an imaginary cohort. This is the figure published by the INE in Spain, the WHO or the UK Office for National Statistics (ONS). It describes mortality **at that moment**.
- **Cohort life expectancy:** follows a real generation (people born in 1930, say) until the last member dies. It can only be calculated in full for generations that have died out, or projected with assumptions about future mortality.

### Columns of a life table

| Symbol | Meaning |
|---|---|
| qx | Probability of dying between age x and x + n |
| lx | Survivors at exact age x (from an initial cohort, often 100,000) |
| dx | Deaths between x and x + n: dx = lx − lx+n |
| Lx | Person-years lived between x and x + n (approx. n × (lx + lx+n) / 2) |
| Tx | Person-years left to live from age x: sum of all L from x to the end |
| ex | Life expectancy at age x: **ex = Tx / lx** |

Age-specific death rates (mx) are converted into probabilities (qx) and from there on it is all arithmetic. For the last, open-ended age group (for example, 85 and over), years lived are estimated as lx / mx.

### Worked example (invented, simplified)

A fictitious cohort of **1,000 births** moves through 20-year age groups. Survivors are: 1,000 at birth, 980 at 20, 950 at 40, 850 at 60 and 500 at 80. We assume that those who reach 80 live, on average, 8 more years.

| Age | lx | Lx (person-years) | Calculation |
|---|---|---|---|
| 0-19 | 1,000 | 19,800 | 20 × (1,000 + 980) / 2 |
| 20-39 | 980 | 19,300 | 20 × (980 + 950) / 2 |
| 40-59 | 950 | 18,000 | 20 × (950 + 850) / 2 |
| 60-79 | 850 | 13,500 | 20 × (850 + 500) / 2 |
| 80 and over | 500 | 4,000 | 500 × 8 |

Step by step:

1. **T0** = 19,800 + 19,300 + 18,000 + 13,500 + 4,000 = **74,600** person-years.
2. **e0** = 74,600 / 1,000 = **74.6 years**.
3. **T60** = 13,500 + 4,000 = 17,500; **e60** = 17,500 / 850 = **20.6 years**. In other words, someone who reaches 60 will on average live to **80.6**, beyond life expectancy at birth.
4. **e80** = 4,000 / 500 = **8 years**.

Step 3 shows a key property: **the expected average age at death rises the longer one survives**, because those who reach a given age have already "got past" the risks of earlier ages.

## How to interpret it

| Situation | What it means |
|---|---|
| e0 rises from one year to the next | Mortality has fallen at one age (or several) |
| e0 falls sharply | There has been [excess mortality](../exceso-de-mortalidad/) (epidemic, war, heatwave) |
| e0 falls but e65 holds steady | Mortality has risen among young people or children |
| Large gaps between neighbourhoods or social groups | [Social inequalities in health](../../prevencion-y-salud-publica/desigualdades-sociales-en-salud/) |
| High e0 but low healthy life expectancy | People live long, but with years of illness or disability |

### Current figures

- **Spain:** life expectancy at birth was **84.01 years in 2024**, an all-time high: **81.38 for men and 86.53 for women** (INE, press release of November 2025). Provisional data for 2025 put it at 84.05 years. In 2020, because of [COVID-19](../../enfermedades/covid-19/), it fell by more than a year, and it recovered in the following years.
- **United Kingdom:** 79.1 years for males and 83.0 for females in 2022-2024 (ONS, December 2025).
- **World:** according to the WHO (*World Health Statistics* 2024 and 2025), global life expectancy fell by 1.8 years between 2019 and 2021, to **71.4 years**, the largest drop since the Second World War. The GBD 2023 study (*Lancet*, 2025) estimates that in 2023 it returned to pre-pandemic levels: **76.3 years for females and 71.5 for males**, with around 83 years in high-income regions compared with about 62 in sub-Saharan Africa.

**Important**: figures from different sources do not always agree (the WHO and GBD, for example, use different methods and data). Always quote the source, the reference year and whether the data are provisional.

## Related indicators

- **Healthy life expectancy (HALE) and disability-free life years:** subtract from life expectancy the years lived in poor health. They are closely related to [disability-adjusted life years (DALYs)](../anos-de-vida-ajustados-por-discapacidad/), which the [Global Burden of Disease study](../../guias-y-recursos/carga-mundial-de-enfermedad/) uses to compare diseases.
- **Potential years of life lost (PYLL):** add up, for each person who died before a reference age, the years they had left to reach it. They give more weight to deaths at young ages (road traffic injuries, suicide).
- **Age-specific death rates:** the raw material of the life table; they come from [mortality registers](../../vigilancia-y-control/registros-de-cancer-y-de-mortalidad/) and population figures.
- **Epidemiological transition:** the long-term rise in life expectancy is the footprint of the [epidemiological and demographic transition](../transicion-epidemiologica-y-demografica/), with falling child mortality from infections and the shift towards chronic diseases.

## Common interpretation mistakes

1. **"A child born today will live to 84."** Not necessarily. Period life expectancy assumes that today's mortality will not change. If it keeps falling, the generation born today will live longer; if a pandemic strikes, less. It is a **snapshot of current mortality**, not a forecast.
2. **"In the Middle Ages people died at 35."** False. Low life expectancy at birth was mainly due to **very high child mortality**. Those who survived childhood had a good chance of reaching 50 or 60. In Spain, at the beginning of the 20th century, life expectancy at birth was below 40, largely because of deaths among children under five.
3. **Blaming a single cause for changes.** A fall in life expectancy can have many causes at once; **decomposition** methods (such as Arriaga's) show which ages and causes explain it.
4. **Comparing small groups without a confidence interval.** In small towns or neighbourhoods, a handful of deaths changes the result a lot; the figure needs its [confidence interval](../intervalos-de-confianza-y-valor-p/).
5. **Forgetting the social gradient.** The national average hides gaps of several years between income groups, educational levels or neighbourhoods of the same city, which reflect the [determinants of health](../determinantes-de-la-salud/).

## A real example: COVID-19 in the life tables

The pandemic showed how sensitive this indicator is. The WHO calculated that between 2019 and 2021 COVID-19 wiped out a decade of progress in global life expectancy. In Spain, the INE recorded a fall of more than one year in 2020, sharper in the regions with the most deaths during the first wave. Its recovery in 2021-2024 confirms that this was a **period effect**: the tables reflected the extraordinary mortality of that year, not a permanent decline in health. The charts of [Hans Rosling](../../personajes/hans-rosling/) and the data from [Our World in Data](https://ourworldindata.org/life-expectancy) are very useful to tell the story visually (see also [open health data sources](../../guias-y-recursos/fuentes-de-datos-abiertos-de-salud/)).

## Typical exam questions

**1. A country's life expectancy at birth is 70 years and life expectancy at 60 is 20 years. Is that a contradiction?**
No. Someone who reaches 60 has survived the risks of childhood and youth; their expected average age at death (80) is higher than life expectancy at birth.

**2. Why can life expectancy be used to compare countries with different age structures without standardising?**
Because it is built from age-specific rates applied to a common fictitious cohort; the weight of each age does not depend on how many people of that age live in the real population.

**3. A newspaper says: "Life expectancy falls: Spaniards will live shorter lives." What would you point out?**
That period life expectancy describes the mortality of a specific year and does not predict anyone's lifespan; a one-off fall (as in 2020) can reverse as soon as the cause of the excess deaths stops.

## Sources

1. Instituto Nacional de Estadística (INE). [Vital Statistics and Basic Demographic Indicators. 2024, final data](https://www.ine.es/dyngs/Prensa/MNP2024.htm). Press release, 19 November 2025.
2. World Health Organization. [World health statistics 2025: monitoring health for the SDGs](https://www.who.int/publications/i/item/9789240110496). Geneva: WHO; 2025.
3. World Health Organization. [COVID-19 eliminated a decade of progress in global level of life expectancy](https://www.who.int/news/item/24-05-2024-covid-19-eliminated-a-decade-of-progress-in-global-level-of-life-expectancy). News release, 24 May 2024.
4. GBD 2023 Demographics Collaborators. Global age-sex-specific all-cause mortality and life expectancy estimates for 204 countries and territories and 660 subnational locations, 1950–2023. *Lancet*. 2025;406. doi:10.1016/S0140-6736(25)01330-3.
5. Office for National Statistics (ONS). National life tables – life expectancy in the UK: 2022 to 2024. London: ONS; December 2025.
6. Celentano DD, Szklo M, Farag Y. *Gordis Epidemiology*. 7th ed. Philadelphia: Elsevier; 2024.
7. Porta M, ed. *A Dictionary of Epidemiology*. 6th ed. New York: Oxford University Press; 2014.

*Sources reviewed and updated in December 2026.*
