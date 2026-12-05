---
title: Correlation is not causation
desc: Two things varying together does not mean one causes the other. What a correlation is, how the r coefficient is calculated, the alternative explanations (chance, bias, confounding, reverse causation and the ecological fallacy) and how a causal conclusion is reached.
img: concep-correlacion-no-es-causalida
img_alt: Stork nest on a rooftop
img_pie: A cloud of aligned points shows that two variables move together, not why they do.
health: si
grupo: Error and validity
rel: conceptos-y-metodos/causalidad-y-criterios-de-bradford-hill, conceptos-y-metodos/confusion-y-modificacion-del-efecto, conceptos-y-metodos/estudios-ecologicos, conceptos-y-metodos/ensayos-clinicos-aleatorizados, vacunas/mitos-sobre-las-vacunas
---
**In brief**

- **What it measures:** A **correlation** measures how much two variables vary together. It does **not** say whether one causes the other.
- **How it is calculated:** Pearson's coefficient, r = Σ[(x − mean x)(y − mean y)] / √[Σ(x − mean x)² × Σ(y − mean y)²], ranges from −1 to +1; 0 means no linear relationship.
- **How it is interpreted:** Faced with an association, chance, bias, confounding and reverse causation must be ruled out before talking about cause; then the evidence as a whole is weighed with criteria such as Bradford Hill's.
- **Common mistakes:** Headlines such as "X cuts the risk of Y" based on an observational study; applying to individuals what was seen when comparing countries; mistaking a high r for a large effect.

## What a correlation is

Two variables are **correlated** when, as one rises, the other tends to rise (positive correlation) or fall (negative correlation). In epidemiology we more often speak of **association**: the frequency of an outcome differs between exposed and unexposed people, measured with a [relative risk](../riesgo-relativo/) or an [odds ratio](../odds-ratio/). The idea is the same: **statistical association is not the same as a causal relationship**.

It is one of the ideas this encyclopaedia repeats most often. Almost every health story that is later debunked starts by skipping this step.

## How the correlation coefficient is calculated (invented example)

Over four months, ice-cream sales (in thousands) and drownings are recorded in a coastal province:

| Month | Ice creams (x) | Drownings (y) | x − 2.5 | y − 4.5 | Product |
|---|---|---|---|---|---|
| March | 1 | 2 | −1.5 | −2.5 | 3.75 |
| May | 2 | 4 | −0.5 | −0.5 | 0.25 |
| June | 3 | 5 | 0.5 | 0.5 | 0.25 |
| August | 4 | 7 | 1.5 | 2.5 | 3.75 |

Means: x = 2.5; y = 4.5.

1. Sum of products: 3.75 + 0.25 + 0.25 + 3.75 = **8**.
2. Σ(x − mean)² = 2.25 + 0.25 + 0.25 + 2.25 = **5**.
3. Σ(y − mean)² = 6.25 + 0.25 + 0.25 + 6.25 = **13**.
4. r = 8 / √(5 × 13) = 8 / √65 = 8 / 8.06 = **0.99**.

An almost perfect correlation. Yet banning ice cream would not prevent a single drowning: both variables depend on **heat** (more swimming, more ice cream). It is a [confounder](../confusion-y-modificacion-del-efecto/). If we compare only days with the same temperature, the relationship disappears.

| Value of r | Usual reading |
|---|---|
| 0 | No linear relationship (there may be a non-linear one) |
| ±0.1 to ±0.3 | Weak |
| ±0.3 to ±0.7 | Moderate |
| ±0.7 to ±1 | Strong |

r² (here 0.98) is the proportion of the variability in y statistically "explained" by x, not caused by it.

## The alternative explanations

Faced with an association between A and B, before concluding that A causes B we need to rule out:

| Explanation | What happens | Example |
|---|---|---|
| **Chance** | The association appears by luck, especially when many are tested | If 100 non-existent relationships are tested, about 5 will have p < 0.05 |
| **[Bias](../sesgos-en-epidemiologia/)** | Error in selection or measurement | Recall bias in case-control studies |
| **[Confounding](../confusion-y-modificacion-del-efecto/)** | A third factor causes both A and B | Heat → ice cream and drownings |
| **Reverse causation** | B causes A | People who stop drinking because of illness raise the mortality of "non-drinkers" |
| **Ecological fallacy** | What holds for groups does not hold for individuals | Countries with more chocolate and more Nobel prizes |
| **Regression to the mean** | Extreme values tend to normalise on their own | A drug "lowers" the blood pressure of someone measured on a bad day |

### Chocolate and Nobel prizes

In 2012 the cardiologist Franz Messerli published, half in jest, a strong correlation (r close to 0.8) in the *NEJM* between chocolate consumption per head and Nobel laureates per head in different countries. It was an exercise to illustrate the pitfalls of [ecological studies](../estudios-ecologicos/): a country's wealth explains both chocolate and research, and nothing in the data said whether the laureates ate chocolate. In the same vein, a teaching article from 2000 showed that in Europe the number of stork pairs correlated with the birth rate.

### When causation runs backwards

Studies that found higher mortality among non-drinkers than among moderate drinkers of [alcohol](../../enfermedades/alcohol/) included among the non-drinkers people who had stopped drinking **because they were already ill** (the "sick quitter"). Something similar happens with weight: weight loss due to serious illness makes thinness look more dangerous than it is.

## When the correlation did turn out to be a cause

Correlation is not causation, but it is often the **first clue** to a cause. John Snow's link between one company's water and cholera ([Broad Street, 1854](../../brotes-y-pandemias/el-colera-de-broad-street-1854/)), or the link found by [Doll and Hill](../../personajes/richard-doll-y-austin-bradford-hill/) between smoking and lung cancer, were observational associations. How did we get from association to cause?

- With **better designs**: prospective cohorts, [randomised controlled trials](../ensayos-clinicos-aleatorizados/) where ethical, natural experiments.
- By weighing the **totality of the evidence** with the [Bradford Hill criteria](../causalidad-y-criterios-de-bradford-hill/) (1965): strength, consistency, temporality, biological gradient, plausibility, coherence, experiment, analogy and specificity. Only **temporality** (the cause precedes the effect) is essential.
- With **causal inference** methods: causal diagrams, target trial emulation (TARGET guideline, 2025), instrumental variables and **Mendelian randomisation**, which uses genetic variants as a "natural randomisation" of an exposure.

## The lesson from trials

Several very solid observational associations were not confirmed when trials were carried out:

| Observational association | Trial | Result |
|---|---|---|
| Menopausal hormone therapy protects against heart attack | Women's Health Initiative (2002) | Coronary events increased |
| High vitamin D protects against cancer and heart attack | VITAL (2019) | Supplements did not reduce invasive cancer or major cardiovascular events |
| Beta-carotene protects against lung cancer | ATBC (1994) and CARET (1996) | More lung cancer in supplemented smokers |

In each case the most likely explanation is **lifestyle confounding**: people who take supplements or preventive treatments tend to look after themselves better (the "healthy user" effect).

## The MMR vaccine and autism

The false claim that the [MMR vaccine](../../vacunas/vacuna-triple-virica/) causes autism grew out of a series of 12 children published in 1998 and retracted in 2010 for fraud. That autism is often diagnosed at an age close to vaccination is a **temporal coincidence**, not a cause. Large cohorts have ruled it out: the largest, of 657,461 Danish children (Hviid and colleagues, *Annals of Internal Medicine*, 2019), found no increased risk in vaccinated children (HR 0.93). More in [vaccine myths](../../vacunas/mitos-sobre-las-vacunas/).

**Important**: that something happens **after** a vaccine, a medicine or an exposure does not prove it was the cause (*post hoc ergo propter hoc*). Pharmacovigilance compares the observed frequency with the **expected** frequency in the population.

## Common mistakes in the media

- "**Eating X cuts the risk of Y**" based on an observational study: the correct wording is "people who eat X have less Y".
- Presenting only the relative risk, without the absolute risk.
- Using an ecological study (countries, regions) to say something about individuals.
- Ignoring multiple comparisons: if 50 foods are analysed, one will come out "significant".

See [risk communication](../../vigilancia-y-control/comunicacion-de-riesgos/) and [why one study says one thing and another the opposite](../../preguntas-frecuentes/por-que-un-estudio-dice-una-cosa-y-otro-la-contraria/).

## Typical exam questions

**1. An ecological study shows that countries with higher fat intake have more bowel cancer. What error is made if we conclude that each person who eats fat is at higher risk?** Answer: the **ecological fallacy**.

**2. Does r = 0.9 between two variables prove causation?** Answer: **no**; it shows a strong linear relationship that may be due to confounding, bias, chance or reverse causation.

**3. Which Bradford Hill criterion is essential?** Answer: **temporality**.

## Sources

1. Celentano DD, Szklo M, Farag YMK. *Gordis Epidemiology*. 7th ed. Philadelphia: Elsevier; 2024.
2. Hernán MA, Robins JM. *Causal Inference: What If*. Boca Raton: Chapman & Hall/CRC; 2020 (online revision 2024).
3. Cashin AG, Hansford HJ, Hernán MA, et al. Transparent reporting of observational studies emulating a target trial: the TARGET statement. *JAMA*. 2025;334(12):1084-1093.
4. Hill AB. The environment and disease: association or causation? *Proc R Soc Med*. 1965;58(5):295-300.
5. Messerli FH. Chocolate consumption, cognitive function, and Nobel laureates. *N Engl J Med*. 2012;367(16):1562-1564.
6. Matthews R. Storks deliver babies (p = 0.008). *Teaching Statistics*. 2000;22(2):36-38.
7. Manson JE, Cook NR, Lee IM, et al. Vitamin D supplements and prevention of cancer and cardiovascular disease. *N Engl J Med*. 2019;380(1):33-44.
8. Hviid A, Hansen JV, Frisch M, Melbye M. Measles, mumps, rubella vaccination and autism: a nationwide cohort study. *Ann Intern Med*. 2019;170(8):513-520.
9. Skrivankova VW, Richmond RC, Woolf BAR, et al. Strengthening the reporting of observational studies in epidemiology using Mendelian randomization: the STROBE-MR statement. *JAMA*. 2021;326(16):1614-1621.
