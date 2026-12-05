---
title: Basic and effective reproduction number
desc: How many people each case infects on average: what R0 and the effective reproduction number (Rt) are, how they are calculated, typical values for measles, influenza or COVID-19, their link with herd immunity and the mistakes made when reading them in the news.
img: concep-numero-reproductivo-basico-
img_alt: Diagram of compartments in an epidemic model
img_pie: If each case infects more than one person on average, the epidemic grows; if fewer than one, it dies out.
health: si
grupo: Infection dynamics
rel: conceptos-y-metodos/inmunidad-de-grupo, conceptos-y-metodos/modelos-epidemiologicos, conceptos-y-metodos/periodo-de-incubacion-e-intervalo-serial, calculadoras/simulador-sir-de-una-epidemia, calculadoras/calculadora-de-inmunidad-de-grupo, vigilancia-y-control/medidas-no-farmacologicas
---
**In brief**

- **What it measures:** **R0** is the average number of secondary cases produced by a typical case in a fully susceptible population with no control measures. The **effective reproduction number (Re or Rt)** is the same average under real conditions at a given time, with immunity and interventions.
- **How it is calculated:** In simplified form, R0 = probability of transmission per contact × contacts per unit of time × duration of infectiousness. Rt is estimated from the case curve and the serial interval.
- **How it is interpreted:** With R > 1 the epidemic grows; with R = 1 it stays stable; with R < 1 it dies out. The herd immunity threshold is 1 − 1/R0.
- **Common mistakes:** Believing R0 is a fixed biological constant of the microbe, confusing it with severity, and reading a national Rt as if it applied to every neighbourhood.

## What R0 and Rt are

The **basic reproduction number (R0)**, read "R-nought", answers a simple question: **if an infected person enters a population where nobody is immune and nobody does anything to prevent spread, how many people will they infect on average?** It measures the transmission potential of an infection in a specific population.

As the epidemic progresses, things change: part of the population becomes immune (through infection or vaccination), people change their behaviour and control measures are introduced. The **effective reproduction number** (Re, or Rt when estimated day by day) is the average number of secondary cases per case **under the conditions at that moment**.

| | R0 | Rt (or Re) |
|---|---|---|
| Population | Fully susceptible | Real, with partial immunity |
| Control measures | None | Whatever is in place at the time |
| Changes over time | No (in theory) | Yes, continuously |
| What it is used for | Potential of the infection, herd immunity threshold | Tracking the epidemic and evaluating measures |

The idea of a transmission threshold appears in Ronald Ross's malaria models in the early twentieth century and in the work of Kermack and McKendrick (1927); George Macdonald formalised it for malaria in the 1950s, and Roy Anderson and Robert May popularised it in their book *Infectious Diseases of Humans* (1991). It rests on [SIR-type epidemic models](../modelos-epidemiologicos/).

## Formulae

**R0 = β × c × D**

- **β**: probability of transmission per contact between an infected and a susceptible person.
- **c**: number of contacts per unit of time.
- **D**: duration of the infectious period.

Each term points to a form of control: reducing β (masks, condoms, ventilation, hand hygiene), reducing c ([non-pharmaceutical interventions](../../vigilancia-y-control/medidas-no-farmacologicas/), isolation and quarantine) or reducing D (early diagnosis and treatment, as in tuberculosis).

**Rt ≈ R0 × s × (1 − effect of interventions)**, where **s** is the proportion of the population still susceptible.

**Herd immunity threshold = 1 − 1/R0**. This is the proportion of the population that must be immune for Rt to fall below 1 without other measures (see [herd immunity](../inmunidad-de-grupo/)).

**Critical vaccination coverage = (1 − 1/R0) / E**, where E is vaccine effectiveness (see [vaccine efficacy and effectiveness](../../vacunas/eficacia-y-efectividad-vacunal/)).

**Link with growth rate.** If r is the daily growth rate of the epidemic and Tg the generation time (approximated by the [serial interval](../periodo-de-incubacion-e-intervalo-serial/)), a simple approximation is **R ≈ e^(r × Tg)**. The doubling time is ln 2 / r.

## Worked numerical example

**Example (invented data).** A respiratory infection has a per-contact transmission probability of 0.05; each person has 10 contacts a day and is infectious for 6 days.

1. **R0** = 0.05 × 10 × 6 = **3**.
2. **Herd immunity threshold** = 1 − 1/3 = **0.67 (67%)**.
3. After a first wave, 40% of the population is immune (s = 0.6). **Rt** = 3 × 0.6 = **1.8**: the epidemic is still growing.
4. Measures are introduced that halve contacts. **Rt** = 1.8 × 0.5 = **0.9**: the epidemic starts to decline.
5. With a vaccine that is 90% effective, **critical coverage** would be 0.67 / 0.9 = **74%**.

**Example (invented data) from growth.** Cases double every 7 days: r = 0.693 / 7 = 0.099 per day. With a generation time of 5 days: R ≈ e^(0.099 × 5) = e^0.495 ≈ **1.64**.

You can explore how the curve changes with different R0 values in the [SIR epidemic simulator](../../calculadoras/simulador-sir-de-una-epidemia/) and calculate thresholds with the [herd immunity calculator](../../calculadoras/calculadora-de-inmunidad-de-grupo/).

## Indicative R0 values

| Infection | Indicative R0 | Approximate herd immunity threshold |
|---|---|---|
| [Measles](../../enfermedades/sarampion/) | 12-18 | 92-94% |
| Pertussis | 12-17 | 92-94% |
| Polio | 5-7 | 80-86% |
| Smallpox | 3.5-6 | 71-83% |
| [COVID-19](../../enfermedades/covid-19/) (original variant) | 2-3 | 50-67% |
| [1918 influenza](../../brotes-y-pandemias/gripe-de-1918/) | ≈ 1.8 (median of studies) | ≈ 45% |
| Seasonal influenza | ≈ 1.3 (median of studies) | ≈ 23% |
| [Ebola, West Africa 2014](../../brotes-y-pandemias/ebola-en-africa-occidental-2014-2016/) | 1.7-2.0 | 41-50% |

These are **indicative values from the literature** (Anderson and May, 1991; Biggerstaff et al., 2014; WHO Ebola Response Team, 2014). Guerra et al. (*Lancet Infect Dis*, 2017) reviewed measles studies and found widely scattered estimates, a reminder that **R0 depends on the population** (density, age structure, crowding, birth rate) and on the method.

**Important:** measles, with an R0 of 12-18, requires more than 95% of the population to have two doses of [MMR vaccine](../../vacunas/vacuna-triple-virica/). When coverage falls, the virus returns: ECDC recorded **35,212 cases in the EU/EEA in 2024**, about ten times as many as in 2023, 87% of them in Romania (annual epidemiological report published in 2025).

## How Rt is estimated in practice

During an epidemic, Rt is estimated from the case series using statistical methods such as those of **Wallinga and Teunis** (2004) or **Cori and colleagues** (2013, the EpiEstim package), which combine the [epidemic curve](../../vigilancia-y-control/la-curva-epidemica/) with the distribution of the serial interval. During COVID-19, Spain's National Centre for Epidemiology published daily Rt estimates for the country and its regions, and the UK government published a weekly R range for each nation.

Estimation challenges:

- **Delays**: days pass between infection, symptoms, testing and notification; "today's" Rt reflects infections from one or two weeks ago.
- **Changes in testing**: more testing raises case numbers without any change in transmission.
- **Small numbers**: with few cases, Rt swings widely and confidence intervals are wide.
- **Choice of serial interval**: a longer interval gives a higher Rt for the same growth.

## The average is not everything: superspreading

R is an average. Two infections with the same R can behave very differently depending on how transmission is distributed. The **dispersion parameter k** measures this: the lower it is, the more transmission is concentrated in a few cases. Lloyd-Smith and colleagues (*Nature*, 2005) estimated k ≈ 0.16 for [SARS in 2003](../../brotes-y-pandemias/sars-2003/): most cases infected nobody, and a few "superspreaders" caused large outbreaks. Similar or lower values of k have been published for COVID-19. The practical consequence: for these infections, **preventing superspreading events** (closed, crowded, poorly ventilated places) and backward [contact tracing](../../vigilancia-y-control/estudio-de-contactos/) are especially effective.

## Common misinterpretations

**Important:** be wary of headlines that quote "the R0 of a variant" as if it were a fixed figure.

- **R0 is not a constant of the microbe.** It depends on the pathogen, the host and the environment (the epidemiological triad).
- **R does not measure severity.** Measles has a very high R0; Ebola a low one but a much higher [case fatality](../tasas-de-mortalidad-y-letalidad/).
- **Rt < 1 does not mean zero cases.** The epidemic is shrinking, but transmission continues for weeks.
- **A national Rt hides local hotspots** with Rt well above 1.
- **An Rt of 1.1 versus 0.9 looks like a small difference**, but it marks the line between exponential growth and decline.
- **Reaching the herd immunity threshold does not stop an epidemic dead**: if it is reached with many active infections, cases continue (so-called "overshoot").

## Relationship with other measures

- With the **incubation period and serial interval**: R says how many cases each case generates; the serial interval, how often. Together they set the speed of the epidemic.
- With the **[chain of infection](../cadena-de-transmision/)**: every link broken reduces β, c or D.
- With **herd immunity**: the threshold depends directly on R0.

## Typical exam questions

**1. An infection has an R0 of 5. What proportion of the population must be immune to interrupt transmission?**
1 − 1/5 = **80%**.

**2. For the same infection, the vaccine is 85% effective. What coverage is needed?**
0.80 / 0.85 = **94%**.

**3. R0 = 4 and 60% of the population is immune. What is Rt without other measures? Is the epidemic growing?**
Rt = 4 × 0.4 = **1.6**. Yes, it is growing.

## Sources

1. Anderson RM, May RM. *Infectious Diseases of Humans: Dynamics and Control*. Oxford University Press; 1991.
2. Celentano DD, Szklo M. *Gordis Epidemiology*. 7th ed. Philadelphia: Elsevier; 2024.
3. European Centre for Disease Prevention and Control. [Measles. Annual Epidemiological Report for 2024](https://www.ecdc.europa.eu/en/publications-data/measles-annual-epidemiological-report-2024). Stockholm: ECDC; 2025.
4. Guerra FM, Bolotin S, Lim G, et al. The basic reproduction number (R0) of measles: a systematic review. *Lancet Infect Dis*. 2017;17(12):e420-e428.
5. Biggerstaff M, Cauchemez S, Reed C, Gambhir M, Finelli L. Estimates of the reproduction number for seasonal, pandemic, and zoonotic influenza: a systematic review of the literature. *BMC Infect Dis*. 2014;14:480.
6. WHO Ebola Response Team. Ebola virus disease in West Africa: the first 9 months of the epidemic and forward projections. *N Engl J Med*. 2014;371(16):1481-1495.
7. Cori A, Ferguson NM, Fraser C, Cauchemez S. A new framework and software to estimate time-varying reproduction numbers during epidemics. *Am J Epidemiol*. 2013;178(9):1505-1512.
8. Lloyd-Smith JO, Schreiber SJ, Kopp PE, Getz WM. Superspreading and the effect of individual variation on disease emergence. *Nature*. 2005;438(7066):355-359.
9. Wallinga J, Teunis P. Different epidemic curves for severe acute respiratory syndrome reveal similar impacts of control measures. *Am J Epidemiol*. 2004;160(6):509-516.
