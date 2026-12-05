---
title: Case-control studies
desc: The design that starts from people with a disease and compares them with people without it to look for earlier exposures. How controls are chosen, calculating the odds ratio with an example, recall and selection bias, variants (nested, test-negative) and studies that changed public health.
img: concep-estudios-de-casos-y-control
img_alt: Hospital staff filing medical records
img_pie: A case-control study starts from the disease and looks back in search of exposures.
health: si
grupo: Study designs
rel: conceptos-y-metodos/odds-ratio, conceptos-y-metodos/estudios-de-cohortes, conceptos-y-metodos/sesgos-en-epidemiologia, brotes-y-pandemias/sindrome-del-aceite-toxico-1981, vacunas/eficacia-y-efectividad-vacunal, vigilancia-y-control/investigacion-de-un-brote-paso-a-paso
---
**In brief**

- **What it is:** An observational study that selects people **with** the disease (cases) and people **without** it (controls) from the same source population, and compares how often they were previously **exposed** to a possible risk factor.
- **How it is calculated:** The measure of association is the **exposure odds ratio (OR)**: OR = (a × d) / (b × c). It does not allow incidence or absolute risk to be calculated without outside information.
- **How it is interpreted:** An OR of 4.5 means the odds of having been exposed are 4.5 times higher among cases; if the disease is rare (or controls are sampled appropriately), it approximates the relative risk.
- **Common mistakes:** Controls that do not represent the population the cases came from, recall bias, overmatching and reading the OR as a relative risk when the disease is common.

## What it is

If a disease is rare or takes decades to appear, following thousands of healthy people for years (a [cohort study](../estudios-de-cohortes/)) is slow and expensive. The case-control study turns the reasoning around: it **starts from the people who are ill** and looks back for what distinguishes them from those who did not fall ill. With a few hundred participants and in a few months it can provide an answer.

The key concept, made clear by modern epidemiology (Rothman, Greenland and Lash; Vandenbroucke and Pearce, 2012), is that a case-control study **is an efficient way of studying a cohort**: the cases are all (or a sample of) those who fall ill in a source population, and the controls are a **sample of that same population** that allows us to estimate how exposure is distributed within it. Controls do not need to be "healthy" in a strict sense, but rather **people who would have been included as cases had they fallen ill**.

## How it is done, step by step

1. **Define a case** with clear criteria (confirmed diagnosis, period, area). Prefer **incident** (new) cases to prevalent ones, so as not to mix up causes of disease with causes of survival.
2. **Identify the source population** of the cases (residents of an area, patients who would attend a given hospital).
3. **Select controls** from that population, independently of their exposure. Sources: the general population (population registers, GP lists), neighbours, friends, hospital patients admitted for causes unrelated to the exposure.
4. **Measure exposure** in the same way in cases and controls (standardised interview with the interviewer unaware of case status, medical records, registers, biomarkers).
5. **Analyse**: crude OR, OR adjusted by logistic regression (conditional if there is matching) and its [confidence interval](../intervalos-de-confianza-y-valor-p/).

## The odds ratio, with an example

| | Cases | Controls |
|---|---|---|
| Exposed | a | b |
| Unexposed | c | d |

- Odds of exposure in cases: a / c; in controls: b / d.
- **[OR](../odds-ratio/) = (a / c) / (b / d) = (a × d) / (b × c)**
- **SE(ln OR) = √(1/a + 1/b + 1/c + 1/d)**; 95% CI = exp(ln OR ± 1.96 × SE)

**Example (invented data).** A study includes 200 people with bladder cancer and 400 controls from the same area. 120 cases and 100 controls have worked with industrial dyes.

| | Cases | Controls |
|---|---|---|
| Exposed to dyes | 120 | 100 |
| Unexposed | 80 | 300 |
| Total | 200 | 400 |

1. **OR** = (120 × 300) / (100 × 80) = 36,000 / 8,000 = **4.5**.
2. **SE(ln OR)** = √(1/120 + 1/100 + 1/80 + 1/300) = √(0.00833 + 0.01 + 0.0125 + 0.00333) = √0.03417 = **0.185**.
3. ln 4.5 = 1.504; 1.96 × 0.185 = 0.362 → log limits 1.142 and 1.866.
4. **95% CI** = exp(1.142) to exp(1.866) = **3.13 to 6.46**.
5. Because bladder cancer is rare, the OR approximates the relative risk: exposed people would have about 4.5 times the risk.
6. Bonus: using Miettinen's formula, the [population attributable fraction](../riesgo-atribuible-y-fraccion-atribuible/) would be 0.60 × (4.5 − 1) / 4.5 = **47%** (60% of cases were exposed).

You can reproduce the table with the [2×2 table calculator](../../calculadoras/calculadora-de-tabla-2-2/).

### When does the OR equal the relative risk?

- If controls are sampled **at the end of follow-up** from those who did not fall ill, the OR resembles the RR only if the disease is **rare** (roughly under 10%): this is Cornfield's "rare disease assumption" (1951).
- If controls are sampled **at the time each case occurs** from those still at risk (incidence density sampling), the OR estimates the **rate ratio** without the disease needing to be rare.
- In the **case-cohort** design, where controls are a sample of the whole cohort at baseline, the OR estimates the **risk ratio**.

## Variants of the design

| Variant | How it works | Typical use |
|---|---|---|
| **Population-based** | Controls from the general population of the area | Cancer studies; the standard |
| **Hospital-based** | Controls admitted for other reasons | Cheaper; risk of Berkson's bias |
| **Nested in a cohort** | Cases and controls come from a cohort with stored samples | Expensive biomarkers |
| **Case-cohort** | A random subcohort as the comparison group | Several outcomes with the same subcohort |
| **Test-negative** | People with symptoms who are tested: positives are cases, negatives are controls | Effectiveness of [flu vaccine](../../vacunas/vacuna-de-la-gripe/) and COVID-19 vaccines |
| **Case-crossover** | Each case is their own control in another period | Acute triggers (air pollution, alcohol and injuries) |

The **test-negative** design is now the basis for the annual estimate of influenza [vaccine effectiveness](../../vacunas/eficacia-y-efectividad-vacunal/) in Europe: the VEBIS multicentre studies, coordinated by ECDC, publish interim estimates using this method in *Eurosurveillance* each season (for example, those for the 2024/25 season, published in February 2025). The UK Health Security Agency (UKHSA) uses the same design for its own seasonal estimates.

## Typical biases

- **Control selection bias:** if controls do not reflect the exposure of the source population, the OR is distorted.
- **Berkson's bias:** with hospital controls, if the exposure also causes the controls' admissions (for example, smoking and controls with bronchitis), the OR is underestimated.
- **Recall bias:** people who have fallen ill remember and search for their past exposures more (mothers of children with malformations recall medicines taken in pregnancy better).
- **Interviewer bias:** if the interviewer knows who is a case, they may probe more insistently.
- **Overmatching:** matching on a variable linked to exposure that is not a [confounder](../confusion-y-modificacion-del-efecto/) reduces efficiency or biases towards 1.
- **Prevalent cases:** they mix survival factors with risk factors.

**Important**

When the disease is **common** and controls are chosen from non-cases at the end, the OR **overstates** the relative risk: with a risk of 40% versus 20%, the RR is 2.0 but the OR is 2.67. In the media, an OR of 2.67 is often wrongly reported as "almost three times the risk". And, as with any observational design, a high OR does not prove causation (see [bias in epidemiology](../sesgos-en-epidemiologia/)).

## Studies that changed public health

- **Tobacco and lung cancer (1950).** Richard Doll and Austin Bradford Hill in the *BMJ*, and Ernst Wynder and Evarts Graham in *JAMA*, published case-control studies in the same year showing a strong association between smoking and lung cancer. They paved the way for the British doctors cohort (see [Richard Doll and Austin Bradford Hill](../../personajes/richard-doll-y-austin-bradford-hill/) and [smoking](../../enfermedades/tabaquismo/)).
- **Diethylstilbestrol (1971).** Herbst and colleagues compared 8 young women with clear-cell adenocarcinoma of the vagina with 32 controls: 7 of the 8 mothers of cases had taken diethylstilbestrol during pregnancy, compared with none of the controls' mothers. With just 40 people, a transplacental carcinogen was identified.
- **Toxic oil syndrome (1981).** The epidemiological investigation in Spain used case-control studies to link the disease to the consumption of denatured rapeseed oil sold loose, after initial infectious hypotheses (see [toxic oil syndrome](../../brotes-y-pandemias/sindrome-del-aceite-toxico-1981/)).
- **Outbreak investigation.** When the whole exposed cohort cannot be identified (a community outbreak of [listeriosis](../../enfermedades/listeriosis/) or [salmonellosis](../../enfermedades/salmonelosis/)), what the cases ate is compared with what community controls ate (see [investigating an outbreak step by step](../../vigilancia-y-control/investigacion-de-un-brote-paso-a-paso/)).

## Strengths and limitations

| Strengths | Limitations |
|---|---|
| Quick and cheap | Does not measure incidence or absolute risk |
| Ideal for **rare diseases** and long latency | Inefficient for rare exposures |
| Studies **many exposures** at once | Vulnerable to selection and recall bias |
| Useful in outbreaks, with results in days | Temporal sequence may be uncertain |

For reporting, the [STROBE](../../guias-y-recursos/strobe/) guideline is used; it requires a description of how cases and controls were chosen, the ratio of controls to cases and the matching criteria.

## Typical exam questions

**1. Which measure of association is calculated in a case-control study, and why not the relative risk?**
The odds ratio, because the numbers of cases and controls are fixed by the investigator and incidence among exposed and unexposed people is unknown.

**2. In a study, 40 of 100 cases and 20 of 100 controls were exposed. What is the OR?**
OR = (40 × 80) / (60 × 20) = 3,200 / 1,200 = **2.67**.

**3. What is recall bias and how is it reduced?**
A difference in how cases and controls recall exposure. It is reduced by using data recorded before diagnosis, structured questionnaires, blinded interviewers and controls with another disease.

## Sources

1. Doll R, Hill AB. Smoking and carcinoma of the lung: preliminary report. *BMJ*. 1950;2(4682):739-748.
2. Wynder EL, Graham EA. Tobacco smoking as a possible etiologic factor in bronchiogenic carcinoma. *JAMA*. 1950;143(4):329-336.
3. Herbst AL, Ulfelder H, Poskanzer DC. Adenocarcinoma of the vagina: association of maternal stilbestrol therapy with tumor appearance in young women. *N Engl J Med*. 1971;284(15):878-881.
4. Cornfield J. A method of estimating comparative rates from clinical data. *J Natl Cancer Inst*. 1951;11(6):1269-1275.
5. Vandenbroucke JP, Pearce N. Case-control studies: basic concepts. *Int J Epidemiol*. 2012;41(5):1480-1489.
6. Jackson ML, Nelson JC. The test-negative design for estimating influenza vaccine effectiveness. *Vaccine*. 2013;31(17):2165-2168.
7. Interim 2024/25 influenza vaccine effectiveness: eight European studies, September 2024 to January 2025. *Euro Surveill*. 2025;30(7).
8. Celentano DD, Szklo M, Farag YMK. *Gordis Epidemiology*. 7th ed. Philadelphia: Elsevier; 2024.
9. Hernán MA, Robins JM. *Causal Inference: What If*. Boca Raton: Chapman & Hall/CRC; 2025 (revised online version, 2024).
10. Rothman KJ, Greenland S, Lash TL, VanderWeele TJ, Haneuse S. *Modern Epidemiology*. 4th ed. Philadelphia: Wolters Kluwer; 2021.
