---
title: Cohort studies
desc: The design that follows exposed and unexposed people over time to see who falls ill. Types (prospective, historical, open), calculating incidence and person-time, strengths, typical biases and the great cohorts, from Framingham to UK Biobank.
img: concep-estudios-de-cohortes
img_alt: Physicians of the Framingham Heart Study
img_pie: A cohort study starts from the exposure and follows people over time until disease appears.
health: si
grupo: Study designs
rel: conceptos-y-metodos/estudios-de-casos-y-controles, conceptos-y-metodos/riesgo-relativo, conceptos-y-metodos/incidencia-y-prevalencia, conceptos-y-metodos/sesgos-en-epidemiologia, personajes/richard-doll-y-austin-bradford-hill, guias-y-recursos/strobe
---
**In brief**

- **What it is:** An observational study that identifies a group of people **free of the disease**, measures their **exposure** (tobacco, diet, occupation, vaccination) and **follows them over time** to compare how many fall ill among the exposed and the unexposed.
- **How it is calculated:** It measures incidence directly: cumulative incidence (cases / people at risk) or incidence rate (cases / person-time), and from these the relative risk, rate ratio, hazard ratio and attributable risk.
- **How it is interpreted:** It is the strongest observational design for studying causes, because it ensures that exposure precedes disease; even so, the association may be due to confounding.
- **Common mistakes:** Ignoring loss to follow-up, the healthy worker effect, immortal time bias and reverse causation; treating its results as if they came from a randomised trial.

## What a cohort study is

The word comes from the Roman *cohors*, the unit of soldiers who marched together. In epidemiology, a **cohort** is a group of people who share a starting characteristic and are observed over time. The logic is that of an experiment, but without assigning the exposure: the investigator **does not decide** who smokes or who works with asbestos, but simply records it.

The scheme is always the same:

1. **Define the starting population**, free of the outcome (for example, adults without heart disease).
2. **Measure exposure** at baseline (and, if possible, repeatedly).
3. **Follow** everyone for a defined period.
4. **Record outcomes** in exactly the same way in exposed and unexposed people.
5. **Compare [incidence](../incidencia-y-prevalencia/)** between groups.

Unlike the [case-control study](../estudios-de-casos-y-controles/), which starts from disease and looks back, the cohort runs from cause to effect.

## Types of cohort

| Type | How it works | Example |
|---|---|---|
| **Prospective (concurrent)** | Exposure is measured now and people are followed into the future | Framingham, since 1948 |
| **Retrospective (historical)** | Exposure and outcome have already happened; they are reconstructed from records | Factory workers according to their 1970s employment records |
| **Ambispective** | Combines historical data with future follow-up | An occupational cohort that is still active |
| **Closed (fixed)** | Nobody enters after the start | Guests at a banquet in an outbreak |
| **Open (dynamic)** | People enter and leave; person-time is used | Residents of a region in a population register |
| **Birth cohort** | People born in a particular period | The British cohorts of 1946, 1958 and 1970 |

A variant widely used in [outbreak investigation](../../vigilancia-y-control/investigacion-de-un-brote-paso-a-paso/) is the **retrospective cohort of an event**: everyone who attended a meal is interviewed and the attack rate is calculated according to the dishes eaten.

## Measures and formulas

Using the 2×2 table (a: exposed ill; b: exposed well; c: unexposed ill; d: unexposed well):

- Cumulative incidence in the exposed: **CIe = a / (a + b)**; in the unexposed: **CIo = c / (c + d)**
- **[Relative risk](../riesgo-relativo/): RR = CIe / CIo**
- **[Attributable risk](../riesgo-atribuible-y-fraccion-atribuible/): AR = CIe − CIo**
- With unequal follow-up: **incidence rate = cases / person-time** and **rate ratio = rate in exposed / rate in unexposed**
- With time to event: Kaplan-Meier curves and the Cox model, which gives the **[hazard ratio](../hazard-ratio-y-analisis-de-supervivencia/)**

### Worked example: person-time

**Example (invented data).** An open cohort follows workers exposed and not exposed to a solvent. Each person contributes the years they remain in the study without falling ill.

| Group | People | Person-years | Cases | Rate per 1,000 person-years |
|---|---|---|---|---|
| Exposed | 800 | 5,000 | 40 | 40 / 5,000 × 1,000 = **8.0** |
| Unexposed | 1,200 | 10,000 | 20 | 20 / 10,000 × 1,000 = **2.0** |

1. **Rate ratio** = 8.0 / 2.0 = **4.0**.
2. **Rate difference** = 8.0 − 2.0 = **6 cases per 1,000 person-years** attributable to the exposure.
3. If someone enters the study and is lost after 2 years, they contribute 2 person-years: their information is not "thrown away", but nor is it assumed that they stayed well.

Tables from a closed cohort can be checked with the [2×2 table calculator](../../calculadoras/calculadora-de-tabla-2-2/).

## Strengths and limitations

| Strengths | Limitations |
|---|---|
| Ensures the **temporal sequence** (exposure before outcome) | Expensive and slow for diseases with long latency |
| Measures **incidence** directly and allows RR and AR to be calculated | Inefficient for **rare diseases** (huge cohorts would be needed) |
| Studies **several outcomes** of a single exposure | **Loss to follow-up** that can introduce bias |
| Useful for **rare exposures** if an exposed cohort is chosen (occupational) | Exposure may change over time |
| Less recall bias: exposure is measured before the outcome | Still open to **confounding**, because exposure is not randomly assigned |

## Typical biases

- **Differential loss to follow-up:** if exposed people who fall ill are more likely to drop out, the RR is underestimated.
- **Healthy worker effect:** workers have lower mortality than the general population because you need to be reasonably healthy to work; comparing an occupational cohort with the general population underestimates risk.
- **Information bias in the outcome:** if exposed people are monitored more closely, they are diagnosed more often.
- **Immortal time bias:** classifying as "exposed" someone who received a drug at 6 months, and counting as exposed those 6 months during which they could not have died (otherwise they would never have received it), creates a spurious protective effect.
- **Reverse causation:** preclinical disease changes the exposure (weight loss before a cancer diagnosis makes thinness look like a risk factor).
- **Confounding:** the classic example is coffee drinkers and lung cancer, confounded by smoking (see [confounding and effect modification](../confusion-y-modificacion-del-efecto/) and [bias in epidemiology](../sesgos-en-epidemiologia/)).

**Important**

A huge cohort produces very narrow confidence intervals, but **precision does not remove bias**. For years, observational cohorts suggested that menopausal hormone therapy protected against heart attacks; the Women's Health Initiative trial (2002) did not confirm it. Part of the explanation was that women taking hormones had higher socioeconomic status and healthier habits, and the timing of starting treatment. That is why cohort analyses are now designed by **emulating a target trial**, with a dedicated reporting statement, TARGET (2025).

## Great cohorts in history

- **British doctors (1951).** [Richard Doll and Austin Bradford Hill](../../personajes/richard-doll-y-austin-bradford-hill/) sent a questionnaire on smoking to UK doctors and followed their mortality. The first report (*BMJ*, 1954) confirmed the link between tobacco and lung cancer; the 50-year follow-up (*BMJ*, 2004) showed that lifelong smokers died about 10 years earlier and that stopping at age 30 avoided almost all the excess risk (see [smoking](../../enfermedades/tabaquismo/)).
- **Framingham (1948).** It followed 5,209 adults in Framingham, Massachusetts, and coined the term "risk factor": it identified high blood pressure, cholesterol and smoking as causes of [cardiovascular disease](../../enfermedades/enfermedad-cardiovascular/). It continues today with the participants' children and grandchildren.
- **Nurses' Health Study (1976).** More than 120,000 US nurses; it provided much of what we know about oral contraceptives, diet and cancer.
- **UK Biobank (2006-2010).** About 500,000 people aged 40 to 69 with biological samples, genotyping and imaging; it is one of the most widely used health datasets in the world.
- **In Spain**, the **SUN Project** (Seguimiento Universidad de Navarra, since 1999) and the Spanish arm of the European **EPIC** cohort have studied the Mediterranean diet, obesity and cancer.

Cohorts are also used to estimate [vaccine effectiveness](../../vacunas/eficacia-y-efectividad-vacunal/) by linking immunisation registers with hospital data.

## How they are reported

The [STROBE](../../guias-y-recursos/strobe/) guideline sets out what a cohort study should report: eligibility criteria, sources and methods of follow-up, number lost and reasons, person-time, crude and adjusted estimates with their confidence intervals, and which confounders were adjusted for and why. For cohorts that emulate a trial, the TARGET statement (2025) adds a description of the target trial (eligibility, treatment strategies, start of follow-up, causal contrast).

## Relationship with other designs

| Design | Starts from | Measures | Best for |
|---|---|---|---|
| Cohort | Exposure | Incidence, RR, AR | Rare exposures, several outcomes |
| [Case-control](../estudios-de-casos-y-controles/) | Disease | [Odds ratio](../odds-ratio/) | Rare diseases, long latency |
| [Randomised trial](../ensayos-clinicos-aleatorizados/) | Randomly assigned exposure | RR, NNT | Evaluating interventions |
| Cross-sectional | One point in time | Prevalence | Planning services |

Case-control studies can be nested within a cohort (nested case-control), as can case-cohort designs, which save costs by analysing biological samples in only some of the participants. Their role in causal reasoning is summarised in the [Bradford Hill criteria](../causalidad-y-criterios-de-bradford-hill/).

## Typical exam questions

**1. Which measure of association is calculated directly in a cohort study?**
The relative risk (or rate ratio, or hazard ratio), because incidence is known in both exposed and unexposed people.

**2. Why is a cohort study inefficient for a very rare disease?**
Because a very large number of people would have to be followed for a very long time to gather enough cases; a case-control study is preferable.

**3. A cohort of factory workers shows lower mortality than the general population. Which bias may explain this?**
The healthy worker effect: the working population is healthier than the general population, which includes people who are ill or have disabilities.

## Sources

1. Doll R, Hill AB. The mortality of doctors in relation to their smoking habits: a preliminary report. *BMJ*. 1954;1(4877):1451-1455.
2. Doll R, Peto R, Boreham J, Sutherland I. Mortality in relation to smoking: 50 years' observations on male British doctors. *BMJ*. 2004;328(7455):1519.
3. Dawber TR, Meadors GF, Moore FE. Epidemiological approaches to heart disease: the Framingham Study. *Am J Public Health*. 1951;41(3):279-286.
4. Sudlow C, Gallacher J, Allen N, et al. UK Biobank: an open access resource for identifying the causes of a wide range of complex diseases of middle and old age. *PLoS Med*. 2015;12(3):e1001779.
5. von Elm E, Altman DG, Egger M, et al. The Strengthening the Reporting of Observational Studies in Epidemiology (STROBE) statement. *Lancet*. 2007;370(9596):1453-1457.
6. Cashin AG, Hansford HJ, Hernán MA, et al. Transparent reporting of observational studies emulating a target trial: the TARGET statement. *BMJ*. 2025;390:e087179.
7. Celentano DD, Szklo M, Farag YMK. *Gordis Epidemiology*. 7th ed. Philadelphia: Elsevier; 2024.
8. Hernán MA, Robins JM. *Causal Inference: What If*. Boca Raton: Chapman & Hall/CRC; 2025 (revised online version, 2024).
9. Rothman KJ, Greenland S, Lash TL, VanderWeele TJ, Haneuse S. *Modern Epidemiology*. 4th ed. Philadelphia: Wolters Kluwer; 2021.
