---
title: SIR epidemic simulator
desc: Simulate how an epidemic grows, peaks and burns out with the SIR model. Change R0, the length of the infectious period or the proportion already immune and see what happens to the peak and to the total number infected.
img: calcul-simulador-sir-de-una-epidem
img_alt: Spreadsheet with an SIR epidemic model
img_pie: The SIR model splits the population into three compartments and follows them day by day.
health: si
grupo: Tools
rel: conceptos-y-metodos/modelos-epidemiologicos, conceptos-y-metodos/numero-reproductivo-basico-y-efectivo, calculadoras/calculadora-de-inmunidad-de-grupo, vigilancia-y-control/la-curva-epidemica, vigilancia-y-control/medidas-no-farmacologicas
---
**In brief**

- **What it is for:** To see, with a simple model, how an epidemic of an infection that leaves immunity unfolds, and how the peak and the final size change when transmission changes.
- **What data you need:** Population size, initial number infected, the [basic reproduction number (R0)](../../conceptos-y-metodos/numero-reproductivo-basico-y-efectivo/), the mean length of the infectious period and, optionally, the proportion already immune at the start.
- **How to read the result:** Three curves: susceptible (S), infected (I) and recovered (R). Look at the height and timing of the I peak and at the final percentage in R.
- **Watch out for:** It is a teaching model, not a forecast. It assumes a homogeneous, randomly mixing population with no behaviour change and no waning immunity.

## What it is for

The **SIR** model (susceptible, infected, recovered) is the starting point of [epidemic models](../../conceptos-y-metodos/modelos-epidemiologicos/). Kermack and McKendrick formulated it in 1927, and it explains three ideas that the [COVID-19](../../enfermedades/covid-19/) pandemic made famous: why an epidemic grows exponentially at first, why it peaks even if nobody does anything, and why **"flattening the curve"** greatly eases the pressure on hospitals.

## Formulae

The population (N) is split into three compartments. Each day:

- dS/dt = −β · S · I / N
- dI/dt = β · S · I / N − γ · I
- dR/dt = γ · I

| Parameter | Meaning | How it is obtained |
|---|---|---|
| β (beta) | Rate of transmitting contacts per person per day | β = R0 · γ |
| γ (gamma) | Recovery rate | γ = 1 / mean infectious period (days) |
| R0 | Secondary cases per case in a fully susceptible population | R0 = β / γ |
| Rt | Effective reproduction number on day t | Rt = R0 · S(t) / N |

Three results of the model worth knowing:

- **The epidemic grows while Rt > 1.** Infections peak when the susceptible proportion falls to **1/R0**, which is exactly the [herd immunity](../../conceptos-y-metodos/inmunidad-de-grupo/) threshold (1 − 1/R0 immune).
- **Maximum proportion infected at the same time** (with few initial cases): i_max = 1 − (1 + ln R0) / R0.
- **Final size** (proportion ever infected, r): obtained by solving r = 1 − e^(−R0 · r). It has no pencil-and-paper solution; the simulator works it out.

## What data you need

| Input | Example | Comment |
|---|---|---|
| Population (N) | 100,000 | A medium-sized town |
| Initial infected | 10 | A handful is enough |
| R0 | 2.5 | Roughly pandemic influenza or ancestral SARS-CoV-2 |
| Mean infectious period | 5 days | See [incubation period and serial interval](../../conceptos-y-metodos/periodo-de-incubacion-e-intervalo-serial/) |
| Immune at start (%) | 0 | From vaccination or previous infection |

## Worked example

**Example** (made-up data): N = 100,000, 10 initial infected, R0 = 2.5 and an infectious period of 5 days.

1. γ = 1/5 = 0.2 per day.
2. β = R0 · γ = 2.5 · 0.2 = 0.5 per day.
3. The peak comes when S/N = 1/2.5 = 0.40, that is, when 60% are already infected or recovered.
4. i_max = 1 − (1 + ln 2.5) / 2.5 = 1 − (1 + 0.916) / 2.5 = 1 − 0.766 = **0.234**: about **23,400 people infected at once**, around **day 32**.
5. Final size: solving r = 1 − e^(−2.5 r) gives **r ≈ 0.89**: nearly **89%** of the population is eventually infected.

Now suppose [non-pharmaceutical interventions](../../vigilancia-y-control/medidas-no-farmacologicas/) halve contacts from the start (effective R of 1.25):

| Scenario | Peak simultaneous infections | Day of peak | Ever infected |
|---|---|---|---|
| R0 = 2.5 | ≈ 23,400 (23%) | ≈ 32 | ≈ 89% |
| R = 1.25 | ≈ 2,200 (2%) | ≈ 137 | ≈ 37% |

The peak is **ten times lower** and arrives four months later: that is flattening the curve, and it buys time to vaccinate.

**Important**: in the first scenario the epidemic "overshoots" the herd immunity threshold (60%) and ends up infecting 89%. The **overshoot** comes from the many infected people who keep transmitting after the peak. This is why letting an infection run "to reach herd immunity" costs far more infections than the threshold suggests.

## Final size by R0

| R0 | Peak simultaneous infections | Proportion ever infected |
|---|---|---|
| 1.3 | 3% | 42% |
| 1.5 | 6% | 58% |
| 2 | 15% | 80% |
| 3 | 30% | 94% |
| 4 | 40% | 98% |

Values calculated with the basic SIR model with nobody immune at the start.

## How to read the result

- The **I curve** resembles the [epidemic curve](../../vigilancia-y-control/la-curva-epidemica/), but it counts currently infected people, not new cases (see [incidence and prevalence](../../conceptos-y-metodos/incidencia-y-prevalencia/)).
- If you raise the **initially immune** percentage above 1 − 1/R0, the epidemic never takes off: this is the logic of the [herd immunity threshold calculator](../calculadora-de-inmunidad-de-grupo/).
- An R0 close to 1 produces slow, long epidemics; a high one, explosive outbreaks such as [measles](../../enfermedades/sarampion/) in unvaccinated populations. When coverage falls, susceptible people accumulate: in 2024 the WHO European Region reported 127,350 cases, double the 2023 figure and the highest since 1997 (WHO/Europe and UNICEF, 2025).

## Limitations

- **Homogeneous mixing**: real populations have ages, households, schools and networks that SIR ignores.
- **No latency**: it does not include the non-infectious incubation period; the SEIR model adds an E (exposed) compartment and delays the peak.
- **Permanent immunity**: it does not suit infections with frequent reinfection (SIRS or SIS models).
- **Fixed parameters**: in reality behaviour, vaccines and variants change.

The models used by the ECDC, UKHSA or Spain's National Centre of Epidemiology are far more complex and are presented as scenarios, not prophecies. See also [epidemiological surveillance](../../vigilancia-y-control/vigilancia-epidemiologica/) and [pandemic preparedness](../../vigilancia-y-control/preparacion-ante-pandemias/).

## Sources

1. Kermack WO, McKendrick AG. A contribution to the mathematical theory of epidemics. *Proc R Soc Lond A*. 1927;115(772):700-721.
2. Anderson RM, May RM. *Infectious Diseases of Humans: Dynamics and Control*. Oxford University Press; 1991.
3. Vynnycky E, White RG. *An Introduction to Infectious Disease Modelling*. Oxford University Press; 2010.
4. Celentano DD, Szklo M. *Gordis Epidemiology*. 7th ed. Elsevier; 2024.
5. WHO/Europe and UNICEF. [European Region reports highest number of measles cases in more than 25 years](https://www.who.int/europe/news/item/13-03-2025-european-region-reports-highest-number-of-measles-cases-in-more-than-25-years---unicef--who-europe). 13 March 2025.
