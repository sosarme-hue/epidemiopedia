---
title: Confounding and effect modification
desc: Confounding is a mixing of effects that must be removed; effect modification is a real difference between groups that must be described. Definitions, worked examples with Mantel-Haenszel, Simpson's paradox and the classic case of asbestos and smoking.
img: concep-confusion-y-modificacion-de
img_alt: Cup of coffee and cigarettes
img_pie: A confounder opens an alternative path between exposure and outcome.
health: si
grupo: Error and validity
rel: conceptos-y-metodos/sesgos-en-epidemiologia, conceptos-y-metodos/correlacion-no-es-causalidad, conceptos-y-metodos/estandarizacion-de-tasas, conceptos-y-metodos/riesgo-relativo, conceptos-y-metodos/ensayos-clinicos-aleatorizados, calculadoras/calculadora-de-tabla-2-2
---
**In brief**

- **What it measures:** **Confounding** is the distortion of an association by a third variable related to both exposure and outcome. **Effect modification** (interaction) means that the real size of an association changes according to another variable, such as age or sex.
- **How it is calculated:** The crude measure is compared with stratum-specific measures and with the adjusted measure (Mantel-Haenszel, regression). If the strata are similar to each other but different from the crude, there is confounding; if they differ from one another, there is effect modification.
- **How it is interpreted:** Confounding is **controlled** and the adjusted measure is reported; effect modification is **described** and stratum-specific measures are reported.
- **Common mistakes:** Adjusting for an intermediate variable or a collider; believing that adjustment removes all confounding; giving a single average measure when the effect varies widely between groups.

## What confounding is

A **confounder** (confounding factor) is a factor that mixes its effect with that of the exposure under study, so that the observed association does not reflect the causal effect. Classically it must meet three conditions:

1. Be **associated with the exposure** in the study population.
2. Be a **cause (or a marker of a cause) of the outcome**, including among the unexposed.
3. **Not be an intermediate step** on the causal pathway between exposure and outcome.

The textbook example: coffee drinkers have more lung cancer. Not because coffee causes it, but because in many populations heavier coffee drinkers also smoke more. [Smoking](../../enfermedades/tabaquismo/) is associated with coffee and causes lung cancer: it is a confounder. Modern causal epidemiology represents this with **causal diagrams (DAGs)**: confounding is an open "back-door path" between exposure and outcome that has to be blocked.

Confounding can **create** an association that does not exist, **hide** a real one, **exaggerate** it or even **reverse its direction**. It is the main reason why [correlation is not causation](../correlacion-no-es-causalidad/).

## Worked example of confounding (invented example)

A cohort of 10,000 people is followed for ten years to study coffee and lung cancer.

**Crude table** (ignoring smoking):

| | Cases | Total | Risk |
|---|---|---|---|
| Coffee drinkers | 82 | 5,000 | 1.64% |
| Non-drinkers | 28 | 5,000 | 0.56% |

Crude RR = 0.0164 / 0.0056 = **2.93**.

**Stratified by smoking:**

| Stratum | Coffee: cases/total | No coffee: cases/total | RR |
|---|---|---|---|
| Smokers | 80/4,000 (2%) | 20/1,000 (2%) | **1.0** |
| Non-smokers | 2/1,000 (0.2%) | 8/4,000 (0.2%) | **1.0** |

Within each stratum coffee does not change the risk. The crude association arose because 80% of coffee drinkers smoked, compared with 20% of non-drinkers.

**Mantel-Haenszel adjusted RR:**

RR(MH) = Σ [a × N0 / T] / Σ [c × N1 / T]

where, in each stratum, a = exposed cases, c = unexposed cases, N1 = total exposed, N0 = total unexposed and T = stratum total.

- Smokers: a × N0 / T = 80 × 1,000 / 5,000 = 16; c × N1 / T = 20 × 4,000 / 5,000 = 16.
- Non-smokers: 2 × 4,000 / 5,000 = 1.6; 8 × 1,000 / 5,000 = 1.6.
- RR(MH) = (16 + 1.6) / (16 + 1.6) = **1.0**.

A widely used rule of thumb: if the adjusted measure differs from the crude by more than 10%, the variable is a relevant confounder. You can work through each stratum with the [2×2 table calculator](../../calculadoras/calculadora-de-tabla-2-2/).

## Simpson's paradox: a real case

Extreme confounding can reverse an association. In 1986 Charig and colleagues compared two techniques for removing kidney stones in the *BMJ*:

| Stone size | Open surgery (A) | Percutaneous nephrolithotomy (B) |
|---|---|---|
| Small | 81/87 (93%) | 234/270 (87%) |
| Large | 192/263 (73%) | 55/80 (69%) |
| **Total** | 273/350 (**78%**) | 289/350 (**83%**) |

Technique A was more successful for small **and** large stones, yet less successful overall. Why? Because A was used mostly for large, more difficult stones. Stone size is the confounder (here, **confounding by indication**, very common in studies of treatments using routine clinical data).

## How confounding is controlled

| Stage | Method | Comment |
|---|---|---|
| Design | **Randomisation** | Balances known and unknown confounders; the great strength of the [randomised controlled trial](../ensayos-clinicos-aleatorizados/) |
| Design | **Restriction** | Studying only non-smokers, for example; limits generalisability |
| Design | **Matching** | Common in [case-control studies](../estudios-de-casos-y-controles/); requires a matched analysis |
| Analysis | **Stratification** and Mantel-Haenszel | Transparent, useful with few variables |
| Analysis | **[Standardisation](../estandarizacion-de-tasas/)** | Classic way to compare rates in populations with different age structures |
| Analysis | **Multivariable regression** | Adjusts for many variables at once |
| Analysis | **Propensity scores**, inverse probability weighting | Useful in studies of treatments using health records |
| Analysis | **Instrumental variables**, Mendelian randomisation | Attempt to deal with unmeasured confounding too, under strong assumptions |

**Important**: adjustment only corrects confounding **by variables that were measured, and measured well**. There is almost always **residual confounding** (poorly measured variables, such as "smoker yes/no" instead of pack-years) and confounding by unmeasured factors. Moreover, adjusting for a variable on the causal pathway (a **mediator**) or for a common effect of exposure and outcome (a **collider**) can **introduce** bias rather than remove it.

## What effect modification is

**Effect modification** is present when the effect of an exposure genuinely differs according to the values of a third variable. It is not an error to be removed but **valuable information**: it tells us whom an exposure harms most, or whom an intervention benefits most.

It depends on the scale:

- **Multiplicative scale:** compares the stratum-specific relative risks.
- **Additive scale:** compares risk differences. For public health this is the most relevant, because it shows **how many cases** would be prevented by acting in each group (see [attributable risk](../riesgo-atribuible-y-fraccion-atribuible/)).

### A classic case: asbestos and smoking

In the cohort of insulation workers studied by Hammond, Selikoff and Seidman (published in 1979), lung cancer mortality compared with non-smokers without asbestos exposure was approximately:

| Group | Approximate RR |
|---|---|
| Neither asbestos nor smoking | 1 (reference) |
| Asbestos only | ~5 |
| Smoking only | ~11 |
| Asbestos and smoking | ~53 |

If the effects simply **added up** (additive scale), we would expect 1 + 4 + 10 ≈ 15. The observed ~53 is closer to the product (5 × 11 ≈ 55): there is strong **interaction on the additive scale** (synergy), though little on the multiplicative scale. The relative excess risk due to interaction (RERI) = RR11 − RR10 − RR01 + 1 ≈ 53 − 5 − 11 + 1 = **38**. The practical consequence: stopping smoking prevents far more cancers in people exposed to asbestos, a central argument in [occupational health](../../prevencion-y-salud-publica/salud-laboral/).

### Worked example of effect modification (invented example)

A vaccine is evaluated by age. In people under 65, the risk of hospital admission is 2% in the unvaccinated and 0.4% in the vaccinated (RR = 0.2; efficacy 80%). In those over 65, 6% versus 3% (RR = 0.5; efficacy 50%). Age **modifies** relative efficacy; a single overall RR would hide the fact that the vaccine protects older people less. On the additive scale, however, it prevents 1.6 admissions per 100 younger people vaccinated and 3 per 100 older people: in absolute terms, older people benefit more. This is what is seen with the [influenza vaccine](../../vacunas/vacuna-de-la-gripe/) and in [vaccine efficacy and effectiveness](../../vacunas/eficacia-y-efectividad-vacunal/).

## How to tell them apart

| | Confounding | Effect modification |
|---|---|---|
| What it is | Bias: a mixing of effects | A real biological or social phenomenon |
| Stratum-specific measures | Similar to each other, different from the crude | Different from each other |
| What to do | Control it and report the adjusted measure | Describe it and report each stratum's measure |
| Scale-dependent | No | Yes (additive or multiplicative) |
| Can both occur together? | Yes: one variable can be both a confounder and a modifier | |

A difference between strata may be due to **chance**, especially when subgroups are small. That is why tests for interaction should be **planned in advance**, and post hoc subgroup analyses interpreted with great caution.

## Common mistakes, including in the media

- "**The results were adjusted for age and sex, so the link is causal**": confounding by smoking, income or physical activity may remain.
- "**It works in women but not in men**", based on a small subgroup: it may be chance.
- Presenting only relative risks by group and forgetting absolute risk: **a relative risk without the absolute risk tells you nothing**.
- Mixing up confounding and [selection bias](../sesgos-en-epidemiologia/): both threaten internal validity, but they are prevented differently.

## Relationship with other measures

Confounding affects every measure of association: [relative risk](../riesgo-relativo/), [odds ratio](../odds-ratio/) or [hazard ratio](../hazard-ratio-y-analisis-de-supervivencia/). In [ecological studies](../estudios-ecologicos/) it is particularly hard to control. The [Bradford Hill criteria](../causalidad-y-criterios-de-bradford-hill/) are applied once confounding has reasonably been ruled out.

## Typical exam questions

**1. The crude RR is 2.5; the age-stratified RRs are 1.1 and 1.2. What is going on?** Answer: age is a **confounder**; report the adjusted RR (~1.15).

**2. The RR is 1.2 in non-smokers and 4.0 in smokers, and the crude RR is 2.3. What should be reported?** Answer: there is **effect modification** by smoking; report both RRs separately, not an average.

**3. Which design method also controls for unknown confounders?** Answer: **randomisation**.

## Sources

1. Celentano DD, Szklo M, Farag YMK. *Gordis Epidemiology*. 7th ed. Philadelphia: Elsevier; 2024.
2. Hernán MA, Robins JM. *Causal Inference: What If*. Boca Raton: Chapman & Hall/CRC; 2020 (online revision 2024).
3. Cashin AG, Hansford HJ, Hernán MA, et al. Transparent reporting of observational studies emulating a target trial: the TARGET statement. *JAMA*. 2025;334(12):1084-1093 (also published in *BMJ*. 2025;390:e087179).
4. Higgins JPT, Morgan RL, Rooney AA, et al. A tool to assess risk of bias in non-randomized follow-up studies of exposure effects (ROBINS-E). *Environ Int*. 2024;186:108602.
5. Lash TL, VanderWeele TJ, Haneuse S, Rothman KJ. *Modern Epidemiology*. 4th ed. Philadelphia: Wolters Kluwer; 2021.
6. Charig CR, Webb DR, Payne SR, Wickham JE. Comparison of treatment of renal calculi by open surgery, percutaneous nephrolithotomy, and extracorporeal shockwave lithotripsy. *BMJ*. 1986;292:879-882.
7. Hammond EC, Selikoff IJ, Seidman H. Asbestos exposure, cigarette smoking and death rates. *Ann N Y Acad Sci*. 1979;330:473-490.
8. Mantel N, Haenszel W. Statistical aspects of the analysis of data from retrospective studies of disease. *J Natl Cancer Inst*. 1959;22:719-748.
9. Knol MJ, VanderWeele TJ. Recommendations for presenting analyses of effect modification and interaction. *Int J Epidemiol*. 2012;41(2):514-520.
