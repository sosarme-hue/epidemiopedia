---
title: The epidemiological triad
desc: The classic model that explains disease as the meeting of an agent, a host and an environment. Components, the role of the vector, examples with malaria, Legionnaires' disease and dengue, a food-borne outbreak worked through step by step, its limits compared with more modern models and typical exam questions.
img: concep-la-triada-epidemiologica
img_alt: Anopheles albimanus mosquito feeding on skin
img_pie: Disease appears when the balance between agent, host and environment is upset.
health: si
grupo: Foundations
rel: conceptos-y-metodos/cadena-de-transmision, conceptos-y-metodos/historia-natural-de-la-enfermedad, conceptos-y-metodos/determinantes-de-la-salud, vigilancia-y-control/una-sola-salud, enfermedades/malaria, enfermedades/legionelosis
---
**In brief**

- **What it measures:** It is not a measure but a **model** for organising the causes of a disease: an **agent** capable of causing it, a susceptible **host** and an **environment** that allows them to meet.
- **How it is calculated:** The weight of each element is quantified by comparing attack rates or incidences between groups (exposed to the agent or not, vaccinated hosts or not, different environments) using relative risks.
- **How it is interpreted:** Each corner is a point of intervention: remove or reduce the agent, protect the host or change the environment. Breaking one is enough to prevent cases.
- **Common errors:** Thinking it only applies to infections, forgetting the social environment and believing that the agent alone explains the disease.

## What it is

The **epidemiological triad** is the oldest and most widely taught causal model in epidemiology. It explains disease as the result of the interaction of three elements:

| Element | What it is | Main factors |
|---|---|---|
| **Agent** | What directly causes the disease | Biological (viruses, bacteria, parasites, prions), chemical (toxins, tobacco, alcohol), physical (radiation, heat, trauma), nutritional (deficiency or excess) |
| **Host** | The person (or animal) who can fall ill | Age, sex, genetics, immunity (natural or vaccine-induced), nutritional status, previous illness, behaviour, occupation |
| **Environment** | Everything external that favours or prevents the encounter | Physical (climate, water, housing, air), biological (vectors, animal reservoirs), social and economic (poverty, overcrowding, access to services, policies) |

In arthropod-borne infections a fourth element is added, the **vector** (mosquito, tick, sandfly), which carries the agent from the reservoir to the host. The model is sometimes drawn as a set of scales: while agent and host are in balance, there is no disease; the **environment** tips the balance.

The properties of the agent that matter most to epidemiology are **infectivity** (ability to infect), **pathogenicity** (proportion of infected people who become ill), **virulence** (proportion of cases that are severe or fatal, measured by the [case fatality rate](../tasas-de-mortalidad-y-letalidad/)) and **immunogenicity**.

### Where it comes from

The idea emerged in the late 19th and early 20th centuries, when the bacteriology of Pasteur and Koch was identifying one microbe after another and it seemed enough to find the "germ". Public health practitioners soon noticed that the germ did not explain everything: the tubercle bacillus circulated in rich and poor neighbourhoods alike, but tuberculosis struck the poor hardest, and tuberculosis mortality in England had begun to fall decades before antibiotics existed, thanks to better food and housing. The triad captured that lesson: **the agent is necessary, but the host and the environment decide**.

## The formula: how to measure the weight of each corner

The triad has no formula of its own, but each element is quantified with familiar measures:

- **Attack rate** = cases / people exposed during the outbreak × 100.
- **Relative risk** = attack rate in the exposed / attack rate in the unexposed.
- **Pathogenicity** = people ill / people infected.
- **Virulence (case fatality)** = deaths / cases.

### Worked example: a food-borne outbreak (made-up example data)

At a lunch in a day centre for older people, 150 people eat. The next day 46 have diarrhoea and fever; *Salmonella* Enteritidis is isolated from several stool samples. Everyone is asked what they ate:

| | Ill | Well | Total | Attack rate |
|---|---|---|---|---|
| Ate home-made mayonnaise | 42 | 38 | 80 | 42 / 80 = **52.5%** |
| Did not eat it | 4 | 66 | 70 | 4 / 70 = **5.7%** |

1. **Agent**: RR = 52.5 / 5.7 ≈ **9.2**. Mayonnaise made with raw egg is the most likely vehicle (this can be checked with the [2×2 table calculator](../../calculadoras/calculadora-de-tabla-2-2/)).
2. **Environment**: the investigation finds that the mayonnaise was left at room temperature for four hours in summer. The broken cold chain let the bacteria multiply.
3. **Host**: among those who ate mayonnaise, the attack rate was 70% (21/30) in people over 80 and 42% (21/50) in the rest: RR = 70 / 42 ≈ **1.7**. Advanced age increases susceptibility and severity.

Possible interventions at each corner: use pasteurised egg products (agent), keep the cold chain (environment) and monitor the frailest people more closely (host). See [salmonellosis](../../enfermedades/salmonelosis/) and [investigating an outbreak step by step](../../vigilancia-y-control/investigacion-de-un-brote-paso-a-paso/).

## Real examples

| Disease | Agent | Host | Environment |
|---|---|---|---|
| [Malaria](../../enfermedades/malaria/) | *Plasmodium* (mainly *P. falciparum*) | Young children and pregnant women without acquired immunity; travellers | *Anopheles* mosquito, warm humid climate, poverty, lack of bed nets |
| [Legionnaires' disease](../../enfermedades/legionelosis/) | *Legionella pneumophila* | Older people, smokers, immunosuppressed people | Stagnant warm water in cooling towers and hot water systems; aerosols |
| [Dengue](../../enfermedades/dengue/) | Dengue virus (four serotypes) | No immunity; greater severity in a second infection with another serotype | *Aedes aegypti* and *Aedes albopictus* (tiger mosquito), urbanisation, heat |
| [Influenza](../../enfermedades/gripe/) | Influenza A and B viruses | Older people, pregnant women, chronic illness, unvaccinated | Winter in temperate climates, enclosed spaces, contact with birds and pigs (zoonotic flu) |
| [Road traffic injuries](../../enfermedades/lesiones-por-trafico/) | Mechanical energy | Speed, alcohol, not wearing a seat belt or helmet | Road design, lighting, legislation |

Some figures to give the model scale: according to WHO's *World Malaria Report 2025*, there were about **282 million cases** of malaria and about **610,000 deaths** in 2024, the vast majority among African children under five. In Europe, the tiger mosquito is now established across much of the south of the continent, and the ECDC records cases of **locally acquired dengue** every summer in countries such as France and Italy: the agent arrives with travellers, the vector is already there, and the heat (environment) does the rest. See [dengue in Europe](../../novedades/dengue-en-europa/) and [climate change and health](../../enfermedades/cambio-climatico-y-salud/).

## How to interpret it and what it is for

| If you act on… | Examples | Effect |
|---|---|---|
| The **agent** | Water disinfection, antibiotics, pasteurisation, chlorination of cooling towers | Fewer sources of infection |
| The **host** | Vaccines, prophylaxis, nutrition, health education | Fewer susceptible people; [herd immunity](../inmunidad-de-grupo/) |
| The **environment** | Sanitation, vector control, housing, ventilation, road safety laws | Fewer encounters between agent and host |

The triad fits with the [chain of infection](../cadena-de-transmision/) (agent, reservoir, portal of exit, mode of transmission, portal of entry and susceptible host) and with the [natural history of disease](../historia-natural-de-la-enfermedad/), whose pre-pathogenic period is precisely the interaction of the three corners.

## Limits and models that go beyond it

The triad was born in the era of infectious diseases and oversimplifies:

- **The wheel of causation**: places the host (with its genetic core) at the centre, surrounded by the biological, physical and social environment; it removes the spotlight from a single agent.
- **The web of causation** (MacMahon, Pugh and Ipsen, 1960): chronic diseases depend on interwoven chains of causes, with no specific agent.
- **Sufficient-component causes** (Rothman, 1976): each case results from a combination of causes; see [causation and the Bradford Hill criteria](../causalidad-y-criterios-de-bradford-hill/).
- **Social determinants**: the "environment" includes income, education and policies, which explain much of the difference in health ([determinants of health](../determinantes-de-la-salud/)).
- **One Health**: human, animal and ecosystem health are linked; many emerging agents are zoonoses ([One Health](../../vigilancia-y-control/una-sola-salud/)).

## Common errors

- **"The agent is the cause, full stop."** *Mycobacterium tuberculosis* is necessary for tuberculosis, but undernutrition, HIV and overcrowding decide who falls ill.
- **Thinking the triad only applies to infections.** It also organises injuries, poisonings and occupational diseases.
- **Reducing the environment to climate.** The social environment (poverty, housing, access to vaccines) weighs as much as the physical one.
- **Forgetting the vector** in diseases such as dengue, malaria or Lyme disease.

## Typical exam questions

**1. What are the three elements of the epidemiological triad?** Agent, host and environment (with the vector as a possible fourth element).

**2. Of 200 people infected with a virus, 50 develop symptoms and 5 die. What are the pathogenicity and the case fatality?** Pathogenicity = 50 / 200 = **25%**; case fatality = 5 / 50 = **10%**.

**3. Which element of the triad does mass vaccination act on?** The **host**, by reducing susceptibility.

## Sources

1. Celentano DD, Szklo M, Farag YMK. *Gordis Epidemiology*. 7th ed. Philadelphia: Elsevier; 2024.
2. Centers for Disease Control and Prevention. *Principles of Epidemiology in Public Health Practice*. 3rd ed. Atlanta: CDC; 2012 (lesson 1: the epidemiological triad).
3. Porta M, ed. *A Dictionary of Epidemiology*. 6th ed. Oxford: Oxford University Press; 2014.
4. MacMahon B, Pugh TF, Ipsen J. *Epidemiologic Methods*. Boston: Little, Brown; 1960.
5. World Health Organization. [World malaria report 2025](https://www.who.int/teams/global-malaria-programme/reports/world-malaria-report-2025). Geneva: WHO; 2025.
6. European Centre for Disease Prevention and Control. [Historical data on local transmission of dengue in the EU/EEA](https://www.ecdc.europa.eu/en/all-topics-z/Dengue/surveillance-and-disease-data/autochthonous-transmission-Dengue-virus-eueea). Stockholm: ECDC; accessed 2026.
