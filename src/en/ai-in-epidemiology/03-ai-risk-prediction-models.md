---
title: AI risk prediction models
desc: Algorithms that estimate who is most likely to deteriorate, be admitted or die. How they are built and validated, what discrimination, calibration and net benefit mean, what prospective studies have shown and why so many models fail outside the hospital where they were born.
img: ia-modelos-predictivos
img_alt: ROC curve of a classification model with Youden's index marked
img_pie: A good prediction model does not just rank people by risk: it also gets the size of that risk right.
health: si
grupo: Methods
rel: ia-en-epidemiologia/aprendizaje-automatico-frente-a-estadistica-clasica, ia-en-epidemiologia/sesgos-equidad-y-validacion-de-algoritmos, ia-en-epidemiologia/guias-para-publicar-estudios-con-ia, conceptos-y-metodos/validez-interna-y-externa, calculadoras/calculadora-de-sensibilidad-especificidad-y-valores-predictivos, enfermedades/sepsis
---
**In brief**

- **What it is:** A model that combines several characteristics of a person (age, vital signs, blood tests, past diagnoses) to estimate the **probability of a future event** (admission, deterioration, death) or of a disease that is already present. AI makes it possible to use many more variables and to update them in real time from the health record.
- **What it is for in epidemiology:** Stratifying populations, prioritising resources, triggering early warnings and choosing whom to offer a preventive intervention.
- **Real-world example:** Kaiser Permanente's Advance Alert Monitor (California), which warns of deterioration in hospital inpatients, was associated with **lower 30-day mortality** (adjusted relative risk 0.84) in a staggered roll-out study across 19 hospitals (*NEJM*, 2020).
- **Limitations:** Most published models are never validated outside their own centre, many are poorly calibrated, and a good AUC does not guarantee that using them improves health.

## What it is and how it works

Prediction models are not new: the Apgar score, SCORE2 for cardiovascular risk and the Charlson index are all prediction models. What AI adds is **scale and automation**: models that read hundreds of variables from the electronic health record every hour and raise an alert without anyone having to calculate anything.

There are two broad types:

- **Diagnostic:** probability of having a disease **now** (for example, [sepsis](../../enfermedades/sepsis/) in the emergency department).
- **Prognostic:** probability of a **future** event (30-day readmission, heart attack within ten years, admission with [influenza](../../enfermedades/gripe/) this winter).

### The life cycle of a model

| Phase | Question | Typical design |
|---|---|---|
| Development | Which variables and which algorithm? | Retrospective cohort, internal validation (cross-validation or bootstrap) |
| External validation | Does it work in another place or period? | Independent cohort, ideally by another team |
| Impact study | Does using it change decisions and outcomes? | Randomised (cluster) trial or staggered implementation |
| Implementation and monitoring | Does it keep working? | Continuous monitoring, recalibration |

The vast majority of published models never get beyond the first row.

### How to tell whether a model is good

1. **Discrimination**: the ability to rank people so that those who have the event have a higher predicted risk. It is measured with the **C statistic** or area under the ROC curve (AUC): 0.5 is chance; 1 is perfection.
2. **Calibration**: agreement between predicted and observed risk. If the model says 20%, do about 20 in 100 people have the event? It is assessed with **calibration-in-the-large** (mean predicted versus observed risk), the **calibration slope** (ideal = 1) and the calibration plot. Van Calster and colleagues called it "the Achilles heel" of predictive analytics in 2019.
3. **Clinical usefulness**: is deciding with the model better than treating everyone or no one? It is measured with **net benefit** and **decision curves** (Vickers and Elkin, 2006).

### Worked example: net benefit

Formula: **Net benefit = TP/n − (FP/n) × [pt / (1 − pt)]**, where *pt* is the probability threshold above which we would act.

**Example** (made-up data): 1,000 older people; 100 (10%) will be admitted with pneumonia this winter. A follow-up programme will be offered to anyone with predicted risk ≥ 20% (*pt* = 0.20, so *pt*/(1 − *pt*) = 0.25).

| Strategy | TP | FP | Calculation | Net benefit |
|---|---|---|---|---|
| Follow up no one | 0 | 0 | 0 | **0** |
| Follow up everyone | 100 | 900 | 0.100 − 0.900 × 0.25 | **−0.125** |
| Use the model (flags 200) | 70 | 130 | 0.070 − 0.130 × 0.25 | **0.0375** |

The model wins: it is equivalent to identifying **37.5 real admissions per 1,000 people with no false positives**. If at another threshold the model's net benefit fell below that of "everyone" or "no one", it would not be worth using. The sensitivity and specificity in this example (70% and 86%) can be checked with the [sensitivity, specificity and predictive values calculator](../../calculadoras/calculadora-de-sensibilidad-especificidad-y-valores-predictivos/).

## Real studies and applications

### Advance Alert Monitor (Kaiser Permanente, *NEJM* 2020)

An automated model that scores adult inpatients every hour using health record data and predicts deterioration over the next 12 hours; alerts are first reviewed by a remote team of nurses. Escobar and colleagues analysed **43,949 hospitalisations** in 19 hospitals with staggered implementation. In hospitals with the system, **30-day mortality after an alert was 15.8% versus 20.4%** (adjusted relative risk 0.84; 95% CI 0.78-0.90). It was not a randomised trial, but it was a prospective evaluation of **health outcomes**, which is almost never done. The model also came with a response protocol: **the algorithm alone does not save lives; the pathway it triggers does**.

### COMPOSER (UC San Diego, *npj Digital Medicine* 2024)

A deep learning model that monitors more than 150 variables to anticipate sepsis in the emergency department. In a **before-and-after** study in two emergency departments with 6,217 septic patients, its introduction was associated with a **1.9% absolute reduction in in-hospital sepsis mortality** (17% relative) and better compliance with recommended care. Several authors declared commercial interests in the tool, and the before-and-after design is vulnerable to secular trends.

### The counter-example: pneumonia and asthma

In the 1990s models were trained to decide which patients with [pneumonia](../../enfermedades/neumonia/) could be treated at home. One learned that having [asthma](../../enfermedades/asma/) **lowered** the risk of death. The reason was real but misleading: patients with asthma were admitted straight to intensive care and, thanks to that, died less often. Caruana and colleagues used it in 2015 as an example of why it matters to be able to **read** what a model has learned: applied blindly, it would have sent the highest-risk patients home. The model predicted well on the data, but **the prediction reflected the treatment received, not the intrinsic risk**.

### External validation: the sepsis case

The failure of Epic's sepsis model when validated elsewhere, discussed in [artificial intelligence in epidemiology](../../novedades/inteligencia-artificial-en-epidemiologia/), shows that [external validity](../../conceptos-y-metodos/validez-interna-y-externa/) cannot be assumed: it must be demonstrated.

## Advantages over classical methods

- **Continuous updating**: they calculate risk every hour, not once on admission.
- **More information**: trends in vital signs, text from notes, images.
- **Automation**: they do not depend on someone filling in a score.
- With large databases, **somewhat better discrimination** for some problems, although the gain over a good regression is often small (see [machine learning versus classical statistics](../aprendizaje-automatico-frente-a-estadistica-clasica/)).

## Limitations, biases and common errors

- **Overfitting and no external validation**: the review of COVID-19 models by Wynants and colleagues (*BMJ*, 2020) found a high risk of bias in almost all of them.
- **Data leakage**: using variables that exist only because the doctor already suspected the diagnosis (ordering a blood culture "predicts" sepsis).
- **Dataset shift**: changes in population, codes or equipment degrade the model (Finlayson and colleagues, *NEJM*, 2021).
- **Self-fulfilling prophecy**: once deployed, the model changes decisions and therefore the very outcomes against which it would be evaluated.
- **Alert fatigue**: with low prevalence, the positive predictive value is low and staff end up ignoring the alarms.
- **Bias and inequity**: if a group is under-represented or its outcome is measured less well, the model performs worse for it (see [bias, fairness and validation of algorithms](../sesgos-equidad-y-validacion-de-algoritmos/) and [social inequalities in health](../../prevencion-y-salud-publica/desigualdades-sociales-en-salud/)).
- **Predicting is not explaining**: the most heavily weighted variables are not necessarily causes or targets for intervention (see [causal inference and machine learning](../inferencia-causal-y-aprendizaje-automatico/)).

**Important**: a predicted risk is a probability for a group of similar people, not an individual destiny. As with the [number needed to treat](../../conceptos-y-metodos/numero-necesario-a-tratar/), what matters is how many people benefit for each person acted upon.

## How to critically read a prediction model

Following the domains of **PROBAST+AI** (*BMJ*, 2025):

1. **Participants and data**: where do they come from, what period, do they resemble my population?
2. **Predictors**: will they be available when the model is used, and measured in the same way?
3. **Outcome**: defined objectively and independently of the predictors?
4. **Analysis**: enough events, correct handling of missing data, no data leakage?
5. Are **discrimination and calibration** reported, with 95% CIs?
6. Is there **external validation** and **subgroup analysis**?
7. Is **clinical usefulness** (net benefit) assessed and, better still, **impact on outcomes**?
8. Does it follow **TRIPOD+AI** (see [reporting guidelines for AI studies](../guias-para-publicar-estudios-con-ia/))?

## The situation in Spain, the UK and Europe

In Spain, the National Health System has long used **population stratification** tools such as the **Adjusted Morbidity Groups (GMA)**, which classify the population by disease burden to guide care for chronic conditions; they are statistical models, not AI, but they raise the same questions of calibration and equity. In the UK, QRISK3 plays a similar role for cardiovascular risk in primary care. A prediction model with a clinical purpose is a **medical device** (Regulation (EU) 2017/745, overseen by the AEMPS in Spain; the MHRA in the UK) and, as an AI system, **high risk** under the EU AI Act, with obligations on data quality, documentation, human oversight and post-market monitoring (see [regulation and ethics of AI in health](../regulacion-y-etica-de-la-ia-en-salud/)).

## What we still do not know

- How many deployed models **improve outcomes** in randomised trials, not just in before-and-after studies. A scoping review of randomised trials of AI in clinical practice (Han and colleagues, *Lancet Digital Health*, 2024) called for these trials to measure **patient-relevant outcomes**.
- How to **recalibrate and monitor** models routinely, and who is responsible for doing so.
- How to stop models trained in well-resourced hospitals from failing in primary care or in other countries.

## Exam questions

1. **A model has an AUC of 0.85 but predicts a mean risk of 30% in a population where the event occurs in 10%. What is wrong?** Calibration-in-the-large: it discriminates well but overestimates risk. It needs recalibration before use.
2. **What does a decision curve compare?** The net benefit of using the model against treating everyone and treating no one, across a range of probability thresholds.
3. **Why did a pneumonia model learn that asthma was protective?** Because patients with asthma received more intensive care and died less often: the model captured the effect of treatment, not intrinsic risk. It is a problem of confounding by indication.

## Sources

1. Escobar GJ, Liu VX, Schuler A, Lawson B, Greene JD, Kipnis P. Automated identification of adults at risk for in-hospital clinical deterioration. *N Engl J Med*. 2020;383:1951-1960.
2. Boussina A, Shashikumar SP, Malhotra A, et al. Impact of a deep learning sepsis prediction model on quality of care and survival. *npj Digit Med*. 2024;7:14.
3. Caruana R, Lou Y, Gehrke J, Koch P, Sturm M, Elhadad N. Intelligible models for healthcare: predicting pneumonia risk and hospital 30-day readmission. *Proceedings of the 21st ACM SIGKDD Conference*. 2015:1721-1730.
4. Van Calster B, McLernon DJ, van Smeden M, Wynants L, Steyerberg EW. Calibration: the Achilles heel of predictive analytics. *BMC Med*. 2019;17:230.
5. Vickers AJ, Elkin EB. Decision curve analysis: a novel method for evaluating prediction models. *Med Decis Making*. 2006;26:565-574.
6. Finlayson SG, Subbaswamy A, Singh K, et al. The clinician and dataset shift in artificial intelligence. *N Engl J Med*. 2021;385:283-286.
7. Wynants L, Van Calster B, Collins GS, et al. Prediction models for diagnosis and prognosis of covid-19: systematic review and critical appraisal. *BMJ*. 2020;369:m1328.
8. Collins GS, Moons KGM, Dhiman P, et al. TRIPOD+AI statement: updated guidance for reporting clinical prediction models that use regression or machine learning methods. *BMJ*. 2024;385:e078378.
9. Moons KGM, et al. PROBAST+AI: an updated quality, risk of bias, and applicability assessment tool for prediction models using regression or artificial intelligence methods. *BMJ*. 2025;388:e082505.
10. Han R, Acosta JN, Shakeri Z, Ioannidis JPA, Topol EJ, Rajpurkar P. Randomised controlled trials evaluating artificial intelligence in clinical practice: a scoping review. *Lancet Digit Health*. 2024;6:e367-e373.
