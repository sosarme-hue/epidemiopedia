---
title: Herd immunity
desc: When a large enough share of the population is immune, the chain of transmission breaks and people who cannot be vaccinated are protected too. How the threshold (1 − 1/R0) is calculated, why measles demands 95% two-dose coverage and which mistakes keep recurring.
img: concep-inmunidad-de-grupo
img_alt: Mass vaccination site
img_pie: The more immune people there are, the fewer routes an infectious agent finds to spread.
health: si
grupo: Infection dynamics
rel: conceptos-y-metodos/numero-reproductivo-basico-y-efectivo, calculadoras/calculadora-de-inmunidad-de-grupo, vacunas/eficacia-y-efectividad-vacunal, vacunas/vacuna-triple-virica, vacunas/reticencia-vacunal, enfermedades/sarampion
---
**In brief**

- **What it measures:** **Herd immunity** (or community immunity) is the indirect protection that susceptible people receive when there are enough immune people around them for the agent to be unable to keep spreading. The **herd immunity threshold** is the proportion of immune people above which each case generates, on average, fewer than one new case.
- **How it is calculated:** Threshold = **1 − 1/R0**. The vaccine coverage needed is that threshold divided by vaccine effectiveness: **Vc = (1 − 1/R0) / E**.
- **How it is interpreted:** The more transmissible an infection, the higher the threshold: around 92-94% immune for measles, compared with roughly 80-85% for diphtheria or rubella.
- **Common mistakes:** Believing that the national average is enough (pockets of unvaccinated people break the protection), assuming that every vaccine generates herd immunity (tetanus vaccine does not) and thinking it can be reached by "letting the infection run" without an enormous cost in lives.

## What herd immunity is

An infection transmitted from person to person needs to find **susceptible hosts**, the last link in the [chain of infection](../cadena-de-transmision/). If much of the population is immune, through vaccination or previous infection, a case has few opportunities to infect anyone and the chain is broken before it reaches those who remain susceptible.

This indirect protection benefits above all those who **cannot be vaccinated or respond poorly to vaccines**: infants too young for the [MMR vaccine](../../vacunas/vacuna-triple-virica/), people with severe immunosuppression, people receiving chemotherapy, and those in whom the vaccine did not work. That is why vaccination is described as an individual act with a collective benefit, a good example of [Rose's prevention paradox](../../prevencion-y-salud-publica/paradoja-de-la-prevencion-de-rose/): the benefit is huge for the population and almost invisible to each individual.

The term *herd immunity* arose in veterinary medicine in the early 20th century and was popularised in human epidemiology by **Topley and Wilson** in 1923, based on experiments in mice. In 1933, **A. W. Hedrich** studied measles epidemics in Baltimore between 1900 and 1931 and observed that they stopped when the proportion of immune children reached a certain level, even though many children were still susceptible.

## The formula

### From the reproduction number to the threshold

The [basic reproduction number (R0)](../numero-reproductivo-basico-y-efectivo/) is the average number of secondary cases produced by one case in a fully susceptible population. If a proportion **p** of the population is immune, the effective reproduction number is:

`R = R0 × (1 − p)`

The epidemic cannot grow if R < 1. Rearranging:

`Herd immunity threshold (p*) = 1 − 1/R0`

### From the threshold to vaccine coverage

No vaccine protects 100% of people. If its effectiveness against infection is **E**, the coverage needed is:

`Vc = (1 − 1/R0) / E`

If the result exceeds 100%, the target is **unattainable** with that vaccine and schedule: extra doses, better vaccines or other measures are needed.

### Step-by-step worked example

**Example (invented, with realistic values).** An infection like measles, with R0 = 15. [Vaccine](../../vacunas/eficacia-y-efectividad-vacunal/) effectiveness is 93% with one dose and 97% with two.

1. **Threshold:** p* = 1 − 1/15 = 1 − 0.067 = **0.933** → 93.3% of the population needs to be immune.
2. **With one dose:** Vc = 0.933 / 0.93 = **1.003** → more than 100%. With a single dose the threshold cannot be reached, even if everyone is vaccinated.
3. **With two doses:** Vc = 0.933 / 0.97 = **0.962** → just over 96% of the population needs two doses.
4. **Check:** if 96% receive two doses, the immune proportion is 0.96 × 0.97 = 0.931, and R = 15 × (1 − 0.931) ≈ **1.03**. Right at the limit: any pocket of unvaccinated people will allow outbreaks.

This calculation explains why the WHO sets a measles target of **at least 95% coverage with two doses** in every district, not just as a national average. You can repeat it with other values in the [herd immunity threshold calculator](../../calculadoras/calculadora-de-inmunidad-de-grupo/).

**Second example (invented): a pocket of low coverage.** A country has 95% average coverage, but in one particular school only 70% of pupils have had two doses. For measles (R0 = 15, E = 0.97): immune proportion = 0.70 × 0.97 = 0.679; local R = 15 × (1 − 0.679) ≈ **4.8**. Even though the national average is good, in that school each case can generate almost five more.

## Indicative thresholds by disease

R0 values depend on the population (density, age structure, contact patterns), so the table is only indicative. These are the ranges commonly cited in the classic literature (Fine et al., 2011, based on Anderson and May).

| Infection | Transmission | Indicative R0 | Threshold (1 − 1/R0) |
|---|---|---|---|
| [Measles](../../enfermedades/sarampion/) | Airborne | 12-18 | 92-94% |
| Pertussis (whooping cough) | Respiratory droplets | 12-17 | 92-94% |
| Diphtheria | Droplets, contact | 6-7 | ≈ 83-86% |
| Rubella | Droplets | 6-7 | ≈ 83-86% |
| Smallpox | Droplets, contact | 5-7 | 80-86% |
| Mumps | Droplets | 4-7 | 75-86% |
| [Poliomyelitis](../../enfermedades/poliomielitis/) | Faecal-oral | Highly variable (2-20) | 50-95% |
| Seasonal influenza | Droplets, airborne | Usually low (around 1.2-2) | Low, but immunity wanes and the virus changes |

## How to interpret it

| Situation | What it means |
|---|---|
| Immune proportion above the threshold | Imported cases and small outbreaks can occur, but they die out on their own |
| Immune proportion slightly below the threshold | Increasingly large outbreaks as susceptible people accumulate (unvaccinated cohorts add up year after year) |
| High average with pockets of low coverage | Localised outbreaks in particular communities, schools or neighbourhoods |
| Vaccine that protects against disease but little against infection | Good individual protection, small herd effect |

## Which vaccines it works for (and which it does not)

**Important**: herd immunity exists only when the vaccine **reduces infection or transmission**, not just disease, and when the infection spreads **between people**.

- **Clear herd effect:** measles, rubella, mumps, chickenpox, *Haemophilus influenzae* type b, meningococcal C and pneumococcal conjugate vaccines (which reduce nasopharyngeal carriage in children and, with it, disease in unvaccinated older people; see [pneumococcal vaccines](../../vacunas/vacunas-frente-al-neumococo/)) and HPV (vaccinating girls also reduced genital warts in unvaccinated heterosexual boys; see [HPV vaccine](../../vacunas/vacuna-del-vph/)).
- **Limited herd effect:** pertussis with acellular vaccines, which prevent severe disease well but infection and transmission less so; this is why the key strategy for protecting newborns is [vaccination in pregnancy](../../vacunas/vacunacion-en-el-embarazo/).
- **No herd effect:** tetanus (the toxin-producing bacterium is acquired from the environment, not from other people). Each person is protected only if vaccinated.
- **A nuance with polio:** the oral (live attenuated) vaccine induces intestinal immunity and better interrupts faecal-oral transmission; the inactivated vaccine protects very well against paralysis but less against shedding of the virus.

## Real examples

### The eradication of smallpox

Smallpox was not eradicated by reaching 100% coverage but by combining high coverage with **surveillance and containment**: active case finding and ring vaccination of contacts. The campaign, led by [Donald A. Henderson](../../personajes/donald-a-henderson/), ended with the last natural case in 1977 (see [smallpox eradication](../../brotes-y-pandemias/erradicacion-de-la-viruela/)).

### The return of measles

According to WHO and UNICEF estimates published in July 2025, in **2024** **84%** of the world's children received the first dose of measles vaccine and only **76%** the second, far short of the 95% needed. The WHO European Region reported more than 127,000 cases in 2024, the highest figure in over 25 years.

In **Spain**, 2024 coverage was **97.3%** for the first dose of MMR and **93.8%** for the second (provisional Ministry of Health data). In **January 2026** the WHO regional verification commission withdrew Spain's measles elimination status, along with that of the United Kingdom, Austria and three other countries, based on 2024 data. In **England**, second-dose MMR coverage at age five was 83.7% in 2024-25 (UKHSA COVER programme), with no upper-tier local authority reaching 95%. Spain's Ministry of Health announced a strengthened strategy to regain the status, which requires at least 36 months without endemic transmission. The FAQ [why is measles coming back?](../../preguntas-frecuentes/por-que-vuelve-el-sarampion/) explains this further.

### COVID-19: a threshold that moved

Early in the pandemic R0 was estimated at 2.5-3 and the threshold at 60-70%. Stable herd immunity was never reached because **more transmissible variants emerged** (raising R0), protection against infection **waned within months** and vaccines protected much better against severe disease than against infection. [COVID-19](../../enfermedades/covid-19/) became endemic, with recurrent waves.

## Common mistakes in interpretation

**Important**: the 1 − 1/R0 threshold comes from a model with **homogeneous mixing**, in which anyone can infect anyone. In reality contacts cluster by age, household, school and community, and that changes the real threshold.

- **"The national average is enough."** Pockets of unvaccinated people, due to [vaccine hesitancy](../../vacunas/reticencia-vacunal/) or lack of access, sustain outbreaks even when the average is high.
- **"Let's reach herd immunity by letting people get infected."** In 2020 the Great Barrington Declaration proposed protecting only the vulnerable and letting the virus circulate; most of the scientific community rejected it (John Snow Memorandum, *The Lancet*, 2020) because of its cost in deaths, the impossibility of isolating vulnerable people and the limited duration of immunity.
- **Ignoring overshoot.** An uncontrolled epidemic does not stop when it reaches the threshold: it carries on until many more people are infected (see [epidemic models](../modelos-epidemiologicos/)).
- **"If everyone else is vaccinated, I don't need to be."** If many people think this way, coverage falls below the threshold and protection disappears for everyone. This and other arguments are covered in [vaccine myths](../../vacunas/mitos-sobre-las-vacunas/).

## Typical exam questions

**1. If an infection's R0 is 5, what is the herd immunity threshold?** 1 − 1/5 = 0.80 → 80%.

**2. With R0 = 5 and a vaccine with 90% effectiveness, what coverage is needed?** 0.80 / 0.90 = 0.89 → 89%.

**3. Why does tetanus vaccination not generate herd immunity?** Because tetanus is not transmitted from person to person: the spores are in the environment. Surrounding a person with vaccinated people does not protect them.

## Sources

1. Fine P, Eames K, Heymann DL. "Herd immunity": a rough guide. *Clin Infect Dis*. 2011;52(7):911-916.
2. Anderson RM, May RM. *Infectious Diseases of Humans: Dynamics and Control*. Oxford: Oxford University Press; 1991.
3. Topley WWC, Wilson GS. The spread of bacterial infection. The problem of herd-immunity. *J Hyg (Lond)*. 1923;21(3):243-249.
4. World Health Organization, UNICEF. [Global childhood vaccination coverage holds steady, yet over 14 million infants remain unvaccinated](https://www.who.int/news/item/15-07-2025-global-childhood-vaccination-coverage-holds-steady-yet-over-14-million-infants-remain-unvaccinated-who-unicef). Press release, 15 July 2025.
5. Spanish Ministry of Health. [Sanidad reforzará la estrategia nacional para recuperar la eliminación del sarampión](https://www.lamoncloa.gob.es/serviciosdeprensa/notasprensa/sanidad14/paginas/2026/270126-sanidad-eliminacion-sarampion.aspx). Press release, 27 January 2026.
6. UK Health Security Agency. [Vaccination coverage statistics for children aged up to 5 years in England (COVER programme): April 2024 to March 2025](https://www.gov.uk/government/statistics/cover-of-vaccination-evaluated-rapidly-cover-programme-annual-reports/vaccination-coverage-statistics-for-children-aged-up-to-5-years-england-cover-programme-report-april-2024-to-march-2025). London: UKHSA; 2025.
7. Alwan NA, Burgess RA, Ashworth S, et al. Scientific consensus on the COVID-19 pandemic: we need to act now. *Lancet*. 2020;396(10260):e71-e72.
8. Celentano DD, Szklo M. *Gordis Epidemiology*. 7th ed. Philadelphia: Elsevier; 2024.
