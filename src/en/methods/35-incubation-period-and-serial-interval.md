---
title: Incubation period and serial interval
desc: The clocks of an infection: incubation period, latent period, generation time and serial interval. What they are, how they are calculated, values for measles, influenza, COVID-19 or Ebola, and how they are used for quarantine and outbreak investigation.
img: concep-periodo-de-incubacion-e-int
img_alt: Antique clinical thermometer
img_pie: Knowing the timings of an infection tells us when exposure happened and how long a quarantine should last.
health: si
grupo: Infection dynamics
rel: conceptos-y-metodos/numero-reproductivo-basico-y-efectivo, conceptos-y-metodos/historia-natural-de-la-enfermedad, vigilancia-y-control/la-curva-epidemica, vigilancia-y-control/aislamiento-y-cuarentena, vigilancia-y-control/investigacion-de-un-brote-paso-a-paso, conceptos-y-metodos/cadena-de-transmision
---
**In brief**

- **What it measures:** The **incubation period** is the time between infection and onset of symptoms in a person. The **serial interval** is the time between symptom onset in one case and symptom onset in the person they infect.
- **How it is calculated:** The incubation period from people whose date of exposure is known (common-source outbreaks, travellers); the serial interval from pairs of primary and secondary cases. Both are described by a distribution: median, range and percentiles.
- **How it is interpreted:** The upper percentile of incubation sets the length of quarantine; the median helps date exposure in an outbreak; the serial interval, together with R, sets the speed of the epidemic.
- **Common mistakes:** Confusing incubation with latency, using only the mean when the distribution is skewed, and forgetting that many infections are transmitted before symptoms appear.

## The clocks of an infection

Between a person becoming infected and passing the infection on, several things happen, and each has its own clock. They fit the stages of the [natural history of disease](../historia-natural-de-la-enfermedad/):

| Interval | From | To | Observed in |
|---|---|---|---|
| **Incubation period** | Infection | Symptom onset | One person |
| **Latent period** | Infection | Onset of infectiousness | One person (hard to measure) |
| **Infectious period** | Onset of infectiousness | End of infectiousness | One person |
| **Generation time** | Infection of primary case | Infection of secondary case | A pair (almost never observable) |
| **Serial interval** | Symptoms in primary case | Symptoms in secondary case | A pair (observable) |

The key lies in the relationship between **latency and incubation**:

- If the **latent period is longer than the incubation period**, people start to be infectious after symptoms appear. This was the case with [SARS in 2003](../../brotes-y-pandemias/sars-2003/) and with Ebola: isolating symptomatic cases goes a long way towards controlling the outbreak.
- If the **latent period is shorter than the incubation period**, there is **presymptomatic transmission**, as with [influenza](../../enfermedades/gripe/) or [COVID-19](../../enfermedades/covid-19/). Isolating only symptomatic people comes too late, and contact quarantine and other measures are needed.

Fraser and colleagues (*PNAS*, 2004) showed that whether an outbreak can be controlled depends on two numbers: [R0](../numero-reproductivo-basico-y-efectivo/) and the **proportion of transmission that occurs before symptoms**.

## How the incubation period is described

The incubation period varies from person to person depending on infectious dose, route of entry and immune status. Its distribution is usually **right-skewed**: most people fall ill early and a few take much longer. Philip Sartwell (1950) observed that it often follows a **log-normal distribution**, and since then it has been summarised by:

- **Median**: the time by which half of those infected have fallen ill.
- **Range or upper percentiles** (for example the 95th or 99th percentile): the time within which almost everyone falls ill.

It is estimated from people whose **exposure has a known date** (a banquet, a flight, a short trip), subtracting that date from the date of symptom onset.

## Indicative values

| Infection | Usual incubation period (range) | Approximate serial interval |
|---|---|---|
| *S. aureus* toxin food poisoning | 30 minutes-8 hours | — |
| Norovirus | 12-48 hours | — |
| [Salmonellosis](../../enfermedades/salmonelosis/) | 6-72 hours | — |
| Cholera | 12 hours-5 days | — |
| Influenza | 1-4 days (≈ 2) | ≈ 3 days |
| COVID-19, original variant | Median ≈ 5 days; 97.5% within 11.5 days | ≈ 4 days |
| COVID-19, Omicron | Mean ≈ 3.4 days | Shorter |
| [Measles](../../enfermedades/sarampion/) | ≈ 10-12 days to fever; ≈ 14 to rash (7-21) | ≈ 11-12 days |
| Chickenpox | 14-16 days (10-21) | — |
| [Mpox](../../enfermedades/mpox/) | Usually under a week (1-21 days) | — |
| [Ebola disease](../../enfermedades/enfermedad-por-el-virus-del-ebola/) | 2-21 days | ≈ 15 days |
| Hepatitis A | ≈ 28 days (15-50) | — |
| Invasive listeriosis | Days to weeks (up to about 70 days) | — |
| Rabies | Usually 1-3 months (from days to over a year) | — |

These are **indicative**, rounded values from reference manuals and the studies cited in the sources (Lauer et al., 2020, for original COVID-19; Wu et al., 2022, for Omicron; WHO Ebola Response Team, 2014; WHO and ECDC for mpox). For public health decisions, always use the current protocol of Spain's [RENAVE](../../guias-y-recursos/centro-nacional-de-epidemiologia-y-renave/), UKHSA or the relevant agency.

The long incubation of measles has practical consequences now that the virus has returned to Europe (ECDC counted **35,212 cases in the EU/EEA in 2024**): a susceptible contact can fall ill up to about three weeks after exposure and must be followed up during that time.

## What the incubation period is used for

1. **Setting the length of quarantine** for contacts: the upper percentile (or maximum) of incubation is used. That is why quarantine for Ebola contacts lasts **21 days** (see [isolation and quarantine](../../vigilancia-y-control/aislamiento-y-cuarentena/)).
2. **Declaring an outbreak over**: WHO declares an Ebola outbreak over after **42 days** (two maximum incubation periods) without new cases.
3. **Dating exposure** in a common-source outbreak from the [epidemic curve](../../vigilancia-y-control/la-curva-epidemica/).
4. **Pointing to the causal agent**: gastroenteritis starting 2-4 hours after a meal suggests a preformed toxin rather than an infection.
5. **Defining cases** and exposure windows in the questionnaires used in [outbreak investigation](../../vigilancia-y-control/investigacion-de-un-brote-paso-a-paso/) and [contact tracing](../../vigilancia-y-control/estudio-de-contactos/).
6. **Travel medicine**: fever weeks after returning from an area with malaria is still compatible with malaria.

### Worked numerical example: dating exposure

**Example (invented data).** An outbreak of gastroenteritis follows a wedding. The suspected agent has an incubation period with a **minimum of 6 hours, a median of 20 hours and a maximum of 72 hours**. Symptoms begin as follows:

- First case: day 2 at 10:00.
- Peak of cases: day 2 at 22:00.
- Last case: day 4 at 20:00.

Probable exposure window:

1. **From the peak**: 22:00 on day 2 − 20 hours = **02:00 on day 2**.
2. **From the first case**: 10:00 on day 2 − 6 hours = **04:00 on day 2** (exposure was earlier).
3. **From the last case**: 20:00 on day 4 − 72 hours = **20:00 on day 1** (exposure was later).

Exposure lies between 20:00 on day 1 and 04:00 on day 2: it fits the **wedding dinner, served at 21:00 on day 1**, and not the lunch on the previous day. This is the time logic of every outbreak investigation since [John Snow](../../personajes/john-snow/) linked the cases of the [Broad Street cholera outbreak](../../brotes-y-pandemias/el-colera-de-broad-street-1854/) to a common exposure.

## The serial interval

The **generation time** (from infection to infection) is what determines the speed of an epidemic, but it is almost never observed, because we do not know when each person was infected. That is why its observable proxy is used: the **serial interval**, between symptom onset in a case and in their secondary case.

- They have the **same mean** if incubation in primary and secondary cases follows the same distribution, but the serial interval is **more variable**.
- It can be **negative**: if the secondary case has a shorter incubation than the time the primary case took to develop symptoms, they fall ill before the person who infected them. This is a sign of **presymptomatic transmission**. In a series of 468 COVID-19 pairs in China (Du et al., *Emerg Infect Dis*, 2020), the mean serial interval was about 4 days and 12.6% of pairs had a negative interval.

### Worked numerical example: serial interval

**Example (invented data).** Contact tracing for a respiratory infection identifies 8 primary-secondary case pairs. Differences between symptom onset dates (days): 3, 5, 4, −1, 6, 2, 4, 5.

1. Sum: 3 + 5 + 4 − 1 + 6 + 2 + 4 + 5 = **28**.
2. Mean: 28 / 8 = **3.5 days**.
3. Median (sorted values −1, 2, 3, 4, 4, 5, 5, 6): (4 + 4) / 2 = **4 days**.
4. One pair with a negative interval: **there is presymptomatic transmission**.

If cases in this epidemic grow by 10% a day (r = 0.095), with a serial interval of 3.5 days: R ≈ e^(0.095 × 3.5) ≈ **1.39**. With an interval of 7 days, the same growth would imply R ≈ 1.95. That is why **the choice of serial interval changes the Rt estimate** (see reproduction number) and why it is a key parameter in [epidemic models](../modelos-epidemiologicos/).

## Common misinterpretations

**Important:** be careful with statements such as "the incubation period is 14 days": this may refer to the median, the mean, the 95th percentile or the maximum observed, and they are not the same thing.

- **Incubation is not latency.** Having no symptoms does not mean not being infectious.
- **The mean misleads in skewed distributions**: a few late cases stretch it. Median and percentiles are better.
- **Values change**: with new variants (Omicron shortened the incubation of COVID-19), with dose or with route of entry.
- **The serial interval depends on context**: if cases are isolated early, it shortens because late transmissions are removed.

## Relationship with other measures

- With the **reproduction number**: R says how many; the serial interval, how often. With the same R = 2, an infection with a serial interval of 3 days doubles its cases far sooner than one with an interval of about 15 days, such as Ebola.
- With the **epidemic curve**: its shape depends on the incubation distribution (common-source outbreak) or the serial interval (propagated outbreak).

## Typical exam questions

**1. Which interval is used to set the length of quarantine for contacts?**
The **maximum incubation period** (or a high percentile, such as the 95th or 99th).

**2. What does a negative serial interval in a pair of cases indicate?**
That the secondary case developed symptoms before the primary case: **presymptomatic transmission**.

**3. In a common-source outbreak, the peak of cases occurs at 20:00 and the agent's median incubation is 12 hours. When was the most likely exposure?**
Around **08:00 on the same day** (20:00 − 12 hours).

## Sources

1. Celentano DD, Szklo M. *Gordis Epidemiology*. 7th ed. Philadelphia: Elsevier; 2024.
2. European Centre for Disease Prevention and Control. [Measles. Annual Epidemiological Report for 2024](https://www.ecdc.europa.eu/en/publications-data/measles-annual-epidemiological-report-2024). Stockholm: ECDC; 2025.
3. World Health Organization. [Mpox. Fact sheet](https://www.who.int/news-room/fact-sheets/detail/mpox). Accessed December 2026.
4. Sartwell PE. The distribution of incubation periods of infectious disease. *Am J Hyg*. 1950;51(3):310-318.
5. Lauer SA, Grantz KH, Bi Q, et al. The incubation period of coronavirus disease 2019 (COVID-19) from publicly reported confirmed cases: estimation and application. *Ann Intern Med*. 2020;172(9):577-582.
6. Wu Y, Kang L, Guo Z, Liu J, Liu M, Liang W. Incubation period of COVID-19 caused by unique SARS-CoV-2 strains: a systematic review and meta-analysis. *JAMA Netw Open*. 2022;5(8):e2228008.
7. Du Z, Xu X, Wu Y, Wang L, Cowling BJ, Meyers LA. Serial interval of COVID-19 among publicly reported confirmed cases. *Emerg Infect Dis*. 2020;26(6):1341-1343.
8. Fraser C, Riley S, Anderson RM, Ferguson NM. Factors that make an infectious disease outbreak controllable. *Proc Natl Acad Sci USA*. 2004;101(16):6146-6151.
9. WHO Ebola Response Team. Ebola virus disease in West Africa: the first 9 months of the epidemic and forward projections. *N Engl J Med*. 2014;371(16):1481-1495.
10. Heymann DL, ed. *Control of Communicable Diseases Manual*. 21st ed. Washington: American Public Health Association; 2022.
