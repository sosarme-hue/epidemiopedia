---
title: Randomised controlled trials
desc: A randomised controlled trial allocates participants by chance to an intervention or a control so that their outcomes can be compared free of confounding. It is the reference standard for knowing whether a treatment or vaccine works. How trials are designed, how to read their results and their pitfalls.
img: concep-ensayos-clinicos-aleatoriza
img_alt: Clinical trial participant receiving an injection
img_pie: In a randomised trial, chance decides who receives the intervention and who receives the control.
health: si
grupo: Study designs
rel: conceptos-y-metodos/numero-necesario-a-tratar, conceptos-y-metodos/riesgo-relativo, conceptos-y-metodos/validez-interna-y-externa, guias-y-recursos/consort, personajes/james-lind, vacunas/eficacia-y-efectividad-vacunal
---
**In brief**

- **What it measures:** The **effect of an intervention** (drug, vaccine, programme, screening) by comparing a group that receives it with another that receives placebo, usual care or nothing, after **allocating them at random**.
- **How it is calculated:** From the risk in each group: relative risk (RR), relative risk reduction (RRR), absolute risk reduction (ARR) and number needed to treat (NNT = 1/ARR); in time-to-event studies, the hazard ratio (HR).
- **How it is interpreted:** If randomisation, allocation concealment and follow-up are sound, the difference between groups is due to the intervention or to chance, and chance is quantified by the confidence interval.
- **Common mistakes:** Reporting only the relative reduction; analysing "per protocol" instead of by intention to treat; trusting subgroups and surrogate outcomes; extrapolating to populations that were not studied.

## What a randomised controlled trial is

A **randomised controlled trial (RCT)** is an **experimental** study: the investigator **assigns** the exposure, and does so **by chance**. Participants are divided between an **intervention** group and a **control** group, followed for a period and compared on the frequency of an outcome defined in advance.

The great advantage of chance is that it distributes **all prognostic factors equally between the groups**, both those we know (age, sex, severity) and those we **neither know nor can measure**. No statistical adjustment in a [cohort study](../estudios-de-cohortes/) can achieve that. This is why the RCT is the design with the highest **internal validity** for answering "does this work?" and sits high in the [evidence hierarchy](../piramide-de-la-evidencia-y-grade/).

## A little history

- **James Lind (1747)** compared six treatments in twelve sailors with scurvy aboard HMS *Salisbury*; the two given oranges and lemons recovered quickly. It was a controlled trial, though not randomised (see [James Lind](../../personajes/james-lind/)).
- **Streptomycin and tuberculosis (Medical Research Council, 1948).** Regarded as the first modern RCT, with allocation by random numbers in sealed envelopes, designed by Austin Bradford Hill (see [Richard Doll and Austin Bradford Hill](../../personajes/richard-doll-y-austin-bradford-hill/)). Six-month mortality was 7% with streptomycin versus 27% in the control group.
- **The Salk vaccine (1954).** The field trial of the inactivated polio vaccine involved more than 1.8 million children, with a placebo-controlled, double-blind component (see [polio in the twentieth century](../../brotes-y-pandemias/polio-en-el-siglo-xx/)).
- **RECOVERY (2020-).** A UK platform trial which, in the middle of the [COVID-19 pandemic](../../brotes-y-pandemias/pandemia-de-covid-19/), showed within months that dexamethasone reduced 28-day mortality in hospitalised patients needing oxygen (22.9% versus 25.7% overall; rate ratio 0.83), and that hydroxychloroquine was of no benefit.

## Key elements of the design

| Element | What it is | What it protects against |
|---|---|---|
| **PICO question** | Population, Intervention, Comparator, Outcome | Lack of clarity and applicability |
| **Randomisation** | Allocation by a chance process (simple, blocked, stratified) | Confounding |
| **Allocation concealment** | The recruiter cannot know or predict the next patient's group | Selection bias |
| **Blinding (masking)** | Participants, clinicians and assessors do not know who receives what | Performance and detection bias |
| **Pre-specified primary outcome** | Registered in the protocol before starting | Selective outcome reporting |
| **Complete follow-up** | Few losses, similar in both groups | Attrition bias |
| **Intention-to-treat analysis** | Each participant is analysed in the group to which they were allocated | Preserves the benefits of randomisation |

**Important**: randomisation is not the same as allocation concealment. If the randomisation list is visible, the investigator may, consciously or not, decide whom to enrol; trials with poor concealment tend to exaggerate effects.

### Types of trial

- **Parallel**: each group receives a single intervention (the most common).
- **Crossover**: each participant receives both interventions in random order, with a washout period; useful in stable chronic conditions.
- **Factorial**: tests two interventions at once (A, B, A+B, neither).
- **Cluster**: health centres, schools or villages are randomised; typical of community interventions and of [vaccine](../../vacunas/eficacia-y-efectividad-vacunal/) trials when indirect effects matter.
- **Non-inferiority**: aims to show that a new treatment (cheaper or more convenient) is not worse than the standard beyond a pre-set margin.
- **Pragmatic versus explanatory**: the pragmatic trial evaluates the intervention under real-world conditions (effectiveness); the explanatory trial under ideal conditions (efficacy).
- **Adaptive and platform**: allow arms to be added or dropped based on interim results, as in RECOVERY.

### Phases of a medicine

| Phase | Participants | Main aim |
|---|---|---|
| I | Tens, often healthy volunteers | Safety, dose, pharmacokinetics |
| II | Hundreds of patients | Activity, optimal dose, safety |
| III | Hundreds to tens of thousands | Efficacy and safety against control; basis for authorisation |
| IV | General population after marketing | Rare effects, real-world effectiveness, pharmacovigilance |

In the European Union, Regulation (EU) No 536/2014 has required since 31 January 2025 that all medicines trials be managed through the EMA's single Clinical Trials Information System (CTIS); in Spain they are assessed by the AEMPS and a research ethics committee. In the UK, trials are authorised by the MHRA and a research ethics committee.

## How results are calculated

With the risk in each group (Rc in the control and Ri in the intervention group):

- `RR = Ri / Rc`
- `RRR = 1 − RR = (Rc − Ri) / Rc`
- `ARR = Rc − Ri`
- `NNT = 1 / ARR`

### Worked example (example, invented data)

A trial randomises 4,000 older people at risk of falls: 2,000 to an exercise programme and 2,000 to usual care. After one year, 150 in the exercise group and 200 in the control group have had a fracture.

1. Ri = 150 / 2,000 = 0.075 (7.5%).
2. Rc = 200 / 2,000 = 0.10 (10%).
3. RR = 0.075 / 0.10 = **0.75**.
4. RRR = 1 − 0.75 = **25%**.
5. ARR = 0.10 − 0.075 = 0.025 = **2.5 percentage points**.
6. NNT = 1 / 0.025 = **40**: 40 people need to join the programme for a year to prevent one fracture.
7. 95% confidence interval for the ARR: standard error = √[(0.075 × 0.925 / 2,000) + (0.10 × 0.90 / 2,000)] = √0.0000797 ≈ 0.0089; 95% CI = 0.025 ± 1.96 × 0.0089 = **0.8 to 4.2 points**. The NNT therefore ranges from about 24 to about 130.

The same result can be sold as "cuts fractures by 25%" or as "prevents one fracture for every 40 people treated". Both are true, but **only the second conveys the real benefit**. More in [relative risk](../riesgo-relativo/), [number needed to treat](../numero-necesario-a-tratar/) and the [NNT calculator](../../calculadoras/calculadora-de-nnt/). To plan how many participants are needed, see the [sample size calculator](../../calculadoras/calculadora-de-tamano-muestral/).

## How it is interpreted

| Result | Reading |
|---|---|
| RR < 1 with a 95% CI that excludes 1 | The intervention reduces the outcome; chance is an unlikely explanation |
| 95% CI including 1 | Compatible with benefit, with no effect and sometimes with harm; **it does not show that it "doesn't work"** |
| Benefit on a surrogate outcome (cholesterol, viral load) | Does not guarantee benefit on outcomes that matter (heart attacks, deaths) |
| Effect only in one subgroup | Suspect if not pre-specified; needs confirmation |
| Trial stopped early for benefit | Tends to overestimate the effect |

Interpreting the interval is covered in [confidence intervals and p values](../intervalos-de-confianza-y-valor-p/).

## Limits of the clinical trial

- **Limited external validity.** Participants are usually younger, with fewer conditions and more adherent than real patients; women, older people and minorities have historically been under-represented (see [internal and external validity](../validez-interna-y-externa/)).
- **Size and duration.** Trials detect common, short-term effects well, but not rare or late adverse effects: that is the job of pharmacovigilance (phase IV).
- **Ethics.** Randomisation is only ethical if there is **genuine uncertainty** (equipoise) about which option is better. Nobody can be randomised to smoking or poverty: many public health questions can only be answered with observational studies. The Declaration of Helsinki, revised by the World Medical Association in October 2024, sets out the principles.
- **Funding and publication.** Trials with negative results are published less often; that is why they must be registered before they start.

## Common mistakes, including in the media

- **Relative figures only**: "cuts risk by 50%" may mean going from 2 to 1 per 1,000.
- **Per-protocol analysis** presented as the main result: excluding those who dropped out breaks randomisation and usually inflates benefit.
- **"Not significant" = "does not work"**: a small trial may lack the power to detect a real effect.
- **Confusing efficacy with effectiveness**: what works in a trial may work less well in practice because of adherence or differences in the population.
- **Inadequate control group**: comparing with placebo when an effective treatment exists, or with a low dose of the comparator.

The guideline for reporting and critically reading an RCT is [CONSORT](../../guias-y-recursos/consort/), updated in April 2025 (CONSORT 2025, with 30 items and a new open science section). Individual trials are combined in [systematic reviews and meta-analyses](../revisiones-sistematicas-y-metaanalisis/), and their risk of bias is assessed with Cochrane's RoB 2 tool (see [bias in epidemiology](../sesgos-en-epidemiologia/)).

## Typical exam questions

**1. What is the main advantage of randomisation?** It distributes confounding factors, known and unknown, equally between the groups, so that differences can be attributed to the intervention or to chance.

**2. In a trial, mortality is 4% with treatment and 6% with placebo. What is the NNT?** ARR = 0.06 − 0.04 = 0.02; NNT = 1 / 0.02 = 50.

**3. What is intention-to-treat analysis?** Analysing every participant in the group to which they were allocated, whether or not they received the intervention; it preserves the comparability created by chance and reflects the effect of offering the intervention.

## Sources

1. Hopewell S, Chan AW, Collins GS, et al. CONSORT 2025 statement: updated guideline for reporting randomised trials. *BMJ*. 2025;389:e081123.
2. Celentano DD, Szklo M, Farag YMK. *Gordis Epidemiology*. 7th ed. Philadelphia: Elsevier; 2024.
3. World Medical Association. Declaration of Helsinki: ethical principles for medical research involving human participants. October 2024 revision.
4. Regulation (EU) No 536/2014 of the European Parliament and of the Council of 16 April 2014 on clinical trials on medicinal products for human use. *Official Journal of the European Union*. 2014;L158:1-76.
5. Medical Research Council. Streptomycin treatment of pulmonary tuberculosis. *Br Med J*. 1948;2(4582):769-782.
6. RECOVERY Collaborative Group; Horby P, Lim WS, Emberson JR, et al. Dexamethasone in hospitalized patients with Covid-19. *N Engl J Med*. 2021;384(8):693-704.
7. Sterne JAC, Savović J, Page MJ, et al. RoB 2: a revised tool for assessing risk of bias in randomised trials. *BMJ*. 2019;366:l4898.
8. Higgins JPT, Thomas J, Chandler J, et al., eds. [*Cochrane Handbook for Systematic Reviews of Interventions*, version 6.5](https://www.cochrane.org/authors/handbooks-and-manuals/handbook/current). Cochrane; 2024.
