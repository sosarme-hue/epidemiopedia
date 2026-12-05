---
title: Global Burden of Disease (GBD)
desc: The IHME's Global Burden of Disease study: what it measures (deaths, DALYs, YLLs, YLDs, risk factors), how it is done, what the GBD 2021 and GBD 2023 rounds published in The Lancet show, how to explore the data with GBD Compare, and the criticisms and limitations worth knowing.
img: guias--carga-mundial-de-enfermedad
img_alt: World map of disease burden from cancers, 2019
img_pie: The GBD study estimates how much health is lost to each disease and risk factor worldwide.
health: si
grupo: Agencies and data
rel: conceptos-y-metodos/anos-de-vida-ajustados-por-discapacidad, conceptos-y-metodos/transicion-epidemiologica-y-demografica, conceptos-y-metodos/riesgo-atribuible-y-fraccion-atribuible, prevencion-y-salud-publica/salud-global, guias-y-recursos/fuentes-de-datos-abiertos-de-salud
---
**In brief**

- **What it is:** The **Global Burden of Disease** (GBD) study is the largest systematic effort to estimate how much health is lost worldwide to each disease, injury and risk factor, by country, age, sex and year since 1990. It is coordinated by the **Institute for Health Metrics and Evaluation** (IHME) at the University of Washington in Seattle, with a network of thousands of collaborators.
- **Current round:** **GBD 2023**, published in *The Lancet* in October 2025: **375 diseases and injuries, 88 risk factors, 204 countries and territories** and 660 subnational locations, from 1990 to 2023.
- **What it measures:** Deaths, life expectancy, years of life lost (YLLs), years lived with disability (YLDs) and their sum, **disability-adjusted life years (DALYs)**, as well as the burden attributable to each risk factor.
- **Limitations:** They are **modelled estimates**, with uncertainty intervals, which in data-poor countries depend heavily on assumptions; they may differ from WHO or national figures.

## What it is and where it comes from

The GBD began in the early 1990s, when the World Bank asked **Christopher Murray** and **Alan Lopez** to quantify the weight of diseases for its *World Development Report 1993: Investing in Health*. To compare on a single scale a child's death from diarrhoea with years of depression or blindness, they devised a new metric: [disability-adjusted life years](../../conceptos-y-metodos/anos-de-vida-ajustados-por-discapacidad/) (DALYs). The result, published in 1996 as *The Global Burden of Disease*, showed something mortality alone concealed: the huge weight of mental, musculoskeletal and sensory disorders.

In 2007, with funding from the Bill & Melinda Gates Foundation, the **IHME** was established, and since GBD 2010 (*The Lancet*, December 2012) it has updated the study regularly. Each new round **recalculates the whole series from 1990** with new data and methods, so figures from different rounds should not be mixed.

## What it contains

| Measure | Definition | Example of use |
|---|---|---|
| Deaths and mortality rates | By cause, age, sex, country and year | Leading causes of death in Spain or the UK |
| YLLs (years of life lost) | Deaths × remaining life expectancy at that age according to a reference life table | Weight of premature deaths |
| YLDs (years lived with disability) | Prevalence × disability weight of each sequela | Burden of low back pain or depression |
| DALYs | YLLs + YLDs | Comparing fatal and disabling diseases |
| Risk-attributable burden | Share of DALYs that would disappear if exposure were at the theoretical minimum | How much burden is due to hypertension or tobacco |
| Healthy life expectancy | Expected years in good health | Comparing countries beyond [life expectancy](../../conceptos-y-metodos/esperanza-de-vida/) |

**Example (invented):** in one country, a disease causes 1,000 deaths at an average age at which remaining life expectancy is 30 years (30,000 YLLs) and leaves 20,000 people living with sequelae with a weight of 0.1 (2,000 YLDs). Its burden is **32,000 DALYs**: 94% is due to premature mortality.

The risk-attributable burden uses the **comparative risk assessment** method, which combines the prevalence of exposure with relative risks from the literature to calculate a population [attributable fraction](../../conceptos-y-metodos/riesgo-atribuible-y-fraccion-atribuible/).

## What recent rounds show

**GBD 2021** (a series of papers in *The Lancet*, 2024) quantified the impact of [COVID-19](../../enfermedades/covid-19/): global life expectancy fell between 2019 and 2021, for the first time in decades, before recovering.

**GBD 2023** (*The Lancet*, October 2025) provides the most recent data:

- Global DALYs rose from 2.64 billion in 2010 to **2.80 billion in 2023**, because of population growth and ageing, but the **age-standardised rate fell by 12.6%** (see [standardisation of rates](../../conceptos-y-metodos/estandarizacion-de-tasas/)).
- Communicable, maternal, neonatal and nutritional diseases fell from 874 to 681 million DALYs; **non-communicable diseases rose to 1.80 billion**, led by [ischaemic heart disease](../../enfermedades/cardiopatia-isquemica/), [stroke](../../enfermedades/ictus/) and diabetes. This is the [epidemiological transition](../../conceptos-y-metodos/transicion-epidemiologica-y-demografica/) in figures.
- Almost **half of all DALYs** are attributable to the 88 risk factors analysed. The top five: **high systolic blood pressure**, particulate matter pollution ([air pollution](../../enfermedades/contaminacion-del-aire/)), high fasting plasma glucose, [smoking](../../enfermedades/tabaquismo/) and low birthweight with short gestation.
- Only **metabolic** risks (blood pressure, glucose, body mass index, cholesterol, kidney function) increased their attributable burden between 2010 and 2023, by 30.7%.
- The authors warn that cuts to development assistance for health could reverse gains in low-income countries.

**Important:** "the burden increased" and "the rate fell" can both be true. Absolute numbers are for planning resources; age-standardised rates tell you whether each person's health is improving.

## How to use it

1. **GBD Compare** (vizhub.healthdata.org/gbd-compare): interactive visualisations by cause, risk, country and year. Ideal for teaching and for a quick overview.
2. **GBD Results Tool**: download tables with estimates and **95% uncertainty intervals**. Free for non-commercial use after registration.
3. **GHDx** (Global Health Data Exchange): a catalogue of the data sources feeding the model, useful for finding where a figure comes from.
4. **Topic papers**: besides the flagship papers, there are analyses by disease (cancer, mental health, kidney disease) and by country, including several on Spain and the UK.
5. **When citing**: state the round (GBD 2021 or GBD 2023), the year of the data, the metric and the uncertainty interval.

## Criticisms and limitations

- **Models where data are lacking.** Many low-income countries have few cause-of-death registration data; estimates depend on models (CODEm, DisMod-MR) and assumptions. The uncertainty interval reflects this, but is often not quoted.
- **Differences from other sources.** The WHO publishes its own *Global Health Estimates*, which do not always agree with the GBD; national statistics (INE in Spain, ONS in the UK, registries) may differ. None is "the true one": they measure with different methods.
- **Disability weights.** They are derived from general population surveys and have been questioned by disability groups.
- **Institutional concentration.** That a single institution, heavily funded by a private foundation, produces the reference figures has prompted debate on transparency and governance, although the code and much of the input data are public.
- **Correlation is not causation.** The burden attributed to a factor is based on relative risks from observational studies and assumes the relationship is causal ([correlation is not causation](../../conceptos-y-metodos/correlacion-no-es-causalidad/)).

## Official links

- IHME and GBD: [healthdata.org](https://www.healthdata.org/)
- GBD Compare: [vizhub.healthdata.org/gbd-compare](https://vizhub.healthdata.org/gbd-compare/)
- GBD series in *The Lancet*: [thelancet.com/gbd](https://www.thelancet.com/gbd)

## Sources

1. GBD 2023 Disease and Injury and Risk Factor Collaborators. Burden of 375 diseases and injuries, risk-attributable burden of 88 risk factors, and healthy life expectancy in 204 countries and territories, including 660 subnational locations, 1990–2023: a systematic analysis for the Global Burden of Disease Study 2023. *Lancet*. 2025;406(10513):1873-922.
2. GBD 2023 Causes of Death Collaborators. Global burden of death from 1990 to 2023: a systematic analysis for the Global Burden of Disease Study 2023. *Lancet*. 2025.
3. GBD 2021 Diseases and Injuries Collaborators. Global incidence, prevalence, years lived with disability (YLDs), disability-adjusted life-years (DALYs), and healthy life expectancy (HALE) for 371 diseases and injuries in 204 countries and territories and 811 subnational locations, 1990–2021. *Lancet*. 2024;403:2133-61.
4. GBD 2021 Risk Factors Collaborators. Global burden and strength of evidence for 88 risk factors in 204 countries and 811 subnational locations, 1990–2021. *Lancet*. 2024;403:2162-203.
5. World Bank. *World Development Report 1993: Investing in Health*. New York: Oxford University Press; 1993.
6. Murray CJL, Lopez AD, eds. *The Global Burden of Disease*. Cambridge (MA): Harvard School of Public Health; 1996.
7. World Health Organization. *Global Health Estimates 2021: deaths and DALYs by cause, age, sex, by country and by region, 2000–2021*. Geneva: WHO; 2024.

*Sources reviewed in December 2026.*
