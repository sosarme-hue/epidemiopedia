---
title: Causation and the Bradford Hill criteria
desc: How epidemiology decides that an association is causal: Bradford Hill's nine viewpoints (1965), Rothman's sufficient-component cause model, the counterfactual approach, a worked example with smoking and lung cancer, common errors and typical exam questions.
img: concep-causalidad-y-criterios-de-b
img_alt: Portrait of Sir Austin Bradford Hill
img_pie: Moving from an association to a cause means ruling out chance, bias and confounding and weighing the evidence as a whole.
health: si
grupo: Foundations
rel: conceptos-y-metodos/correlacion-no-es-causalidad, conceptos-y-metodos/confusion-y-modificacion-del-efecto, conceptos-y-metodos/riesgo-relativo, personajes/richard-doll-y-austin-bradford-hill, enfermedades/tabaquismo, conceptos-y-metodos/piramide-de-la-evidencia-y-grade
---
**In brief**

- **What it measures:** Whether an observed association between an exposure and a disease is likely to be **causal**, that is, whether changing the exposure would change the frequency of the disease.
- **How it is calculated:** There is no single formula. First the association is measured (relative risk, odds ratio) and chance, bias and confounding are ruled out; then the body of evidence is weighed using Bradford Hill's nine viewpoints.
- **How it is interpreted:** No criterion except **temporality** (the cause precedes the effect) is either essential or sufficient; the more are met, and the better the studies, the stronger the inference.
- **Common errors:** Using the criteria as a scored checklist, mistaking correlation for causation and thinking that "cause" means that everyone exposed falls ill.

## What a cause is in epidemiology

In epidemiology, a **cause** is a factor that, if it were changed, would change the frequency of disease in a population. It does not need to be necessary (almost none is), nor does everyone exposed have to fall ill: many people smoke all their lives without developing lung cancer, and some people who never smoked do develop it. Tobacco is still a cause, because it **multiplies the probability**.

There are three complementary ways of thinking about causation:

| Model | Core idea | Contribution |
|---|---|---|
| **Henle-Koch postulates** (19th century) | One microorganism, one disease | Useful for infections; fail with carriers, multiple causes and chronic diseases |
| **Sufficient-component causes** (Rothman, 1976) | Each case occurs when a "pie" of component causes is completed | Explains multicausality and interaction; no component cause acts alone |
| **Counterfactual or potential outcomes** (Hernán and Robins) | Compare what happened with what would have happened without the exposure | Underpins the randomised trial and causal inference methods for observational data |

Rothman's model has a practical consequence: **the attributable fractions for different causes can add up to more than 100%**, because the same case can be prevented by removing any one of its components (see [attributable risk and attributable fraction](../riesgo-atribuible-y-fraccion-atribuible/)).

## Before the criteria: chance, bias and confounding

Faced with an association, the first question is not "is it causal?" but "is it real?":

1. **Chance**: could it be due to sampling variability? Assessed with [confidence intervals and p-values](../intervalos-de-confianza-y-valor-p/).
2. **Bias**: errors in how participants were selected or exposure was measured? See [bias in epidemiology](../sesgos-en-epidemiologia/).
3. **Confounding**: does a third factor associated with both exposure and disease explain the relationship? See [confounding and effect modification](../confusion-y-modificacion-del-efecto/).
4. **Reverse causation**: is it the disease that leads to the exposure? (For example, people who stop drinking because they are already ill.)

Only when these explanations seem unlikely does it make sense to apply the criteria.

## Bradford Hill's nine viewpoints

In 1965, **Austin Bradford Hill** gave a lecture at the Royal Society of Medicine entitled "The environment and disease: association or causation?", in which he proposed nine **viewpoints** (not "criteria") for moving from association to causation. He did so after his work with Richard Doll on smoking ([Richard Doll and Austin Bradford Hill](../../personajes/richard-doll-y-austin-bradford-hill/)).

| Viewpoint | Question | Smoking example | Limitation |
|---|---|---|---|
| **1. Strength** | Is the relative risk large? | Hill cited lung cancer death rates 9-10 times higher in smokers and 20-30 times higher in heavy smokers | Weak associations can be causal (passive smoking) |
| **2. Consistency** | Is it repeated across studies, places and designs? | Dozens of studies in several countries | All studies may share the same bias |
| **3. Specificity** | One cause, one effect? | Smoking causes many diseases | The weakest criterion |
| **4. Temporality** | Does exposure precede the effect? | The habit starts decades before the tumour | **The only essential one** |
| **5. Biological gradient** | More dose, more risk? | More cigarettes a day, more risk | There may be thresholds or J-shaped curves |
| **6. Plausibility** | Does it make biological sense? | Carcinogens identified in smoke | Depends on the knowledge of the time |
| **7. Coherence** | Does it fit what is known about the disease? | Consumption and mortality rose in parallel, decades apart | Lack of coherence does not exclude a cause |
| **8. Experiment** | Does removing the exposure lower the risk? | Risk falls after stopping smoking | Not always ethical or feasible |
| **9. Analogy** | Are there similar proven causes? | Other inhaled carcinogens | Highly subjective |

Hill warned that **none of his viewpoints provides indisputable evidence** and none is a *sine qua non*. Today it is accepted that only **temporality** is necessary. He also added an often-forgotten point: the decision to act depends on what is at stake; withdrawing a drug suspected of a serious effect may need less evidence than banning a staple food.

## Worked example (made-up example data)

A cohort follows 20,000 men for 10 years. Lung cancer deaths are recorded by cigarette consumption:

| Consumption | Person-years | Deaths | Rate per 100,000 person-years | RR vs non-smokers |
|---|---|---|---|---|
| Non-smokers | 60,000 | 6 | 6 / 60,000 × 100,000 = **10** | 1 (reference) |
| 1-14 a day | 60,000 | 36 | 36 / 60,000 × 100,000 = **60** | 60 / 10 = **6** |
| 15-24 a day | 50,000 | 60 | 60 / 50,000 × 100,000 = **120** | 120 / 10 = **12** |
| 25 or more a day | 30,000 | 60 | 60 / 30,000 × 100,000 = **200** | 200 / 10 = **20** |

Step by step:

1. **Strength**: the RR in the heaviest group is 20; an unmeasured confounder would have to be 20 times more common in smokers to explain it, which is highly unlikely.
2. **Gradient**: the RR rises from 6 to 12 to 20 as the dose increases.
3. **Temporality**: the cohort design measures exposure before the outcome.
4. **Impact**: the [attributable risk](../riesgo-atribuible-y-fraccion-atribuible/) in heavy smokers is 200 − 10 = 190 deaths per 100,000 person-years; the attributable fraction in the exposed is (20 − 1) / 20 = **95%**.

See also [relative risk](../riesgo-relativo/) and [cohort studies](../estudios-de-cohortes/).

## Historical and recent examples

- **Smoking and lung cancer.** Doll and Hill's case-control study (1950) and the British doctors cohort, followed for 50 years, showed that smokers died on average about **10 years earlier** and that stopping at 30 avoided almost all the excess risk (Doll and colleagues, *BMJ*, 2004). See [smoking](../../enfermedades/tabaquismo/).
- **Cholera and water.** [John Snow](../../personajes/john-snow/) argued for waterborne transmission in 1854 without knowing the agent: biological plausibility is not always available at first.
- **Toxic oil syndrome (Spain, 1981).** The link between consumption of denatured rapeseed oil and the disease was established on epidemiological grounds (temporality, distribution of cases, withdrawal of the product) before the exact toxin was identified. See [toxic oil syndrome](../../brotes-y-pandemias/sindrome-del-aceite-toxico-1981/).
- **Zika virus and microcephaly.** In 2016, Rasmussen and colleagues (*NEJM*) reviewed the evidence using teratogenicity and Hill criteria and concluded that Zika causes microcephaly and other birth defects. See [Zika and microcephaly](../../brotes-y-pandemias/zika-y-microcefalia-2015-2016/).
- **Burden of disease.** The GBD 2021 study (*Lancet*, 2024) assessed 88 risk factors and added a **strength-of-evidence rating** to each exposure-outcome pair, a modern way of systematising causal judgement.

## Causation today

- **Causal diagrams (DAGs)**: draw the assumed relationships between variables and help decide what to adjust for and what not to.
- **Mendelian randomisation**: uses genetic variants as "natural experiments".
- **Triangulation**: compares results from designs with different biases; if they agree, the inference is stronger.
- **GRADE**: the certainty of observational evidence can be upgraded if the effect is large or there is a dose-response gradient (see [evidence hierarchy and GRADE](../piramide-de-la-evidencia-y-grade/)).

## Common errors (in the press too)

- **"Linked to" presented as "causes"**: the most common headline error ([correlation is not causation](../correlacion-no-es-causalidad/)).
- **Counting criteria as points**: Hill proposed no score; it is an overall judgement.
- **Demanding specificity**: one factor can cause many diseases.
- **Thinking a weak association cannot be causal**, or that a strong one always is.
- **Ignoring reverse causation** and [confounding](../confusion-y-modificacion-del-efecto/).
- **Demanding a known mechanism** before acting: Snow and the toxic oil syndrome show otherwise.

**Important:** in epidemiology, "cause" means that it raises the probability in the population, not that it will happen to a particular person.

## Typical exam questions

**1. Which Bradford Hill criterion is considered essential?** **Temporality**: the exposure must precede the effect.

**2. In a cohort, incidence is 40 per 1,000 in the exposed and 10 per 1,000 in the unexposed. Which criterion does this support and what is its value?** **Strength of association**: RR = 40 / 10 = **4**.

**3. A study finds that risk increases with the dose of exposure. Which criterion is met?** **Biological gradient** (dose-response relationship).

## Sources

1. Hill AB. The environment and disease: association or causation? *Proc R Soc Med*. 1965;58(5):295-300.
2. Rothman KJ. Causes. *Am J Epidemiol*. 1976;104(6):587-592.
3. Hernán MA, Robins JM. *Causal Inference: What If*. Boca Raton: Chapman & Hall/CRC; 2020 (revised online version, 2024).
4. Celentano DD, Szklo M, Farag YMK. *Gordis Epidemiology*. 7th ed. Philadelphia: Elsevier; 2024.
5. Doll R, Peto R, Boreham J, Sutherland I. Mortality in relation to smoking: 50 years' observations on male British doctors. *BMJ*. 2004;328(7455):1519.
6. Rasmussen SA, Jamieson DJ, Honein MA, Petersen LR. Zika virus and birth defects: reviewing the evidence for causality. *N Engl J Med*. 2016;374(20):1981-1987.
7. Fedak KM, Bernal A, Capshaw ZA, Gross S. Applying the Bradford Hill criteria in the 21st century: how data integration has changed causal inference in molecular epidemiology. *Emerg Themes Epidemiol*. 2015;12:14.
8. GBD 2021 Risk Factors Collaborators. Global burden and strength of evidence for 88 risk factors in 204 countries and 811 subnational locations, 1990-2021: a systematic analysis for the Global Burden of Disease Study 2021. *Lancet*. 2024;403(10440):2162-2203.
