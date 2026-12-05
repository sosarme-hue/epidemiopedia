---
title: Epidemic models (SIR)
desc: How mathematics is used to describe and project an epidemic: the SIR model and its variants (SEIR, SIS, SIRS), its equations in plain language, a step-by-step worked example, what a model can and cannot tell us, and why projections are not prophecies.
img: concep-modelos-epidemiologicos
img_alt: Susceptible, infected and recovered curves from an SIR model
img_pie: In the SIR model the infected curve rises, peaks and falls as susceptible people run out.
health: si
grupo: Infection dynamics
rel: conceptos-y-metodos/numero-reproductivo-basico-y-efectivo, conceptos-y-metodos/inmunidad-de-grupo, calculadoras/simulador-sir-de-una-epidemia, conceptos-y-metodos/cadena-de-transmision, vigilancia-y-control/medidas-no-farmacologicas, brotes-y-pandemias/pandemia-de-covid-19
---
**In brief**

- **What it measures:** An SIR model divides the population into **susceptible (S)**, **infected (I)** and **recovered or removed (R)** people and describes how they move from one group to another. It helps us understand the shape of an epidemic, estimate parameters such as R0 and compare intervention scenarios.
- **How it is calculated:** With two parameters: the transmission rate **β** and the recovery rate **γ** (1/duration of infectiousness). The ratio **R0 = β/γ** decides whether an epidemic occurs (R0 > 1) or not.
- **How it is interpreted:** The peak arrives when the proportion of susceptible people falls to **1/R0**; the epidemic slows because susceptible people run out, but it keeps producing cases after the peak ("overshoot").
- **Common mistakes:** Taking a projection as a prediction, forgetting that parameters change with behaviour and vaccines, and ignoring uncertainty (the bands, not the central line, are the message).

## What an epidemic model is

A **model** is a deliberate simplification of reality that lets us reason with numbers. In infectious disease epidemiology the most widely used are **compartmental models**, which group the population by their status with respect to the infection and use equations to describe movement between states. They are the mathematical translation of the [chain of infection](../cadena-de-transmision/): a susceptible person is infected through contact with an infected person, spends some time transmitting, and then recovers (or dies).

Models have three main uses:

1. **Explaining**: why epidemics rise, peak and fall; why [measles](../../enfermedades/sarampion/) came back every two or three years before the vaccine.
2. **Estimating**: deriving the [basic and effective reproduction number](../numero-reproductivo-basico-y-efectivo/), the [herd immunity](../inmunidad-de-grupo/) threshold or the effect of an intervention from surveillance data.
3. **Projecting scenarios**: "if we do nothing", "if we close schools", "if we vaccinate 70%". They are not predictions of what will happen but answers to "what would happen if…?".

## A little history

| Year | Author | Contribution |
|---|---|---|
| 1760 | Daniel Bernoulli | First mathematical model of a disease: estimated how much smallpox inoculation would increase life expectancy |
| 1911 | Ronald Ross | Malaria model: showed that it is not necessary to eliminate every mosquito to interrupt transmission |
| 1927 | Kermack and McKendrick | Formulated the SIR model and the threshold theorem |
| 1991 | Anderson and May | *Infectious Diseases of Humans*, the modern reference work |
| 2020 | Many groups | Models of the [COVID-19 pandemic](../../brotes-y-pandemias/pandemia-de-covid-19/) that guided policy decisions in real time |

## The SIR model

### The compartments

- **S (susceptible)**: people who can be infected.
- **I (infected and infectious)**: people who can transmit.
- **R (recovered or removed)**: people who no longer transmit and cannot be reinfected (immune or deceased).

The total population is N = S + I + R, assumed to be constant (no births or deaths from other causes during the period studied).

### The equations in plain language

Each day:

- **New infections** = β × S × I / N
- **New recoveries** = γ × I

Therefore:

- Change in S = − β × S × I / N
- Change in I = + β × S × I / N − γ × I
- Change in R = + γ × I

**β** (beta) is the effective contact rate: the average number of contacts per day that would transmit the infection if the other person were susceptible. **γ** (gamma) is the proportion of infected people who recover each day; its inverse, **1/γ**, is the mean duration of the infectious period.

### Three rules that follow

1. **Epidemic threshold.** At the start almost everyone is susceptible (S ≈ N). Infections increase only if β > γ, that is, if **R0 = β/γ > 1**. This is Kermack and McKendrick's "threshold theorem".
2. **Timing of the peak.** Infections stop increasing when the susceptible fraction falls below **1/R0**. At that point the effective reproduction number is Rt = R0 × S/N = 1.
3. **Final size.** Without interventions, the proportion of the population eventually infected (z) satisfies `z = 1 − e^(−R0 × z)`. For R0 = 2, z ≈ 80%; for R0 = 3, z ≈ 94%. This final size **exceeds** the herd immunity threshold (50% and 67%, respectively): the epidemic keeps generating cases after the peak. This is known as **overshoot**.

### Step-by-step worked example

**Example (invented).** A closed population of N = 10,000 people receives 10 imported cases of an infection with β = 0.3 effective contacts per day and an infectious period of 10 days (γ = 0.1).

**Step 1. R0.** R0 = β/γ = 0.3 / 0.1 = **3**. There will be an epidemic.

**Step 2. Day one.**

| | Calculation | Result |
|---|---|---|
| New infections | 0.3 × 9,990 × 10 / 10,000 | ≈ 3 |
| Recoveries | 0.1 × 10 | 1 |
| S on day 1 | 9,990 − 3 | 9,987 |
| I on day 1 | 10 + 3 − 1 | 12 |
| R on day 1 | 0 + 1 | 1 |

Repeating this calculation day by day (as a computer does, or the [SIR epidemic simulator](../../calculadoras/simulador-sir-de-una-epidemia/)) draws the complete curve.

**Step 3. Early growth.** While S ≈ N, infections grow at a rate r = β − γ = 0.2 per day. The **doubling time** is ln 2 / r = 0.693 / 0.2 ≈ **3.5 days**.

**Step 4. Peak.** It arrives when S/N = 1/3, that is, when about 3,333 susceptible people remain. Peak prevalence of infection is approximated by `1 − 1/R0 − ln(R0)/R0` = 1 − 0.333 − 0.366 ≈ **30%**: about 3,000 infectious people at once.

**Step 5. Final size.** z = 1 − e^(−3z) ≈ 0.94: about **9,400 people** infected in the end, compared with the 6,667 that would have sufficed to reach herd immunity (threshold 1 − 1/3 = 67%).

**Step 6. Scenario with intervention.** If [non-pharmaceutical interventions](../../vigilancia-y-control/medidas-no-farmacologicas/) cut β by 40% (to 0.18), R falls to 1.8: the peak is lower and later ("flattening the curve") and the final size falls to ≈ 73%. If, in addition, 50% of the population had been vaccinated beforehand with a fully protective vaccine, effective R = 1.8 × 0.5 = 0.9 < 1: there is no epidemic.

## Model variants

| Model | Compartments | For which infections | What it adds |
|---|---|---|---|
| **SIR** | S → I → R | Measles, rubella, chickenpox (lasting immunity) | The basic skeleton |
| **SEIR** | S → E → I → R | COVID-19, influenza, Ebola | A latent period (E, exposed) in which the person is infected but not yet infectious; slows the epidemic |
| **SIS** | S → I → S | Gonorrhoea, many bacterial infections | No immunity after infection: the disease can become endemic |
| **SIRS** | S → I → R → S | Seasonal influenza, seasonal coronaviruses, RSV | Immunity that wanes over time: recurrent waves |
| **Vector-borne (Ross-Macdonald)** | Humans and mosquitoes | [Malaria](../../enfermedades/malaria/), [dengue](../../enfermedades/dengue/) | Two coupled populations |

Beyond the choice of compartments, models differ in their architecture:

- **Deterministic** (like the classic SIR): the same parameters always give the same result. Useful for large populations.
- **Stochastic**: include chance; essential when cases are few, because an outbreak can die out by chance even when R0 > 1.
- **Age- or contact-structured**: use contact matrices (for example those from the European POLYMOD study of 2008) because children mix more with each other.
- **Agent-based**: simulate individuals one by one; detailed, but with many assumptions.
- **Metapopulation and network models**: several cities linked by travel, or sexual networks in the case of [HIV](../../enfermedades/vih-y-sida/) or [mpox](../../enfermedades/mpox/).

## How to interpret a model

| What the model says | How to read it properly |
|---|---|
| "If nothing is done, there will be X deaths" | It is a counterfactual scenario. If action is taken and it does not happen, the model was **not** wrong: it was useful |
| A central curve with bands | The bands (credible intervals) matter as much as the central line |
| R0 = 3 | A property of the pathogen **in a given population at a given time**, not a biological constant |
| "The peak will come in three weeks" | Very sensitive to changes in β; beyond 2-4 weeks, unreliable |
| Several models disagree | Normal. **Ensembles** (combinations of models) usually forecast better than any single model |

## Common mistakes in interpretation

**Important**: a model is only as good as its assumptions and its data. "All models are wrong, but some are useful", as the phrase attributed to the statistician George Box goes.

- **Confusing projection with prediction.** Imperial College London's Report 9 (16 March 2020) estimated that, with no measures at all, COVID-19 could cause around 510,000 deaths in Great Britain. The measures taken, partly in response to that report, meant this was never tested. That does not make it a "failed prediction". In the UK, modelling advice reached government through the SPI-M-O group, which reported to SAGE.
- **Assuming homogeneous mixing.** The basic SIR assumes anyone can infect anyone. Reality is structured by households, ages and networks; heterogeneity can reduce both the final size and the immunity threshold.
- **Forgetting behaviour.** When people see cases rising, they change what they do; β is not fixed.
- **Fitting to biased data.** Confirmed cases depend on how much testing is done; hence the preference for hospital admissions, deaths, [excess mortality](../exceso-de-mortalidad/) or [wastewater surveillance](../../vigilancia-y-control/vigilancia-de-aguas-residuales/).

## Relationship with other measures

- **[Incubation period and serial interval](../periodo-de-incubacion-e-intervalo-serial/)**: needed to convert the growth rate r into R (with a longer serial interval, the same r implies a larger R).
- **[Epidemic curve](../../vigilancia-y-control/la-curva-epidemica/)**: the data the model tries to reproduce.

## Real examples

- **Malaria, 1911.** Ross showed with his model that reducing mosquitoes below a threshold was enough to interrupt transmission, an idea that underpins vector control.
- **COVID-19 in Europe, 2020.** Flaxman and colleagues (*Nature*, 2020) used a semi-mechanistic model to estimate that the non-pharmaceutical interventions of spring 2020 averted around 3.1 million deaths in 11 European countries up to 4 May. The figure depends on the model and has been debated.
- **Real-time forecasting.** Since November 2023 the ECDC has coordinated **RespiCast**, a European respiratory disease forecasting hub that combines models from different teams into an *ensemble* with 1- to 4-week horizons, and **RespiCompass**, for longer-term scenarios, which in the 2024-2025 season modelled the burden of COVID-19 and [influenza](../../enfermedades/gripe/) in people aged 65 and over. Its predecessor, the European COVID-19 Forecast Hub, showed that the ensemble outperformed most individual models (Sherratt et al., *eLife*, 2023).

## Typical exam questions

**1. In an SIR model with β = 0.4/day and an infectious period of 5 days, what is R0?** γ = 1/5 = 0.2; R0 = 0.4 / 0.2 = 2.

**2. When does an SIR epidemic peak without interventions?** When the susceptible fraction is 1/R0 (Rt = 1). For R0 = 2, when half the population remains susceptible.

**3. Which model would you choose for an infection that confers no immunity, such as gonorrhoea?** An SIS model, in which recovered people become susceptible again; it tends towards an endemic equilibrium.

## Sources

1. Kermack WO, McKendrick AG. A contribution to the mathematical theory of epidemics. *Proc R Soc Lond A*. 1927;115(772):700-721.
2. Anderson RM, May RM. *Infectious Diseases of Humans: Dynamics and Control*. Oxford: Oxford University Press; 1991.
3. Vynnycky E, White RG. *An Introduction to Infectious Disease Modelling*. Oxford: Oxford University Press; 2010.
4. Celentano DD, Szklo M. *Gordis Epidemiology*. 7th ed. Philadelphia: Elsevier; 2024.
5. Ferguson NM, Laydon D, Nedjati-Gilani G, et al. Report 9: Impact of non-pharmaceutical interventions (NPIs) to reduce COVID-19 mortality and healthcare demand. London: Imperial College COVID-19 Response Team; 16 March 2020.
6. Flaxman S, Mishra S, Gandy A, et al. Estimating the effects of non-pharmaceutical interventions on COVID-19 in Europe. *Nature*. 2020;584:257-261.
7. Sherratt K, Gruson H, et al. [Predictive performance of multi-model ensemble forecasts of COVID-19 across European nations](https://www.ncbi.nlm.nih.gov/pmc/articles/PMC10238088/). *eLife*. 2023;12:e81916.
8. European Centre for Disease Prevention and Control. [The European Respiratory Diseases Forecasting Hub (RespiCast)](https://ecdc.europa.eu/en/publications-data/european-respiratory-diseases-forecasting-hub-respicast). Stockholm: ECDC; launched November 2023.
9. European Centre for Disease Prevention and Control. [RespiCompass: European Respiratory Diseases Scenario Modelling Hub, 2024-2025 scenario round](https://respicompass.ecdc.europa.eu/background). Stockholm: ECDC; 2024.
