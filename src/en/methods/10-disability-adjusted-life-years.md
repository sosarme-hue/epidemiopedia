---
title: Disability-adjusted life years (DALYs)
desc: The DALY combines in a single figure the years of life lost to premature death and the years lived in poor health. Formulas (DALY = YLL + YLD), a worked example, what the GBD 2023 study shows, how DALYs differ from QALYs, and the main criticisms.
img: concep-anos-de-vida-ajustados-por-
img_alt: World map of the leading causes of DALYs by location
img_pie: DALYs measure, in years, the health a population loses to disease, injury or premature death.
health: si
grupo: Measuring disease
rel: guias-y-recursos/carga-mundial-de-enfermedad, conceptos-y-metodos/esperanza-de-vida, conceptos-y-metodos/incidencia-y-prevalencia, conceptos-y-metodos/riesgo-atribuible-y-fraccion-atribuible, prevencion-y-salud-publica/salud-global
---
**In brief**

- **What it measures:** The **burden of disease**: how many years of healthy life a population loses through premature death and through living with disease or disability. One DALY is **one lost year of healthy life**.
- **How it is calculated:** **DALY = YLL + YLD**. YLL (years of life lost) = deaths × standard life expectancy at the age of death; YLD (years lived with disability) = prevalent cases × disability weight.
- **How to interpret it:** It allows diseases that kill (heart attack, injuries) to be compared with others that rarely kill but cause much disability (depression, low back pain), and helps set priorities.
- **Common mistakes:** Reading it as an exact measure (it is an estimate with considerable uncertainty), confusing it with the QALYs used in economic evaluation, or comparing absolute figures between countries of different size and age.

## What it is

For centuries, population health was measured almost entirely by **mortality**. But mortality does not see [depression](../../enfermedades/depresion-y-salud-mental/), osteoarthritis, low back pain, hearing loss or migraine, which kill few people and take away much quality of life. Nor does it distinguish between dying at 30 and dying at 90.

The **disability-adjusted life year** (**DALY**) solves both problems: it adds premature death and ill health in the same unit, **years of healthy life lost**. It was developed by Christopher Murray and Alan Lopez for the first **Global Burden of Disease** (GBD) study, commissioned by the World Bank and published in its *World Development Report 1993: Investing in Health*. Today it is calculated by the GBD study, coordinated by the Institute for Health Metrics and Evaluation (IHME) at the University of Washington (see [global burden of disease](../../guias-y-recursos/carga-mundial-de-enfermedad/)), and by WHO in its Global Health Estimates.

## The formulas

**DALY = YLL + YLD**

| Component | Formula (plain text) | What it captures |
|---|---|---|
| **YLL** (years of life lost) | number of deaths × standard remaining life expectancy at the age of each death | Premature death |
| **YLD** (years lived with disability) | prevalent cases × disability weight (× time, usually 1 year) | Non-fatal ill health |
| **Disability weight** | Value between 0 (full health) and 1 (equivalent to death) | The severity of each health state |

Important details:

- The **standard life expectancy** is not the country's own but a common **reference life table**, built from the lowest mortality rates observed in the world. A death at a given age therefore "weighs" the same in Norway as in Chad.
- GBD **disability weights** come from large population surveys in several countries in which respondents compare descriptions of health states (Salomon et al., 2015). Severe depression, for example, has a much higher weight than mild anaemia.
- Since GBD 2010, YLDs have been calculated from **prevalence** (not incidence), and the **age weighting** (which valued years of young adulthood more) and the 3% annual **discounting** used in early versions were dropped.
- When someone has several diseases at once, GBD corrects for **comorbidity** so that no one accumulates more than total disability.

## Step-by-step worked example (invented example)

In a district, over one year:

- **Road traffic injuries:** 10 people die at an average age of 30. Assume that standard life expectancy at 30 is 58 more years. In addition, 40 people live with spinal cord injury, with a disability weight of 0.3 (value invented for the example).
- **Depression:** 2,000 people live with moderate depression, disability weight 0.4 (invented value); nobody dies of it during the year.

**Road traffic injuries**

- YLL = 10 × 58 = **580**
- YLD = 40 × 0.3 = **12**
- DALYs = 580 + 12 = **592**

**Depression**

- YLL = **0**
- YLD = 2,000 × 0.4 = **800**
- DALYs = **800**

Interpretation of the example: although depression causes no deaths this year, in this district it produces **more burden of disease** than [road traffic injuries](../../enfermedades/lesiones-por-trafico/). Looking only at deaths, depression would be invisible. To compare with another district, express it as a **rate per 100,000 population** and, if ages differ, [age-standardise](../estandarizacion-de-tasas/) it.

## What the GBD 2023 study shows

**GBD 2023**, published in *The Lancet* in October 2025, estimates 375 diseases and injuries and 88 risk factors in 204 countries and territories. Some key figures:

| Indicator | Value |
|---|---|
| Total global DALYs, 2010 | 2.64 billion |
| Total global DALYs, 2023 | **2.80 billion** |
| Change in age-standardised DALY rate, 2010-2023 | **−12.6%** |
| DALYs from non-communicable diseases, 2010 → 2023 | 1.45 → **1.80 billion** |
| DALYs attributable to the 88 risk factors, 2023 | Nearly **50%** (1.27 billion) |

The correct reading: there is **more total burden** because the population is growing and ageing, but **risk at each age is falling**. The burden is shifting from infections and maternal and neonatal disorders to chronic diseases, in the midst of the [epidemiological transition](../transicion-epidemiologica-y-demografica/). The study itself warns that cuts in international development assistance for health could reverse some of these gains.

In GBD 2021 (*Lancet*, 2024), the four leading causes of DALYs worldwide in 2021 were [COVID-19](../../enfermedades/covid-19/) (212 million), ischaemic heart disease (188 million), neonatal disorders (186 million) and stroke (160 million). In high-income countries such as Spain or the UK, musculoskeletal and mental disorders, [cancer](../../enfermedades/cancer/), [cardiovascular disease](../../enfermedades/enfermedad-cardiovascular/), [diabetes](../../enfermedades/diabetes-tipo-2/) and [dementia](../../enfermedades/demencia/) weigh heavily. IHME's online GBD Compare tool lets you look up each country's figures, and WHO publishes its own in its Global Health Estimates.

### Burden attributable to risk factors

By combining DALYs with the [attributable fraction](../riesgo-atribuible-y-fraccion-atribuible/) of each exposure, GBD estimates how much burden would be avoided if a risk factor disappeared. This is how high blood pressure, [tobacco](../../enfermedades/tabaquismo/), [air pollution](../../enfermedades/contaminacion-del-aire/), high blood glucose, [obesity](../../enfermedades/obesidad/) and [alcohol](../../enfermedades/alcohol/) are ranked. It underpins many decisions in [global health](../../prevencion-y-salud-publica/salud-global/).

## DALYs, QALYs and healthy life expectancy

| Measure | What it counts | What it is used for |
|---|---|---|
| **DALY** | Years of **healthy life lost** (more is worse) | Burden of disease in populations; public health priorities |
| **QALY** (quality-adjusted life year) | Years of life **gained**, weighted by quality (more is better) | Economic evaluation of interventions (cost per QALY, for example at NICE) |
| **YLL** alone | Years lost to premature death | When only mortality data are available |
| **Healthy life expectancy** (HALE) | Years a person can expect to live in good health | Comparing countries; complements [life expectancy](../esperanza-de-vida/) |

DALYs and QALYs are cousins, but not interchangeable: QALY weights come from other instruments (EQ-5D, for example) and serve different purposes.

## How to interpret it

| Result | Reading |
|---|---|
| A disease with many YLL and few YLD | Kills at relatively young ages (injuries, childhood infections, overdoses) |
| Many YLD and few YLL | Disables without killing (depression, low back pain, migraine, hearing loss) |
| Total DALYs rising and standardised rate falling | Population growth and ageing, with lower risk at each age |
| Wide uncertainty interval | Few direct data: the figure depends heavily on models |

## Common mistakes and criticisms

- **Treating it as an exact measure.** For many countries and diseases there are no direct data: GBD models, and its figures carry 95% **uncertainty intervals** that should be quoted.
- **Confusing DALYs with QALYs**, or with the economic cost of disease.
- **Comparing absolute numbers** between countries of different size and age: use standardised rates.
- **Comparing different GBD rounds** without care: each round recalculates the entire historical series with new data and methods. Compare within the same round.
- **Ethical criticism:** assigning a disability a weight close to death can be read as implying that the lives of disabled people are worth less. GBD replies that the weight measures **loss of health**, not the value of the person, but the debate remains open.
- **Equity criticism:** the DALY adds up years regardless of who loses them; two populations with the same burden may have very different [social inequalities](../../prevencion-y-salud-publica/desigualdades-sociales-en-salud/).

**Important:** a disease with a high burden does not automatically deserve more spending; whether effective interventions exist, and at what cost, also matters.

## Typical exam questions

**1. What two components make up the DALY?**
Years of life lost to premature death (YLL) and years lived with disability (YLD).

**2. A disease causes 1,000 prevalent cases with a disability weight of 0.2 and no deaths. How many DALYs does it produce in a year?**
1,000 × 0.2 = 200 DALYs, all of them YLD.

**3. Why did total global DALYs rise between 2010 and 2023 while the age-standardised rate fell?**
Because of population growth and ageing: there are more people, and more older people, even though the risk at each age is lower.

## Sources

1. GBD 2023 Disease and Injury and Risk Factor Collaborators. Burden of 375 diseases and injuries, risk-attributable burden of 88 risk factors, and healthy life expectancy in 204 countries and territories, 1990–2023. *Lancet*. 2025;406(10513).
2. GBD 2023 Causes of Death Collaborators. Global burden of 292 causes of death in 204 countries and territories, 1990–2023. *Lancet*. 2025;406(10513).
3. GBD 2021 Diseases and Injuries Collaborators. Global incidence, prevalence, years lived with disability (YLDs), disability-adjusted life-years (DALYs), and healthy life expectancy (HALE) for 371 diseases and injuries in 204 countries and territories and 811 subnational locations, 1990–2021. *Lancet*. 2024;403(10440):2133-2161.
4. Murray CJL, Lopez AD, eds. *The Global Burden of Disease*. Cambridge (MA): Harvard School of Public Health, World Bank and WHO; 1996.
5. World Bank. *World Development Report 1993: Investing in Health*. New York: Oxford University Press; 1993.
6. Salomon JA, Haagsma JA, Davis A, et al. Disability weights for the Global Burden of Disease 2013 study. *Lancet Glob Health*. 2015;3(11):e712-e723.
7. World Health Organization. [World health statistics 2025: monitoring health for the SDGs](https://www.who.int/data/gho/publications/world-health-statistics). Geneva: WHO; 2025.
8. Institute for Health Metrics and Evaluation. [GBD Compare](https://vizhub.healthdata.org/gbd-compare/). Seattle: IHME.
