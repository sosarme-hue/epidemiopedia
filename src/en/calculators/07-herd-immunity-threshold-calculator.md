---
title: Herd immunity threshold calculator
desc: Work out what proportion of a population must be immune to stop an infection spreading, from its R0, and what vaccine coverage is needed given vaccine effectiveness. With formulae, examples and limitations.
img: calcul-calculadora-de-inmunidad-de
img_alt: WHO illustration of herd immunity
img_pie: When enough people are immune, chains of transmission break before they reach those who cannot be vaccinated.
health: si
grupo: Tools
rel: conceptos-y-metodos/inmunidad-de-grupo, conceptos-y-metodos/numero-reproductivo-basico-y-efectivo, vacunas/eficacia-y-efectividad-vacunal, calculadoras/simulador-sir-de-una-epidemia, enfermedades/sarampion
---
**In brief**

- **What it is for:** To estimate the **herd immunity threshold** (the proportion immune at which each case infects, on average, fewer than one other person) and the **critical vaccination coverage** needed to reach it.
- **What data you need:** The infection's [basic reproduction number (R0)](../../conceptos-y-metodos/numero-reproductivo-basico-y-efectivo/) and, for coverage, the [vaccine's effectiveness](../../vacunas/eficacia-y-efectividad-vacunal/) against infection.
- **How to read the result:** A percentage. Above it, outbreaks tend to die out on their own; below it, they can grow.
- **Watch out for:** It is an average for a randomly mixing population. Pockets of unvaccinated people can sustain outbreaks even when national coverage is above the threshold.

## What it is for

[Herd immunity](../../conceptos-y-metodos/inmunidad-de-grupo/) (or community immunity) is the indirect protection that susceptible people receive when enough of those around them are immune. It protects those who cannot be vaccinated (young infants, immunocompromised people). This calculator turns the idea into a number that guides targets such as the 95% two-dose coverage that WHO sets for [measles](../../enfermedades/sarampion/).

## Formulae

If each case generates R0 cases in a fully susceptible population, in a population with a proportion p immune it generates R = R0 · (1 − p). Transmission stops growing when R < 1, that is:

- **Herd immunity threshold:** HIT = 1 − 1/R0
- **Critical vaccination coverage:** Vc = (1 − 1/R0) / E, where E is the vaccine's effectiveness against infection (from 0 to 1).

If Vc comes out above 1 (more than 100%), **vaccination alone cannot reach the threshold**, however high the coverage.

## What data you need

| Infection | Approximate R0 | Threshold (1 − 1/R0) |
|---|---|---|
| Measles | 12-18 | 92-94% |
| [Pertussis](../../enfermedades/tos-ferina/) | 12-17 | 92-94% |
| Diphtheria | 6-7 | 83-86% |
| [Rubella](../../enfermedades/rubeola/) | 6-7 | 83-86% |
| [Polio](../../enfermedades/poliomielitis/) | 5-7 | 80-86% |
| Smallpox | 5-7 | 80-86% |
| [Mumps](../../enfermedades/parotiditis/) | 4-7 | 75-86% |
| Seasonal [influenza](../../enfermedades/gripe/) | 1.2-1.5 | 17-33% |

Classic values compiled by Fine and colleagues (2011) and Anderson and May (1991). R0 **is not a biological constant**: it depends on contact patterns in each population; a systematic review of measles (Guerra and colleagues, 2017) found widely scattered estimates.

## Worked example

**Example 1** (measles): R0 = 15 and two-dose MMR effectiveness E = 0.97.

1. HIT = 1 − 1/15 = 1 − 0.067 = **0.933 (93.3%)**.
2. Vc = 0.933 / 0.97 = **0.962**: more than **96%** must receive two doses.

**Example 2** (made up): a respiratory infection with R0 = 3 and a vaccine 70% effective against infection.

1. HIT = 1 − 1/3 = 0.667.
2. Vc = 0.667 / 0.70 = **0.95**: 95% of the whole population would need vaccinating.
3. If a variant raises R0 to 5: HIT = 0.80 and Vc = 0.80 / 0.70 = **1.14**. **Impossible** with that vaccine alone: it must be combined with other measures, and the goal shifts to preventing severe disease.

That is what happened with [COVID-19](../../enfermedades/covid-19/): with more transmissible variants and protection against infection that wanes, the goal became protecting those at highest risk.

## How to read the result

| Situation | What to expect |
|---|---|
| Immunity well above the threshold | Isolated imported cases, small outbreaks that fizzle out |
| Immunity close to the threshold | Outbreaks of variable size, especially in groups with lower coverage |
| Immunity below the threshold | Sustained transmission and the risk of the infection becoming endemic again |

Measles in Europe illustrates this. In 2024 the WHO European Region reported **127,350 cases**, the highest figure since 1997 (WHO/Europe and UNICEF, March 2025). Spain confirmed **227 cases** in 2024 (RENAVE) and, on the basis of that year's data, the WHO regional verification commission concluded in **January 2026** that endemic transmission had been re-established in Spain, the United Kingdom, Austria and three other countries, which lost their elimination status. Pockets of susceptible people are enough to sustain chains of transmission even when average coverage is high. See [why measles is coming back](../../preguntas-frecuentes/por-que-vuelve-el-sarampion/) and the [MMR vaccine](../../vacunas/vacuna-triple-virica/).

## Limitations

- **Homogeneous mixing**: the formula assumes everyone mixes with everyone at random. If unvaccinated people cluster (a school, a neighbourhood, a religious community), the real local threshold is higher.
- **Effectiveness against infection, not disease**: many vaccines protect more against severe disease than against infection and onward transmission; using clinical efficacy overestimates indirect protection.
- **Waning immunity**: if protection fades over time (pertussis, COVID-19), the proportion truly immune is lower than coverage.
- **Not a strategy to "let it rip"**: as the [SIR simulator](../simulador-sir-de-una-epidemia/) shows, an uncontrolled epidemic overshoots the threshold and infects many more people.

**Important**: reaching the threshold does not mean zero risk. Outbreaks still occur, although they tend to die out. [Smallpox eradication](../../brotes-y-pandemias/erradicacion-de-la-viruela/) was achieved by combining vaccination with surveillance and [contact tracing](../../vigilancia-y-control/estudio-de-contactos/), not through coverage alone.

## Sources

1. Fine P, Eames K, Heymann DL. "Herd immunity": a rough guide. *Clin Infect Dis*. 2011;52(7):911-916.
2. Anderson RM, May RM. *Infectious Diseases of Humans: Dynamics and Control*. Oxford University Press; 1991.
3. Guerra FM, Bolotin S, Lim G, et al. The basic reproduction number (R0) of measles: a systematic review. *Lancet Infect Dis*. 2017;17(12):e420-e428.
4. WHO/Europe and UNICEF. [European Region reports highest number of measles cases in more than 25 years](https://www.who.int/europe/news/item/13-03-2025-european-region-reports-highest-number-of-measles-cases-in-more-than-25-years---unicef--who-europe). 13 March 2025.
5. Centro Nacional de Epidemiología (ISCIII). [Annual surveillance report on measles and rubella in Spain, 2024](https://cne.isciii.es/documents/d/cne/informe_sar-rub_2024_vf) (in Spanish). RENAVE; 2025.
6. Spanish Ministry of Health. [Sanidad reforzará la estrategia nacional para recuperar la eliminación del sarampión](https://www.lamoncloa.gob.es/serviciosdeprensa/notasprensa/sanidad14/paginas/2026/270126-sanidad-eliminacion-sarampion.aspx) (in Spanish). Press release, 27 January 2026.
7. Celentano DD, Szklo M. *Gordis Epidemiology*. 7th ed. Elsevier; 2024.
