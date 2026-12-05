---
title: Open health data sources
desc: Where to find reliable, free health data (WHO, GBD, Our World in Data, ECDC, Eurostat, Spain's INE and Ministry of Health, the CNE, the ONS, CDC WONDER), what each source offers, how to use them without the typical errors of denominator, year and comparability, and what the European Health Data Space will change.
img: guias--fuentes-de-datos-abiertos-d
img_alt: Five-star open data scheme
img_pie: Open data allow anyone to check and analyse the health of the population.
health: si
grupo: Agencies and data
rel: guias-y-recursos/carga-mundial-de-enfermedad, guias-y-recursos/organizacion-mundial-de-la-salud, guias-y-recursos/ecdc, guias-y-recursos/centro-nacional-de-epidemiologia-y-renave, conceptos-y-metodos/estudios-ecologicos, personajes/hans-rosling
---
**In brief**

- **What it is:** Health datasets published by official bodies and academic institutions that anyone can consult, download and reuse, usually under a free, open licence.
- **What it is for:** Checking a figure in the press, preparing a lecture or a dissertation, describing the situation of a disease, comparing countries or regions and generating hypotheses.
- **How it works:** Each source has its own scope (global, European, national), frequency, definitions and time lag. Knowing which to use for each question is half the job.
- **Limitations:** They are almost always **aggregate data**: they describe populations but cannot show causes in individuals. Changes in definitions, coding or reference population can create trends that do not exist.

## What open health data are

Open data are published in a reusable format (a downloadable table, not just a chart), under a licence that allows reuse and with enough documentation to understand them. In science they are summarised by the **FAIR** principles (findable, accessible, interoperable and reusable), proposed in 2016. The idea is not new: [John Graunt](../../personajes/john-graunt/) analysed the London Bills of Mortality, published every week, in 1662, and [William Farr](../../personajes/william-farr/) turned the British General Register Office into an engine of public statistics. In our own time, [Hans Rosling](../../personajes/hans-rosling/) showed with Gapminder that well-presented open data change mistaken ideas about the world.

## The main sources

### Global

| Source | Who | What it offers |
|---|---|---|
| **Global Health Observatory** (GHO) and *World Health Statistics 2025* | [WHO](../organizacion-mundial-de-la-salud/) | Country indicators: mortality, vaccine coverage, diseases, Sustainable Development Goals |
| **GBD Results / GBD Compare** | IHME | Deaths, DALYs and risk factors for 375 causes, 1990-2023 (see [Global Burden of Disease](../carga-mundial-de-enfermedad/)) |
| **Our World in Data** | University of Oxford and Global Change Data Lab | Charts and downloadable data for hundreds of indicators, under a CC BY licence and with the original source of each series |
| **World Population Prospects 2024** | UN Population Division | Population by age and sex, fertility, life expectancy: the **denominators** |
| **Global Cancer Observatory** (GLOBOCAN 2022) | International Agency for Research on Cancer | Cancer incidence and mortality by country |
| **Human Mortality Database** | Academic consortium | Detailed life tables for countries with good registration |
| **UNAIDS** and **Gavi** | UN and public-private alliance | HIV and vaccine coverage in low-income countries |

### Europe

| Source | What it offers |
|---|---|
| The [ECDC](../ecdc/) **Surveillance Atlas** | Cases and rates of communicable diseases in the EU/EEA |
| **ERVISS** (ECDC and WHO Europe) | Influenza, COVID-19 and RSV week by week |
| **Eurostat** | Causes of death, the European Health Interview Survey (EHIS), health spending and resources |
| **EuroMOMO** | Weekly excess mortality in around twenty countries |

### Spain

| Source | What it offers |
|---|---|
| **INE** (National Statistics Institute) | Deaths by cause (2024 data published in 2025), births, population, life expectancy |
| **Ministry of Health Statistical Portal** | National Health Survey, hospital discharges (CMBD), primary care database (BDCAP), vaccine coverage |
| **CNE (ISCIII)** | Notifiable diseases, SiVIRA, MoMo (see [Spain's National Centre of Epidemiology and RENAVE](../centro-nacional-de-epidemiologia-y-renave/)) |
| **datos.gob.es** | The national open data catalogue, including data from the autonomous communities |
| **Cancer registries** | Incidence estimates from REDECAN (see [cancer and mortality registries](../../vigilancia-y-control/registros-de-cancer-y-de-mortalidad/)) |

### The UK and the US

In the UK, the **Office for National Statistics** (ONS) publishes mortality and life expectancy, and the **Fingertips** profiles of the Office for Health Improvement and Disparities bring together hundreds of indicators by area; the UKHSA data dashboard covers infectious diseases. In the United States, **CDC WONDER** and the data.cdc.gov portal provide mortality and surveillance data (see [CDC](../cdc/)).

## How to use them: a checklist

Before writing down a figure, check:

1. **Source and year of the data** (not of publication): "rate of X in 2024 according to the INE".
2. **Numerator and denominator.** Reported or estimated cases? Per 100,000 of which population? Mixing a numerator from one source with a denominator from another is a classic source of error (see [incidence and prevalence](../../conceptos-y-metodos/incidencia-y-prevalencia/)).
3. **Crude or standardised rate.** To compare areas with different age structures, use [standardised rates](../../conceptos-y-metodos/estandarizacion-de-tasas/) or the [standardised rates calculator](../../calculadoras/calculadora-de-tasas-estandarizadas/).
4. **Definitions and coding.** A change in ICD version, case definition or diagnostic test can create a jump in the series.
5. **Provisional or final data.** Figures for the latest year are revised.
6. **Small numbers.** In small areas or rare diseases a rate can double because of a single case; look at the [confidence intervals](../../conceptos-y-metodos/intervalos-de-confianza-y-valor-p/).
7. **Licence and citation.** Give the organisation, the table title, the year and the date accessed.

**Important:** comparing countries or regions with aggregate data is an [ecological study](../../conceptos-y-metodos/estudios-ecologicos/). That countries consuming more of a food have more cases of a disease does not prove that the food causes it in individuals: this is the **ecological fallacy**, and a reminder that [correlation is not causation](../../conceptos-y-metodos/correlacion-no-es-causalidad/).

**Example (invented):** a news story says one province has "twice as many cancer deaths" as another. Using the INE's open data you find that the first has twice as many people over 65; after age standardisation, the rates are almost identical. The difference was demographic, not a difference in risk.

## The European Health Data Space

**Regulation (EU) 2025/327**, published in March 2025, creates the **European Health Data Space** (EHDS). It entered into force on 26 March 2025 and will apply in stages: general obligations from 2027 and the **secondary use** of electronic health data (for research, public health and statistics) mostly from 2029. It sets up national health data access bodies that will grant permits to analyse pseudonymised data in secure environments. It does not turn medical records into open data, but it will make population studies that are very difficult today much easier. The UK, outside the EU, has its own approach through NHS trusted research environments. Using large databases, including with [artificial intelligence](../../novedades/inteligencia-artificial-en-epidemiologia/), calls for the same methodological caution.

## Common errors

- **Citing a chart without its original source** (from social media, for example) instead of the official table.
- **Comparing figures from different GBD rounds** or from different sources as if they were one series.
- **Confusing reported cases with true cases**, especially for [notifiable diseases](../../vigilancia-y-control/enfermedades-de-declaracion-obligatoria/).
- **Forgetting the [social inequalities in health](../../prevencion-y-salud-publica/desigualdades-sociales-en-salud/)** hidden in a national average: break down by sex, age, area and socioeconomic position when the source allows it.

## Official links

- WHO Global Health Observatory: [who.int/data/gho](https://www.who.int/data/gho)
- Our World in Data: [ourworldindata.org](https://ourworldindata.org/)
- Eurostat: [ec.europa.eu/eurostat](https://ec.europa.eu/eurostat)
- INE: [ine.es](https://www.ine.es/)
- ONS: [ons.gov.uk](https://www.ons.gov.uk/)

## Sources

1. World Health Organization. *World Health Statistics 2025: monitoring health for the SDGs*. Geneva: WHO; 2025.
2. United Nations, Department of Economic and Social Affairs, Population Division. *World Population Prospects 2024*. New York: United Nations; 2024.
3. Regulation (EU) 2025/327 of the European Parliament and of the Council of 11 February 2025 on the European Health Data Space. *OJ* L, 5 March 2025.
4. Instituto Nacional de Estadística. *Estadística de defunciones según la causa de muerte. Año 2024*. Madrid: INE; 2025.
5. GBD 2023 Disease and Injury and Risk Factor Collaborators. Burden of 375 diseases and injuries, risk-attributable burden of 88 risk factors, and healthy life expectancy in 204 countries and territories, 1990–2023. *Lancet*. 2025;406:1873-922.
6. Bray F, Laversanne M, Sung H, et al. Global cancer statistics 2022: GLOBOCAN estimates of incidence and mortality worldwide for 36 cancers in 185 countries. *CA Cancer J Clin*. 2024;74:229-63.
7. Wilkinson MD, Dumontier M, Aalbersberg IJ, et al. The FAIR Guiding Principles for scientific data management and stewardship. *Sci Data*. 2016;3:160018.

*Sources reviewed in December 2026.*
