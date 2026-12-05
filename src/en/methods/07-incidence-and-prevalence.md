---
title: Incidence and prevalence
desc: The two basic measures of disease frequency: incidence counts new cases (the risk of falling ill) and prevalence counts existing cases (the burden). Formulas, a worked example, the P ≈ I × D relationship and the most common mistakes.
img: concep-incidencia-y-prevalencia
img_alt: Chart of malaria incidence in Nigeria, 2000 to 2020
img_pie: The bathtub is a classic metaphor: the tap is incidence and the water in the bath is prevalence.
health: si
grupo: Measuring disease
rel: conceptos-y-metodos/tasas-de-mortalidad-y-letalidad, conceptos-y-metodos/estudios-transversales, conceptos-y-metodos/estudios-de-cohortes, conceptos-y-metodos/riesgo-relativo, conceptos-y-metodos/historia-natural-de-la-enfermedad
---
**In brief**

- **What it measures:** **Incidence** measures the **new cases** that arise over a period (how fast people fall ill); **prevalence** measures the **existing cases** at a point or over a period (how much disease there is).
- **How it is calculated:** Cumulative incidence = new cases / population at risk at the start; incidence rate = new cases / person-time at risk; prevalence = existing cases / total population.
- **How to interpret it:** Incidence is used to study causes and risks; prevalence to plan services. In a steady state, prevalence ≈ incidence × duration.
- **Common mistakes:** Giving an incidence without a time period, confusing the two measures, or assuming that rising prevalence always means the disease is getting worse.

## What they are

All epidemiology starts with counting. But counting cases is not enough: 100 cases of [tuberculosis](../../enfermedades/tuberculosis/) do not mean the same in a village of 2,000 people as in a city of 2 million. That is why frequency measures are always **a numerator (cases) over a denominator (population)** and, where relevant, **a time period**.

- **Incidence** answers: **how many healthy people fall ill** in a given time? It looks at the **flow** of new cases.
- **Prevalence** answers: **how many people have the disease** now? It looks at the **stock** of accumulated cases.

The classic metaphor is a **bathtub**: the tap is incidence (new cases flowing in), the water in the bath is prevalence and the plughole is the exits (cure or death). If the tap stays the same and the plughole is partly blocked (for example, because a treatment prevents death without curing), the bath fills up.

## The formulas

| Measure | Formula (plain text) | Units | Range |
|---|---|---|---|
| **Cumulative incidence** (risk, incidence proportion) | new cases in the period / people at risk at the start of the period | Proportion, always with its period ("5-year") | 0 to 1 |
| **Incidence rate** (incidence density) | new cases / total person-time at risk | Cases per person-year (or per 100,000 person-years) | 0 to infinity |
| **Point prevalence** | existing cases at a point in time / total population at that time | Proportion | 0 to 1 |
| **Period prevalence** | cases present at any time in the period / average population in the period | Proportion | 0 to 1 |
| **Attack rate** | cases / people exposed during an outbreak | Proportion (it is a cumulative incidence) | 0 to 1 |

Important details:

- The denominator of incidence is the **population at risk**: it excludes those who already have the disease and those who cannot get it (for example, women after hysterectomy for uterine cancer, or immune people for measles).
- **Person-time** adds up the time each person was observed and at risk. It allows cohorts in which people enter and leave (loss to follow-up, death, late entry).
- The **attack rate** is used in [outbreak investigation](../../vigilancia-y-control/investigacion-de-un-brote-paso-a-paso/); the "secondary attack rate" counts cases among the contacts of a case.

## Worked example (invented example)

1,000 people aged 50 without diabetes are followed for 2 years in a primary care practice.

- In **year 1**, 20 new cases of [type 2 diabetes](../../enfermedades/diabetes-tipo-2/) appear, on average halfway through the year.
- In **year 2**, 30 more new cases appear, also on average halfway through the year.
- Nobody is lost to follow-up or dies.

**1. Two-year cumulative incidence**

CI = (20 + 30) / 1,000 = 50 / 1,000 = **0.05 = 5% over 2 years**.

**2. Incidence rate**

Person-years: the 950 who stayed well contribute 2 years each = 1,900. The 20 from year 1 contribute 0.5 years = 10. The 30 from year 2 contribute 1.5 years = 45. Total = 1,955 person-years.

IR = 50 / 1,955 = **0.0256 cases per person-year ≈ 25.6 per 1,000 person-years**.

**3. Prevalence**

At the start, the same reference population included another 120 people aged 50 already diagnosed (out of 1,120 in total). Baseline point prevalence = 120 / 1,120 = **10.7%**. At the end, if nobody has died or been cured, there are 170 cases among 1,120 people: **15.2%**.

Interpretation of the example: each year slightly more than 2.5% of healthy people fall ill; because diabetes is not cured and there were no deaths, prevalence rises.

## How they relate: P ≈ I × D

When the population is in a **steady state** (constant incidence and duration) and the disease is **uncommon**, approximately:

**Prevalence ≈ incidence rate × mean duration of disease**

The exact form is P / (1 − P) = I × D, which approximates P ≈ I × D when P is below roughly 10%.

**Example (invented):** if the incidence rate of a chronic disease is 2 per 1,000 person-years and the mean duration is 15 years, P ≈ 0.002 × 15 = 0.03 = **3%**.

Consequences:

| Situation | Incidence | Duration | Prevalence |
|---|---|---|---|
| Acute, short illness (influenza, gastroenteritis) | High | Very short | Low, except at the peak of an epidemic wave |
| Chronic incurable disease (diabetes, treated HIV) | Moderate | Very long | High |
| A treatment that **prolongs life without curing** | Same | Increases | **Rises** |
| A treatment that **cures quickly** | Same | Decreases | Falls |
| A highly lethal disease (rabies, Ebola) | Whatever it is | Very short | Very low |
| **Effective prevention** | Falls | Same | Falls (with a delay) |

## Real examples

**HIV: prevalence rises while incidence falls.** According to UNAIDS (*Global AIDS Update 2025*), **40.8 million** people were living with [HIV](../../enfermedades/vih-y-sida/) in 2024 and there were **1.3 million** new infections, 40% fewer than in 2010. Prevalence does not fall because antiretroviral therapy has turned a fatal infection into a chronic condition: duration increases. That is good news, not failure.

**Diabetes: much hidden prevalence.** The **IDF Diabetes Atlas (11th edition, 2025)** estimates **589 million** adults aged 20-79 with diabetes in 2024, **11.1%**, of whom about **252 million do not know it**. Many prevalences are measured with [cross-sectional studies](../estudios-transversales/) that include blood tests, because recorded diagnoses miss the hidden part.

**Outbreaks: the attack rate.** In the classic investigation of a food-borne outbreak, the attack rate is calculated among those who did and did not eat each dish. Comparing those incidences gives a [relative risk](../riesgo-relativo/) that points to the suspect food. The [epidemic curve](../../vigilancia-y-control/la-curva-epidemica/) shows how that incidence is spread over time.

**Surveillance in Spain and the UK.** Spain's National Epidemiological Surveillance Network ([RENAVE](../../guias-y-recursos/centro-nacional-de-epidemiologia-y-renave/)) reports [notifiable diseases](../../vigilancia-y-control/enfermedades-de-declaracion-obligatoria/) as **incidence rates per 100,000 population** per year, and [influenza](../../enfermedades/gripe/) networks give weekly rates per 100,000; UKHSA publishes notifiable disease data for England in a similar way. These are **reported** incidences: they depend on people seeking care, being tested and the case being notified.

## How to interpret them

| Measure | Mainly used for | Design that measures it |
|---|---|---|
| Cumulative incidence | Individual risk over a period; comparing groups (RR) | [Cohort studies](../estudios-de-cohortes/), trials |
| Incidence rate | Speed of occurrence with unequal follow-up | Cohorts, registries, surveillance |
| Prevalence | Burden of disease; planning beds, drugs, appointments | Cross-sectional studies, health surveys |
| Attack rate | Outbreak investigation | Retrospective cohort study of the outbreak |

**Important:** incidence is the right measure for studying **causes**. Prevalence mixes the probability of falling ill with duration: a factor that prolongs survival (for example, good treatment) will appear "associated" with the disease in a prevalence study even if it does not cause it. This is **prevalence-incidence bias** or Neyman bias, one of the classic [biases](../sesgos-en-epidemiologia/).

## Common errors of interpretation (including in the press)

- **"Incidence is 5%."** Over what time? 5% in a year and 5% over a lifetime are worlds apart.
- **Using "incidence" and "prevalence" as synonyms.** "COVID-19 prevalence has fallen to 50 cases per 100,000" was usually a 14-day cumulative incidence.
- **Reading rising prevalence as failure.** It may reflect longer survival or more diagnosis.
- **Forgetting the effect of screening.** Looking harder for cases (screening, more sensitive tests) raises **recorded** incidence without more real disease; sometimes it is [overdiagnosis](../sobrediagnostico/).
- **Wrong denominators.** Calculating prostate cancer incidence over the whole population, women included, or counting vaccinated people as being "at risk" of measles in the same way as the unvaccinated.
- **Counting episodes as if they were people.** Ten bouts of flu in one person are not ten sick people.

## Relation to other measures

- Incidence in exposed and unexposed people gives the [relative risk](../riesgo-relativo/), the [attributable risk](../riesgo-atribuible-y-fraccion-atribuible/) and the [NNT](../numero-necesario-a-tratar/).
- The [mortality rate](../tasas-de-mortalidad-y-letalidad/) is an incidence rate of death; case fatality is the proportion of cases who die.
- Disease prevalence determines the [predictive values](../valores-predictivos-y-teorema-de-bayes/) of a test: a positive result in a low-prevalence population is often a false positive.
- Prevalence weighted by severity is used to calculate the years lived with disability in [DALYs](../anos-de-vida-ajustados-por-discapacidad/).

## Typical exam questions

**1. A new drug reduces mortality from a chronic disease but does not cure it. What happens to incidence and prevalence?**
Incidence does not change; prevalence rises, because duration increases.

**2. Which design allows incidence to be calculated directly?**
The cohort study (and the clinical trial). The cross-sectional study measures prevalence; the case-control study allows neither to be calculated directly.

**3. At a banquet with 80 guests, 30 fall ill. What is 30/80 = 37.5% called?**
The attack rate, which is a cumulative incidence over the outbreak period.

## Sources

1. Celentano DD, Szklo M. *Gordis Epidemiology*. 7th ed. Philadelphia: Elsevier; 2024.
2. Rothman KJ, Lash TL, VanderWeele TJ, Haneuse S. *Modern Epidemiology*. 4th ed. Philadelphia: Wolters Kluwer; 2021.
3. Porta M, ed. *A Dictionary of Epidemiology*. 6th ed. New York: Oxford University Press; 2014.
4. Centers for Disease Control and Prevention. *Principles of Epidemiology in Public Health Practice*. 3rd ed. Lesson 3: Measures of Risk.
5. UNAIDS. [AIDS, crisis and the power to transform: UNAIDS Global AIDS Update 2025](https://www.unaids.org/en/UNAIDS-global-AIDS-update-2025). Geneva: UNAIDS; 2025.
6. International Diabetes Federation. [IDF Diabetes Atlas, 11th edition](https://diabetesatlas.org/). Brussels: IDF; 2025.
7. Centro Nacional de Epidemiología, ISCIII. [Results of surveillance of communicable diseases. RENAVE annual reports](https://www.isciii.es/). Madrid: ISCIII; 2024-2025.
