---
title: Chain of infection
desc: The six links an infection needs to pass from one person (or an animal, or the water supply) to another: agent, reservoir, portal of exit, mode of transmission, portal of entry and susceptible host. How to calculate the secondary attack rate and where best to break the chain.
img: concep-cadena-de-transmision
img_alt: Photograph of a sneeze showing expelled droplets
img_pie: Breaking any one of the links is enough to stop transmission.
health: si
grupo: Infection dynamics
rel: conceptos-y-metodos/la-triada-epidemiologica, conceptos-y-metodos/numero-reproductivo-basico-y-efectivo, conceptos-y-metodos/periodo-de-incubacion-e-intervalo-serial, vigilancia-y-control/investigacion-de-un-brote-paso-a-paso, vigilancia-y-control/estudio-de-contactos, prevencion-y-salud-publica/higiene-de-manos
---
**In brief**

- **What it measures:** It is not a number but a model that sets out what an infection needs in order to spread: an **agent**, a **reservoir**, a **portal of exit**, a **mode of transmission**, a **portal of entry** and a **susceptible host**.
- **How it is calculated:** Its practical measure is the **secondary attack rate** (SAR = secondary cases / susceptible contacts × 100) and, at population level, the reproduction number, which combines the probability of transmission, the number of contacts and the duration of infectiousness.
- **How it is interpreted:** Each link is a point of intervention: treat the reservoir, control the exit (masks, isolation), interrupt the mode (safe water, vector control, hand hygiene), protect the entry and make the host immune (vaccines).
- **Common mistakes:** Assuming only people with symptoms are infectious, treating "droplets" and "aerosols" as watertight categories, and forgetting that animal or environmental reservoirs cannot be "isolated".

## What the chain of infection is

The **chain of infection** (also called the chain of transmission or epidemiological chain) describes the sequence of conditions that must be met for a micro-organism to pass from its natural habitat to a person and cause infection. It is the dynamic version of the [epidemiological triad](../la-triada-epidemiologica/) (agent, host, environment): the triad tells us *who* is involved; the chain tells us *which route* the agent travels.

The key idea for public health is simple: **transmission requires every link to be present**. Breaking one is enough to stop it. That is why, for any communicable disease, an [outbreak investigation](../../vigilancia-y-control/investigacion-de-un-brote-paso-a-paso/) always ends up asking the same questions: what is the reservoir? How does it leave? How does it travel? How does it get in? Who is susceptible?

## The six links

| Link | What it is | Examples | How it is broken |
|---|---|---|---|
| **1. Agent** | The micro-organism (virus, bacterium, fungus, parasite, prion), with its infectivity, pathogenicity and virulence | Measles virus, *Vibrio cholerae*, *Plasmodium* | Antimicrobials, disinfection, sterilisation |
| **2. Reservoir** | Where the agent normally lives and multiplies | People (measles, HIV), animals (rabies, avian influenza), the environment (*Legionella* in cooling towers) | Treating cases, controlling animals, cleaning installations |
| **3. Portal of exit** | How it leaves the reservoir | Respiratory tract, faeces, blood, genital secretions, skin, placenta | Respiratory hygiene, masking the case, isolation, sanitation |
| **4. Mode of transmission** | How it reaches a new host | Contact, through the air, common vehicle (water, food), vectors, vertical | Safe water, hand hygiene, ventilation, mosquito control |
| **5. Portal of entry** | How it enters the new host | Respiratory or digestive mucosa, broken skin, bite, parenteral route | Protective equipment, condoms, sterile injecting equipment, repellents |
| **6. Susceptible host** | A person without enough immunity | Unvaccinated infants, immunocompromised people, older people | Vaccination, prophylaxis, treating the cause of immunosuppression |

### The reservoir is not always "the patient"

A person can transmit an infection without being ill. Within the [natural history of disease](../historia-natural-de-la-enfermedad/) several situations are distinguished:

- **Asymptomatic infection**: very common in poliomyelitis (the great majority of infections cause no paralysis) and in hepatitis A in young children.
- **Infectious incubation phase**: measles is transmissible about four days before the rash appears.
- **Chronic carriage**: the historical case is [Mary Mallon, "Typhoid Mary"](../../brotes-y-pandemias/mary-mallon-maria-tifoidea/), a cook who transmitted *Salmonella* Typhi for years without symptoms.

When the reservoir is an animal we speak of **zoonoses**, and a One Health approach is essential. When it is environmental (water, soil), control depends on engineering and regulation: [legionellosis](../../enfermedades/legionelosis/) is not transmitted from person to person, so isolating patients is pointless; what works is cleaning and disinfecting cooling towers and hot-water systems.

### Modes of transmission

- **Direct contact**: skin to skin, sexual intercourse, bites.
- **Indirect contact**: via contaminated objects (fomites) or the hands of healthcare staff, the key mechanism in healthcare-associated infections. This is what Semmelweis grasped during the [puerperal fever epidemic in Vienna](../../brotes-y-pandemias/la-fiebre-puerperal-en-viena/).
- **Through the air**: respiratory particles of all sizes. The classic split between "droplets" (large, falling within about a metre) and "aerosols" (small, staying suspended) is a simplification. In April 2024 the WHO published consensus terminology that speaks of **infectious respiratory particles** and **airborne transmission**, covering inhalation at both short and long range; distance and ventilation modulate the risk, but there is no sharp cut-off.
- **Common vehicle**: contaminated water or food exposing many people at once. This was the mechanism of the [Broad Street cholera outbreak](../../brotes-y-pandemias/el-colera-de-broad-street-1854/) investigated by [John Snow](../../personajes/john-snow/).
- **Vectors**: mosquitoes, ticks, sandflies. The vector can be mechanical (it simply carries the agent) or biological (the agent multiplies or develops inside it, as *Plasmodium* does in *Anopheles* mosquitoes in malaria).
- **Vertical**: from mother to child during pregnancy, birth or breastfeeding (HIV, syphilis, hepatitis B).

## From the chain to the reproduction number

The chain explains *how* an infection spreads; the [basic reproduction number (R0)](../numero-reproductivo-basico-y-efectivo/) tells us *how much*. A useful way of seeing it (Anderson and May) is:

`R0 = p × c × D`

where **p** is the probability of transmission per contact, **c** the number of contacts per unit of time and **D** the duration of the infectious period. Each term maps onto links in the chain and onto specific interventions:

| Term | Links involved | Interventions that reduce it |
|---|---|---|
| p (probability per contact) | Exit, mode, entry, host | Masks, condoms, hand hygiene, ventilation, vaccines |
| c (contacts) | Mode | [Non-pharmaceutical interventions](../../vigilancia-y-control/medidas-no-farmacologicas/), isolation and quarantine |
| D (infectious duration) | Reservoir | Early diagnosis and treatment (tuberculosis, syphilis, HIV) |

**Example (invented).** A respiratory infection has a per-contact transmission probability of 0.05; each infected person has 10 risky contacts a day and is infectious for 5 days.

1. R0 = 0.05 × 10 × 5 = **2.5**.
2. If contacts are halved (c = 5): R = 0.05 × 5 × 5 = 1.25.
3. If early diagnosis and isolation also shorten the infectious phase to 3 days: R = 0.05 × 5 × 3 = **0.75**, below 1: the chain dies out.

No single measure was enough on its own; **combining interventions on several links** is what pushes R below 1.

## The secondary attack rate

The most direct empirical measure of the strength of a link is the **secondary attack rate (SAR)**: the proportion of a primary case's susceptible contacts who fall ill within the incubation period.

`SAR = secondary cases / susceptible contacts × 100`

**Example (invented).** A child with measles attends a nursery and lives with other people at home. In total, [contact tracing](../../vigilancia-y-control/estudio-de-contactos/) identifies 50 contacts; 10 have documented two-dose vaccination or a history of the disease and are considered immune. Over the next three weeks, 34 cases occur among the non-immune contacts and 1 in a vaccinated contact.

1. Susceptible contacts = 50 − 10 = 40.
2. Secondary cases among susceptible contacts = 34.
3. SAR among susceptible contacts = 34 / 40 × 100 = **85%**.
4. SAR among vaccinated contacts = 1 / 10 = 10%.

Comparing the two rates gives an estimate of vaccine protection in that outbreak (see [vaccine efficacy and effectiveness](../../vacunas/eficacia-y-efectividad-vacunal/)): 1 − (10 / 85) ≈ 0.88, or 88%. With only 10 vaccinated people, the confidence interval would be very wide: this is a teaching example, not a real estimate.

For the SAR to be valid we need to know **when** each person was infected: the [incubation period and serial interval](../periodo-de-incubacion-e-intervalo-serial/) help separate secondary cases from co-primary cases (infected at the same time from the same source) and from tertiary cases.

## How to interpret it

| Situation | What it suggests about the chain | Practical implication |
|---|---|---|
| Many cases within hours, same meal or same water | Common vehicle, point source | Look for the food or water; the [epidemic curve](../../vigilancia-y-control/la-curva-epidemica/) will have a single peak |
| Cases appearing in "waves" separated by the serial interval | Person-to-person (propagated) transmission | Isolation, contact tracing, vaccination |
| High SAR in households and low SAR at work | Close and prolonged contact matters | Measures focused on household members |
| Cases with no links between them and no travel | Environmental or animal reservoir, or undetected transmission | Environmental investigation; genomic surveillance |
| Cases in vaccinated people with a much lower SAR than in unvaccinated people | The protected host breaks the link | The vaccine works; strengthen coverage |

## Common mistakes in interpretation

**Important**: "Only people with symptoms are infectious" is false for many infections (influenza, COVID-19, polio, hepatitis B, HIV). Strategies that rely only on detecting symptoms, such as temperature screening at airports, break few links.

- **Treating "droplets" and "aerosols" as separate compartments.** During the COVID-19 pandemic this dichotomy delayed recognition of long-range airborne transmission in poorly ventilated indoor spaces.
- **Forgetting the host link.** Vaccination does not act on the agent or the environment; it turns a susceptible person into a non-susceptible one, and if a large enough fraction of the population is protected, [herd immunity](../inmunidad-de-grupo/) appears. When that link weakens, the chain reassembles: in January 2026 the WHO withdrew Spain's status as free of endemic [measles](../../enfermedades/sarampion/) transmission, with second-dose MMR coverage of 93.8% in 2024, below the recommended 95% (Spanish Ministry of Health, 2026). The United Kingdom lost the same status at the same time; in England, second-dose MMR coverage at age five was 83.7% in 2024-25 (UKHSA).
- **In the media:** headlines such as "the virus spreads via surfaces" or "it doesn't spread outdoors" turn probabilities into absolutes. The honest approach is to talk about **more** or **less** important routes.

## Relationship with other measures and concepts

- **(Primary) attack rate**: cases / exposed population in a common-source outbreak.
- **Reproduction number**: sums up the efficiency of the whole chain in a single figure.
- **Incubation period and period of communicability**: set the length of quarantine for contacts and of isolation for cases.
- **Mathematical models**: [SIR-type epidemic models](../modelos-epidemiologicos/) formalise the chain as movement between compartments.

## A real example: the chain of cholera

In 1854 John Snow identified the **vehicle** in London's Soho (water from the Broad Street pump) before anyone knew the **agent** (*Vibrio cholerae*, described by Pacini that same year and isolated by Koch in 1883). Breaking a single link, the water, was enough to control the epidemic even though the rest of the chain was unknown. [Cholera](../../enfermedades/colera/) still causes outbreaks wherever that link fails: sanitation and safe drinking water, more than antibiotics, are the decisive intervention.

## Typical exam questions

**1. In a legionellosis outbreak linked to a cooling tower, which measure is useless?** Respiratory isolation of patients: the reservoir is environmental and there is no person-to-person transmission. What works is acting on the tower.

**2. Of 60 household contacts of pertussis cases, 20 are immune and 8 of the remaining 40 fall ill. What is the SAR?** 8 / 40 = 20%. It is calculated over susceptible contacts, not all contacts (8/60 = 13% would underestimate the risk).

**3. Which link does vaccination act on?** The susceptible host. If it also reduces infection, not just disease, it reduces the exit of the agent too and generates indirect protection.

## Sources

1. Centers for Disease Control and Prevention. *Principles of Epidemiology in Public Health Practice*. 3rd ed. Lesson 1: chain of infection. Atlanta: CDC; 2012.
2. World Health Organization. Global technical consultation report on proposed terminology for pathogens that transmit through the air. Geneva: WHO; April 2024.
3. Celentano DD, Szklo M. *Gordis Epidemiology*. 7th ed. Philadelphia: Elsevier; 2024.
4. Heymann DL, ed. *Control of Communicable Diseases Manual*. 21st ed. Washington: American Public Health Association; 2022.
5. Anderson RM, May RM. *Infectious Diseases of Humans: Dynamics and Control*. Oxford: Oxford University Press; 1991.
6. Spanish Ministry of Health. [Sanidad reforzará la estrategia nacional para recuperar la eliminación del sarampión](https://www.lamoncloa.gob.es/serviciosdeprensa/notasprensa/sanidad14/paginas/2026/270126-sanidad-eliminacion-sarampion.aspx). Press release, 27 January 2026.
7. UK Health Security Agency. [Vaccination coverage statistics for children aged up to 5 years in England (COVER programme): April 2024 to March 2025](https://www.gov.uk/government/statistics/cover-of-vaccination-evaluated-rapidly-cover-programme-annual-reports/vaccination-coverage-statistics-for-children-aged-up-to-5-years-england-cover-programme-report-april-2024-to-march-2025). London: UKHSA; 2025.
8. Porta M, ed. *A Dictionary of Epidemiology*. 6th ed. New York: Oxford University Press; 2014.
