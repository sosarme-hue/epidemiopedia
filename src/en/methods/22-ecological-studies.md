---
title: Ecological studies
desc: In an ecological study the unit of analysis is not the person but the group: countries, regions, neighbourhoods or years. They are quick and cheap, and very useful for population-level effects, but they hide the trap of the ecological fallacy. Formulas, a worked example and common pitfalls.
img: concep-estudios-ecologicos
img_alt: World map of confirmed outbreak cases by country
img_pie: Ecological studies compare rates in population groups, not data on individual people.
health: si
grupo: Study designs
rel: conceptos-y-metodos/correlacion-no-es-causalidad, conceptos-y-metodos/estudios-transversales, conceptos-y-metodos/confusion-y-modificacion-del-efecto, prevencion-y-salud-publica/paradoja-de-la-prevencion-de-rose, guias-y-recursos/fuentes-de-datos-abiertos-de-salud
---
**In brief**

- **What it measures:** The relationship between the frequency of an exposure and that of a disease **in population groups** (countries, regions, municipalities, time periods), using aggregate data: percentages, means and rates.
- **How it is calculated:** With **correlation** coefficients (Pearson's or Spearman's r), **ecological regression** (slope) or rate ratios between groups or periods.
- **How it is interpreted:** It describes differences **between populations** and the effect of policies or environments, and generates hypotheses. It allows no conclusions about the **individuals** who make up those groups.
- **Common mistakes:** The **ecological fallacy** (attributing to individuals what is seen in groups), confounding by unmeasured group-level variables and spurious correlations between time trends.

## What an ecological study is

An **ecological study** (also called a "correlational" or "aggregate-data" study) is an **observational** design in which the **unit of observation is a group**, not an individual. For each group we know, for example, the percentage of smokers and the lung cancer death rate, but **we do not know whether those who die are the ones who smoke**.

"Ecological" has nothing to do with the environment; it refers to studying populations as wholes, as ecology does with species. The exposure can be of three kinds:

| Type of variable | What it is | Example |
|---|---|---|
| **Aggregate** | Summary of individual data | % of smokers, mean income, vaccination coverage |
| **Environmental** | Physical feature of the place, which has an individual equivalent but is not measured in each person | PM2.5 in the air, fluoride in water, hours of sunshine |
| **Global or contextual** | Property of the group with no individual equivalent | A smoke-free law, population density, the type of health system |

**Global** variables are the main justification for the design: the effect of a law or a tax **only exists at population level**.

## Types of ecological study

- **Multiple-group comparison**: several countries or regions in the same period (for example, mean salt intake and stroke mortality across countries).
- **Time-trend studies**: one area over time (for example, heart attack admissions before and after Spain's smoke-free laws of 2006 and 2011, or the 2007 smoke-free legislation in England). The strongest version is the **interrupted time series**, which models the previous trend and looks for a change in level or slope.
- **Mixed designs**: several groups over time, allowing comparison of areas that adopted a policy with others that did not.

**Geographical analyses** of mortality by municipality or small area, mortality atlases and many [global burden of disease](../../guias-y-recursos/carga-mundial-de-enfermedad/) analyses, which work with aggregate country data, are also ecological studies.

## What it is used for

1. **Generating hypotheses cheaply and quickly** with existing data: national mortality registers, surveys, air quality data (see [open health data sources](../../guias-y-recursos/fuentes-de-datos-abiertos-de-salud/)).
2. **Studying exposures that are hard to measure in each person**, such as [air pollution](../../enfermedades/contaminacion-del-aire/) or climate.
3. **Evaluating policies and structural determinants**: sugar-sweetened drinks taxes (such as the UK Soft Drinks Industry Levy), traffic laws, [health in all policies](../../prevencion-y-salud-publica/salud-en-todas-las-politicas/).
4. **Studying differences between populations**, which according to Geoffrey Rose may have different causes from differences between individuals. The question "why does this population have more hypertension than that one?" is ecological by nature (see [Rose's prevention paradox](../../prevencion-y-salud-publica/paradoja-de-la-prevencion-de-rose/) and [Geoffrey Rose](../../personajes/geoffrey-rose/)).

## How it is calculated

### Ecological correlation and regression

For *n* groups, with mean exposure *x* and rate *y*:

- Regression slope: `b = Σ[(x − x̄)(y − ȳ)] / Σ(x − x̄)²`
- Pearson correlation: `r = Σ[(x − x̄)(y − ȳ)] / √[Σ(x − x̄)² × Σ(y − ȳ)²]`

r ranges from −1 to +1 and measures **how closely the points line up**, not the size of the effect. The slope tells you how much the rate changes per unit of exposure.

### Worked example (example, invented data)

Four districts, with the percentage of the population living near a busy road (*x*) and the rate of childhood asthma admissions per 10,000 children (*y*):

| District | x (%) | y (per 10,000) | x − x̄ | y − ȳ |
|---|---|---|---|---|
| A | 10 | 15 | −15 | −15 |
| B | 20 | 25 | −5 | −5 |
| C | 30 | 30 | 5 | 0 |
| D | 40 | 50 | 15 | 20 |

1. Means: x̄ = 25; ȳ = 30.
2. Σ(x − x̄)(y − ȳ) = 225 + 25 + 0 + 300 = 550.
3. Σ(x − x̄)² = 225 + 25 + 25 + 225 = 500.
4. Σ(y − ȳ)² = 225 + 25 + 0 + 400 = 650.
5. b = 550 / 500 = **1.1**: for every extra percentage point of exposed population, the rate rises by 1.1 admissions per 10,000.
6. r = 550 / √(500 × 650) = 550 / 570.1 = **0.96**.

A correlation of 0.96 looks overwhelming, but with only four points it is very unstable and **says nothing about which children are admitted**. The districts with more traffic may also be the most urban, with better hospital access or more deprivation: confounding at group level.

## The ecological fallacy

**Important**: the **ecological fallacy** is assuming that an association between groups holds for individuals. The sociologist William S. Robinson described it in 1950: across US states, the proportion of foreign-born residents correlated **negatively** with illiteracy, whereas at individual level immigrants were **more** likely to be illiterate. The explanation: immigrants tended to settle in states with better schools.

### Example of the fallacy (example, invented data)

| City | Population | % exposed | Risk in exposed | Risk in unexposed | Overall rate |
|---|---|---|---|---|---|
| North | 1,000 | 80% | 5% | 5% | 5% |
| South | 1,000 | 20% | 1% | 1% | 1% |

In the ecological analysis, the city with four times as many exposed people has five times as much disease: it looks like a very strong association. But within each city, risk is **the same** in exposed and unexposed people (individual relative risk = 1). Something about the North city (water, pollution, deprivation) explains the difference. [Confounding](../confusion-y-modificacion-del-efecto/) operates here at group level and cannot be corrected without individual data.

The opposite is also an error (the **atomistic** or individualistic fallacy): assuming that what holds for individuals explains differences between populations.

## Historical and real examples

- **Émile Durkheim (1897)** compared [suicide](../../enfermedades/suicidio/) rates between Protestant and Catholic regions of Europe: a classic ecological analysis, debated precisely because of its risk of fallacy.
- **John Snow (1854-1855)** compared cholera mortality in London districts supplied by two water companies; his key step was to go down to the level of each household, which turned the comparison into a natural experiment (see [John Snow](../../personajes/john-snow/) and [the Broad Street cholera outbreak](../../brotes-y-pandemias/el-colera-de-broad-street-1854/)).
- **Armstrong and Doll (1975)** correlated the diet of 32 countries with their [cancer](../../enfermedades/cancer/) rates: dietary fat was strongly associated with breast cancer. Later cohort studies found much weaker or inconsistent individual associations.
- **Chocolate and Nobel prizes.** In 2012 Messerli published in the *NEJM*, half in jest, a correlation of 0.79 between each country's per-capita chocolate consumption and its Nobel laureates per head. It is the favourite teaching example that [correlation is not causation](../correlacion-no-es-causalidad/): national wealth explains both.

## Advantages and limitations

| Advantages | Limitations |
|---|---|
| Quick and cheap, using existing data | Ecological fallacy |
| Allow study of environmental exposures and policies | Confounding by group-level variables that are hard to measure |
| Wide variation in exposure between countries | Uneven data quality between areas (cause-of-death coding, registers) |
| Useful for contextual effects | Temporal ambiguity and migration between groups |
| Good for surveillance and planning | Collinearity: many group variables move together (income, education, urbanisation) |

To compare rates between areas with different age structures, rates must first be [standardised](../estandarizacion-de-tasas/); comparing crude rates of an older and a younger region is a classic source of error.

## Relationship with other designs

The ecological study sits at the base of the [evidence hierarchy](../piramide-de-la-evidencia-y-grade/) for questions about individuals, but it can be the **right** design when the question is about populations. If individual survey data are available, it becomes a [cross-sectional study](../estudios-transversales/); **multilevel** analysis combines individual and group data and separates the effect of context from the effect of composition.

## Common mistakes, including in the media

- "**Countries that consume more X live longer, so X prolongs life**": ecological fallacy with confounding by income.
- **Correlations between trends**: two variables that both rise over time (mobile phone use and cases of almost anything) will always correlate.
- **Maps without intervals**: in small municipalities, a single case sends the rate soaring; that is why atlases use smoothing.
- **Forgetting age standardisation** when comparing areas.

## Typical exam questions

**1. What is the unit of analysis in an ecological study?** The population group (country, region, period), not the individual.

**2. A study finds that countries with higher salt intake have higher stroke mortality. Can we conclude that people who eat more salt have more strokes?** Not directly: that would be the ecological fallacy. It must be confirmed with individual-level studies (cohorts, trials).

**3. For what kind of question is an ecological study especially appropriate?** For evaluating exposures or interventions that act on the whole population, such as a law or a tax.

## Sources

1. Celentano DD, Szklo M, Farag YMK. *Gordis Epidemiology*. 7th ed. Philadelphia: Elsevier; 2024.
2. GBD 2021 Risk Factors Collaborators. Global burden and strength of evidence for 88 risk factors in 204 countries and 811 subnational locations, 1990-2021: a systematic analysis for the Global Burden of Disease Study 2021. *Lancet*. 2024;403(10440):2162-2203.
3. National Statistics Institute (INE). [Deaths by cause of death. Year 2024](https://www.ine.es/) (in Spanish). Madrid: INE; 2025.
4. Rothman KJ, Greenland S, Lash TL, et al. *Modern Epidemiology*. 4th ed. Philadelphia: Wolters Kluwer; 2021.
5. Robinson WS. Ecological correlations and the behavior of individuals. *Am Sociol Rev*. 1950;15(3):351-357.
6. Armstrong B, Doll R. Environmental factors and cancer incidence and mortality in different countries, with special reference to dietary practices. *Int J Cancer*. 1975;15(4):617-631.
7. Messerli FH. Chocolate consumption, cognitive function, and Nobel laureates. *N Engl J Med*. 2012;367(16):1562-1564.
8. Rose G. Sick individuals and sick populations. *Int J Epidemiol*. 1985;14(1):32-38.
