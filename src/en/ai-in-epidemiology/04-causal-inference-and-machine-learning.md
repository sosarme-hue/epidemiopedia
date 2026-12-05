---
title: Causal inference and machine learning
desc: Predicting is not the same as knowing what would happen if we intervened. How machine learning and causal inference are combined (target trial, propensity scores, TMLE, double machine learning, causal forests), with a worked example and the traps to avoid.
img: ia-inferencia-causal
img_alt: Directed acyclic graph showing the assumptions of Mendelian randomization
img_pie: A causal diagram makes assumptions explicit; machine learning can help with estimation, but cannot replace that reasoning.
health: si
grupo: Methods
rel: ia-en-epidemiologia/aprendizaje-automatico-frente-a-estadistica-clasica, ia-en-epidemiologia/modelos-predictivos-de-riesgo-con-ia, conceptos-y-metodos/confusion-y-modificacion-del-efecto, conceptos-y-metodos/causalidad-y-criterios-de-bradford-hill, conceptos-y-metodos/ensayos-clinicos-aleatorizados, vacunas/eficacia-y-efectividad-vacunal
---
**In brief**

- **What it is:** Using machine learning algorithms **within an explicit causal framework** (a well-defined question, a causal diagram, a target trial) to estimate what would happen if we intervened: vaccinating, treating, changing a policy. The algorithm helps adjust for many confounders or look for different effects in subgroups; **it does not decide what is a cause**.
- **What it is for in epidemiology:** Estimating the effects of interventions with massive observational data (health records, registries), using methods such as propensity scores fitted with machine learning, targeted maximum likelihood estimation (TMLE), double machine learning and causal forests.
- **Real-world example:** In Israel, a study that emulated a trial with almost 600,000 matched pairs of vaccinated and unvaccinated people estimated that the BNT162b2 vaccine was 92% effective against documented SARS-CoV-2 infection (*NEJM*, 2021), consistent with the randomised trial.
- **Limitations:** No algorithm corrects **unmeasured confounding**; flexible methods can give misleading confidence intervals if misused, and "personalised" effects are usually exploratory.

## What it is and how it works

### Three different tasks

In 2019 Miguel Hernán and colleagues proposed classifying data science tasks in health into three:

| Task | Question | Example | What is needed |
|---|---|---|---|
| **Description** | What is there? | Influenza incidence by age | Good data and measures of frequency |
| **Prediction** | What will happen? | Each person's risk of admission | Stable associations; validation |
| **Counterfactual prediction** (causal) | What would happen if…? | Admissions averted if everyone were vaccinated | Expert knowledge of causes, as well as data |

Machine learning excels at the second task. The third needs something data alone cannot provide: **assumptions about the causal structure** (which variables are confounders, which mediators, which colliders). An algorithm that predicts admission very well may use variables that are consequences of treatment or markers of [confounding](../../conceptos-y-metodos/confusion-y-modificacion-del-efecto/), which is why **its "important variables" are not targets for intervention**. Remember the model that learned asthma protected against death from pneumonia (see [AI risk prediction models](../modelos-predictivos-de-riesgo-con-ia/)).

### The framework: the target trial

In 2016 Hernán and Robins proposed starting any causal analysis of observational data (from [cohorts](../../conceptos-y-metodos/estudios-de-cohortes/), for example) by describing the **target trial**: the ideal [randomised trial](../../conceptos-y-metodos/ensayos-clinicos-aleatorizados/) we would like to run (eligibility criteria, strategies compared, assignment, start of follow-up, outcome, causal contrast) and then **emulating** it with the data available. This avoids classic errors such as immortal time bias. In 2025 the **TARGET** guideline (*BMJ* and *JAMA*) was published for reporting such studies.

Only within that framework does machine learning come in, as a tool to estimate the pieces of the analysis.

### Where machine learning helps

| Method | What it does | Role of machine learning |
|---|---|---|
| **Propensity score** | Probability of receiving the exposure given the confounders; used for matching or weighting | Estimating that probability without assuming linear relationships |
| **TMLE** (van der Laan and Rubin, 2006) | Combines an outcome model and an exposure model and corrects the first with the second | Both models are fitted with *Super Learner*, a combination of algorithms |
| **Double machine learning** (Chernozhukov and colleagues, 2018) | Removes from exposure and outcome what the confounders explain and estimates the effect from what is left | Both fits can use any algorithm, with sample splitting |
| **Causal forests** (Wager and Athey, 2018) | Look for how the effect varies between people (heterogeneous effects) | Trees adapted to estimate differences in effect, not in risk |

TMLE and double machine learning are **"doubly robust"**: the effect is correct if at least one of the two models (exposure or outcome) is correctly specified, and they allow valid confidence intervals even when flexible algorithms are used.

### Worked example: weighting to compare like with like

**Example** (made-up data): we want to know whether influenza vaccine reduces admissions in older people. There are 2,000 people: 1,000 robust and 1,000 frail. Robust people get vaccinated more often (80%) than frail people (20%).

| Group | Vaccinated | Risk of admission | Unvaccinated | Risk of admission |
|---|---|---|---|---|
| Robust | 800 | 2% (16) | 200 | 4% (8) |
| Frail | 200 | 10% (20) | 800 | 20% (160) |

1. **Crude analysis:** vaccinated 36/1,000 = 3.6%; unvaccinated 168/1,000 = 16.8%. [Relative risk](../../conceptos-y-metodos/riesgo-relativo/) = 3.6/16.8 = **0.21**: the vaccine would appear to prevent 79% of admissions.
2. **Within each stratum**, the RR is 2/4 = 0.5 and 10/20 = 0.5. Frailty confounds: frail people are vaccinated less and fall ill more.
3. **Inverse probability weighting:** the probability of vaccination is 0.8 in robust people and 0.2 in frail people. Each vaccinated robust person counts 1/0.8 = 1.25; each vaccinated frail person, 1/0.2 = 5. So the vaccinated "represent" 800 × 1.25 = 1,000 robust and 200 × 5 = 1,000 frail people. Weighted risk with vaccine = (1,000 × 0.02 + 1,000 × 0.10) / 2,000 = **6%**. Likewise for the unvaccinated (weights 1/0.2 = 5 and 1/0.8 = 1.25): (1,000 × 0.04 + 1,000 × 0.20) / 2,000 = **12%**.
4. **Adjusted RR = 6/12 = 0.5**: the vaccine halves admissions; it does not prevent 79% of them.

With two strata a table is enough. With 300 potential confounders from the health record (diagnoses, drugs, visits, blood tests), the propensity has to be **estimated with a model**, and that is where machine learning is useful. But if frailty **is not recorded**, no algorithm will adjust for it.

## Real studies and applications

### Vaccine effectiveness with massive data (Israel, 2021)

Dagan and colleagues used data from the Clalit health service to emulate a trial of the BNT162b2 COVID-19 vaccine: **596,618 vaccinated people matched to the same number of unvaccinated people** on many characteristics. Estimated [effectiveness](../../vacunas/eficacia-y-efectividad-vacunal/) from 7 days after the second dose was **92% against documented infection, 94% against symptomatic illness and 87% against hospitalisation** (*NEJM*, 2021), consistent with the randomised trial. It did not use complex algorithms, but it shows the framework into which machine learning fits: a well-defined question, matching on many variables and comparison with a trial.

### Heterogeneous effects: who benefits most?

Several groups have applied causal machine learning methods to completed trials to look for who benefits most from an intervention. For example, Duan and colleagues (2019) used causal forests on the SPRINT trial of intensive [blood pressure](../../enfermedades/hipertension-arterial/) control to predict individual benefit. Such results are **hypothesis-generating**: searching for subgroups in many places multiplies false findings, and almost none has been confirmed in a new trial.

### The picture in 2024

The review by Feuerriegel and colleagues (*Nature Medicine*, 2024) on causal machine learning in medicine concludes that these methods are promising for personalising treatment, but that using them requires **explicit causal assumptions**, checks of positivity and careful validation, and that there are still few applications with proven impact.

## Advantages over classical methods

- **Less risk of misspecifying** the relationship between confounders and exposure or outcome (see [machine learning versus classical statistics](../aprendizaje-automatico-frente-a-estadistica-clasica/)).
- Handling **many confounders** (hundreds of health record variables).
- **Double robustness** (TMLE, double machine learning) with valid confidence intervals.
- Tools to explore **heterogeneous effects** in a more disciplined way than traditional subgroup analysis.

## Limitations, biases and common errors

- **Unmeasured confounding:** the central problem of observational epidemiology is still there. Algorithms adjust better for what has been measured, nothing more.
- **Adjusting for the wrong things:** putting in every available variable includes mediators and colliders and introduces [bias](../../conceptos-y-metodos/sesgos-en-epidemiologia/). Variable selection should be guided by a causal diagram, not by predictive power.
- **Lack of positivity:** if in some group nobody (or everybody) receives the exposure, there is no one to compare with; extreme weights give it away.
- **Design biases** the algorithm cannot see: immortal time, misaligned start of follow-up, prevalent users.
- **Invalid inference** if flexible algorithms are used without sample splitting or correction.
- **Confusing explainability with causality:** SHAP values and other "explainable AI" methods describe the model, not the world.

**Important**: a study headlined "machine learning identifies the causes of…" has almost always found **predictors**. To talk about causes we need a design and assumptions that [correlation](../../conceptos-y-metodos/correlacion-no-es-causalidad/) does not provide, as the [Bradford Hill criteria](../../conceptos-y-metodos/causalidad-y-criterios-de-bradford-hill/) remind us.

## How to critically read a causal study using machine learning

1. Is there a **precise causal question** (intervention, comparator, population, outcome, time horizon)?
2. Is the **target trial** described, and how is it emulated? Does it follow the **TARGET** guideline?
3. Is there a **causal diagram** justifying the confounders chosen?
4. Is **positivity** checked (distribution of the propensity score, extreme weights)?
5. Is an estimator with **valid inference** used (TMLE, double machine learning with sample splitting)?
6. Are there **sensitivity analyses** for unmeasured confounding (for example, the E-value)?
7. Are results compared with **existing trials** or negative controls?
8. If heterogeneous effects are sought, are they **validated** in other data?

## The situation in Spain, the UK and Europe

Population primary care databases such as **BIFAP** (AEMPS) and **SIDIAP** (Catalonia) are increasingly used to emulate trials in pharmacoepidemiology, as are UK databases such as CPRD and OpenSAFELY. The European **DARWIN EU** network, coordinated by the European Medicines Agency since 2022, generates real-world evidence from health records in several countries using a common data model. The **European Health Data Space** (Regulation (EU) 2025/327) will widen this access for research and public health purposes, with data protection safeguards.

## What we still do not know

- When causal machine learning methods **actually change conclusions** compared with a good regression guided by a causal diagram.
- How to validate **individualised effects**, which by definition are never observed.
- How to combine trial and real-world data to estimate effects in populations not included in trials.

## Exam questions

1. **Why should the most important variables in a predictive model not be used as targets for intervention?** Because predictive importance reflects association, which may be due to confounding, reverse causation or treatment effects; it does not show what would happen if the variable were changed.
2. **What does it mean for an estimator to be doubly robust?** That the estimated effect is consistent if at least one of the two models (exposure or outcome) is correctly specified.
3. **In an observational study, can machine learning correct confounding by a variable that was not recorded?** No. It can only adjust better for measured confounders; unmeasured ones require sensitivity analyses or other designs.

## Sources

1. Hernán MA, Robins JM. *Causal Inference: What If*. Boca Raton: Chapman & Hall/CRC; 2020 (revised version, 2024).
2. Hernán MA, Robins JM. Using big data to emulate a target trial when a randomized trial is not available. *Am J Epidemiol*. 2016;183:758-764.
3. Hernán MA, Hsu J, Healy B. A second chance to get causal inference right: a classification of data science tasks. *Chance*. 2019;32:42-49.
4. Cashin AG, Hansford HJ, et al. Transparent reporting of observational studies emulating a target trial: the TARGET statement. *BMJ*. 2025;390:e087179 (also published in *JAMA*, 2025).
5. van der Laan MJ, Rubin D. Targeted maximum likelihood learning. *Int J Biostat*. 2006;2(1).
6. Chernozhukov V, Chetverikov D, Demirer M, et al. Double/debiased machine learning for treatment and structural parameters. *Econom J*. 2018;21:C1-C68.
7. Wager S, Athey S. Estimation and inference of heterogeneous treatment effects using random forests. *J Am Stat Assoc*. 2018;113:1228-1242.
8. Dagan N, Barda N, Kepten E, et al. BNT162b2 mRNA Covid-19 vaccine in a nationwide mass vaccination setting. *N Engl J Med*. 2021;384:1412-1423.
9. Duan T, Rajpurkar P, Laird D, Ng AY, Basu S. Clinical value of predicting individual treatment effects for intensive blood pressure therapy. *Circ Cardiovasc Qual Outcomes*. 2019;12:e005010.
10. Feuerriegel S, Frauen D, Melnychuk V, et al. Causal machine learning for predicting treatment outcomes. *Nat Med*. 2024;30:958-968.
11. Regulation (EU) 2025/327 of the European Parliament and of the Council on the European Health Data Space. *Official Journal of the European Union*. 2025.
