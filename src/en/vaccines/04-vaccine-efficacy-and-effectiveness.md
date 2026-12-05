---
title: Vaccine efficacy and effectiveness
desc: How much a vaccine protects and how it is measured. The difference between efficacy (clinical trial) and effectiveness (real life), formulas with worked examples (cohort, test-negative case-control, screening method), direct and indirect effects, biases and why many cases occur in vaccinated people.
img: vacuna-eficacia-y-efectividad-vacu
img_alt: Volunteer receiving a vaccine in a clinical trial
img_pie: Vaccine efficacy compares the risk of disease with and without the vaccine.
health: si
grupo: How they work
rel: conceptos-y-metodos/riesgo-relativo, conceptos-y-metodos/ensayos-clinicos-aleatorizados, conceptos-y-metodos/estudios-de-casos-y-controles, vacunas/vacuna-de-la-gripe, conceptos-y-metodos/inmunidad-de-grupo, calculadoras/calculadora-de-tabla-2-2
---
**In brief**

- **What it is:** The **proportional reduction in the risk** of disease in vaccinated compared with unvaccinated people. It is called **efficacy** when measured in a randomised clinical trial and **effectiveness** when measured in the real population with observational studies.
- **What it is for:** Licensing vaccines, choosing between them, deciding whom to vaccinate and with what schedule, detecting waning protection and evaluating each influenza or COVID-19 season.
- **How it works:** VE = 1 − RR, where RR is the [relative risk](../../conceptos-y-metodos/riesgo-relativo/) of disease in vaccinated versus unvaccinated people. In case-control studies, VE = 1 − OR.
- **Limitations:** It depends on the outcome (infection, disease, hospitalisation, death), time since vaccination, variant or strain and population; observational studies are prone to biases that can inflate or reduce it.

## What it is

A vaccine efficacy (VE) of 80% does **not** mean that 20% of vaccinated people will fall ill, nor that the vaccine protects each person "80%". It means that, under the study conditions, **the risk of disease in vaccinated people is 80% lower** than in unvaccinated people.

| Term | Where it is measured | Question it answers |
|---|---|---|
| **Efficacy** | [Randomised clinical trial](../../conceptos-y-metodos/ensayos-clinicos-aleatorizados/), controlled conditions | Can the vaccine work? |
| **Effectiveness** | Real population: [cohorts](../../conceptos-y-metodos/estudios-de-cohortes/), [case-control](../../conceptos-y-metodos/estudios-de-casos-y-controles/), screening method | Does it work in practice, with its cold chain, incomplete schedules and older or ill people? |
| **Efficiency** | Economic evaluation | Is it worth its cost compared with other options? |
| **Impact** | Time series, before and after | How much has disease changed in the population after the programme? |

## How it is calculated

### Clinical trial or cohort

VE = (ARu − ARv) / ARu = 1 − (ARv / ARu) = 1 − RR

where AR is the attack rate (cases / people) in vaccinated (v) and unvaccinated (u) people.

**Example (invented):** a trial with 10,000 people per arm.

| Group | Cases | People | Attack rate |
|---|---|---|---|
| Vaccine | 20 | 10,000 | 0.2% |
| Placebo | 100 | 10,000 | 1.0% |

1. RR = 0.2 / 1.0 = 0.20.
2. VE = 1 − 0.20 = **0.80 (80%)**.
3. Absolute risk reduction = 1.0% − 0.2% = 0.8 percentage points.
4. Number needed to vaccinate = 1 / 0.008 = **125** people to prevent one case during follow-up.

Note step 4: VE is relative and changes little between mild and severe seasons, but the [number needed to treat](../../conceptos-y-metodos/numero-necesario-a-tratar/) (here, "to vaccinate") depends on baseline risk. You can repeat the calculation in the [2×2 table calculator](../../calculadoras/calculadora-de-tabla-2-2/).

### Test-negative case-control design

This is now the standard design for influenza, COVID-19 and RSV. People with the **same syndrome** (for example, acute respiratory infection) are tested: positives are the cases and negatives the controls. This partly equalises access to healthcare and the tendency to seek care.

VE = 1 − [ [odds ratio](../../conceptos-y-metodos/odds-ratio/) of vaccination in cases versus controls ]

**Example (invented):** 1,000 patients with influenza-like illness.

| | Vaccinated | Unvaccinated |
|---|---|---|
| Influenza positive (cases) | 80 | 320 |
| Influenza negative (controls) | 240 | 360 |

1. Odds of vaccination in cases = 80 / 320 = 0.25.
2. Odds in controls = 240 / 360 = 0.667.
3. OR = 0.25 / 0.667 = 0.375.
4. VE = 1 − 0.375 = **62.5%** (in practice adjusted for age, week, comorbidity and other factors with logistic regression).

### Screening method

Useful for a quick estimate when population coverage is known:

VE = 1 − [PCV / (1 − PCV)] × [(1 − PPV) / PPV]

where PCV is the proportion of cases vaccinated and PPV the proportion of the population vaccinated.

**Example (invented):** coverage of 90% (PPV = 0.90) and 50% of cases are vaccinated (PCV = 0.50). VE = 1 − (0.50/0.50) × (0.10/0.90) = 1 − 0.111 = **88.9%**.

## How it is interpreted

| VE | Rough interpretation | Examples |
|---|---|---|
| >90% | Very high | Two doses of MMR against measles (~97%) |
| 70-90% | High | Conjugate vaccines against invasive disease by included serotypes; R21 against clinical malaria in seasonal transmission areas (~75% at 12 months) |
| 40-70% | Moderate | Influenza vaccine in many seasons |
| <40% | Low | Influenza in mismatched seasons; RTS,S against clinical malaria over 4 years (~36% with four doses) |

A moderate VE applied to many people can prevent many cases: this is [Rose's paradox](../../prevencion-y-salud-publica/paradoja-de-la-prevencion-de-rose/) applied to vaccines.

### Direct, indirect, total and overall effects

Halloran and colleagues (1991) distinguished four effects when comparing populations with and without a vaccination programme: **direct** (vaccinated versus unvaccinated in the same population), **indirect** (unvaccinated in a vaccinated population versus unvaccinated in an unvaccinated population; this is [herd immunity](../../conceptos-y-metodos/inmunidad-de-grupo/)), **total** (the combination of both in the vaccinated person) and **overall** (the whole population with the programme versus without it). The fall in pneumococcal disease in adults after infants were vaccinated with conjugate vaccines is a classic example of an indirect effect.

## Real-world examples

- **Polio, 1954:** Thomas Francis's field trial of Salk's inactivated vaccine included more than 1.8 million American schoolchildren and estimated efficacy of 80-90% against paralytic polio. It was the largest public health trial of its time (see [polio in the 20th century](../../brotes-y-pandemias/polio-en-el-siglo-xx/)).
- **Influenza 2024/25 in Europe:** eight European studies (ECDC's VEBIS network and others) estimated in February 2025 interim effectiveness against influenza A of 32-53% in primary care and 33-56% in hospital, and at least 58% against influenza B; UKHSA contributed primary care and hospital estimates for the UK. In Spain, the SiVIRA system of the [National Centre of Epidemiology](../../guias-y-recursos/centro-nacional-de-epidemiologia-y-renave/) takes part in these estimates (see [flu vaccine](../vacuna-de-la-gripe/)).
- **COVID-19:** Comirnaty's 95% efficacy in the 2020 trial turned into much lower effectiveness against infection with Omicron and as months passed, while protection against hospitalisation remained high after boosters (see [mRNA vaccines](../vacunas-de-arnm/)).

## Effectiveness and limitations: biases

| Bias | What happens | Effect on VE |
|---|---|---|
| **Healthy vaccinee** | People who get vaccinated tend to look after themselves more and be less frail | Overestimates it ("protection" seen even against unrelated outcomes) |
| **Confounding by indication** | The sickest or oldest are vaccinated first | Underestimates it |
| **Misclassification** | Incomplete vaccination records or diagnoses | Usually biases it towards zero |
| **Depletion of susceptibles** | Unvaccinated people get infected and become immune, so the comparison group becomes "protected" | Mimics waning over time |
| **Prior infection** | Differs between groups | Variable |

In addition, VE depends on the **outcome**: it is usually higher against severe disease than against infection. And a vaccine may be **"all-or-nothing"** (fully protects a fraction of recipients) or **"leaky"** (partly reduces everyone's risk); the distinction matters for models.

## Debates and common errors

**Important:** "Most people in hospital are vaccinated, so the vaccine is useless." Example (invented): 1,000 people, 900 vaccinated and 100 unvaccinated; attack rate 10% in the unvaccinated and 2% in the vaccinated (VE = 80%). There are 10 unvaccinated cases and 18 vaccinated: **64% of cases are vaccinated** even though the vaccine reduces risk by 80%. With high coverage this is expected. What must be compared are **rates**, not counts, with their denominator (see [vaccine myths](../mitos-sobre-las-vacunas/)).

- **Confusing relative and absolute efficacy** in the press: both are correct and complement each other.
- **Comparing efficacies from different trials** (other strains, other populations, other outcomes) as if they were a race.
- **Reading a fall in VE as "the vaccine stops working"** without considering the variant, depletion of susceptibles or the outcome measured.

### Exam questions

1. **In a trial, the attack rate is 4% with placebo and 1% with vaccine. What is the efficacy?** VE = 1 − 1/4 = 75%.
2. **Which design is usually used to estimate influenza vaccine effectiveness each season?** The test-negative case-control design, with VE = 1 − adjusted OR.
3. **With 95% coverage and 90% VE, what percentage of cases would you expect in vaccinated people?** Solving the screening method: PCV ≈ 0.66; that is, about two thirds of cases will be vaccinated, which is consistent with a highly effective vaccine.

## Sources

1. Halloran ME, Haber M, Longini IM Jr, Struchiner CJ. Direct and indirect effects in vaccine efficacy and effectiveness. *Am J Epidemiol*. 1991;133(4):323-331.
2. Orenstein WA, Bernier RH, Dondero TJ, et al. Field evaluation of vaccine efficacy. *Bull World Health Organ*. 1985;63(6):1055-1068.
3. Jackson ML, Nelson JC. The test-negative design for estimating influenza vaccine effectiveness. *Vaccine*. 2013;31(17):2165-2168.
4. European vaccine effectiveness collaborative groups (VEBIS and others). Interim 2024/25 influenza vaccine effectiveness: eight European studies, September 2024 to January 2025. *Euro Surveill*. 2025;30(7):2500102.
5. Polack FP, Thomas SJ, Kitchin N, et al. Safety and efficacy of the BNT162b2 mRNA Covid-19 vaccine. *N Engl J Med*. 2020;383(27):2603-2615.
6. Datoo MS, Dicko A, Tinto H, et al. Safety and efficacy of malaria vaccine candidate R21/Matrix-M in African children: a multicentre, double-blind, randomised, phase 3 trial. *Lancet*. 2024;403(10426):533-544.
7. Celentano DD, Szklo M. *Gordis Epidemiology*. 7th ed. Philadelphia: Elsevier; 2024.
8. Francis T Jr, Korns RF, Voight RB, et al. An evaluation of the 1954 poliomyelitis vaccine trials: summary report. *Am J Public Health*. 1955;45(5 Pt 2):1-63.
