---
title: CONSORT
desc: CONSORT is the guideline for reporting randomised controlled trials. The current edition, CONSORT 2025, has 30 items and a new open science section. What it contains, what changed since 2010, extensions, the flow diagram and common mistakes.
img: guias--consort
img_alt: Data schema of clinical trials from ClinicalTrials.gov
img_pie: The flow diagram shows how many people entered each arm of the trial and how many reached the end.
health: si
grupo: Reporting guidelines
rel: conceptos-y-metodos/ensayos-clinicos-aleatorizados, conceptos-y-metodos/numero-necesario-a-tratar, conceptos-y-metodos/intervalos-de-confianza-y-valor-p, conceptos-y-metodos/sesgos-en-epidemiologia, guias-y-recursos/prisma
---
**In brief**

- **What it is:** The international guideline setting out what a paper reporting a **[randomised controlled trial](../../conceptos-y-metodos/ensayos-clinicos-aleatorizados/)** should contain: a checklist and a participant **flow diagram**.
- **Who publishes it:** The CONSORT Group (*Consolidated Standards of Reporting Trials*), linked to the Centre for Statistics in Medicine at the University of Oxford and the EQUATOR Network.
- **Current edition:** **CONSORT 2025**, published on 14 April 2025 simultaneously in the *BMJ*, *JAMA*, *The Lancet*, *Nature Medicine* and *PLOS Medicine*. It has **30 items** and replaces CONSORT 2010 (25 items).
- **Main change:** A new **open science** section (registration, protocol, statistical analysis plan, data sharing, funding and conflicts of interest), plus more detail on **harms** and on **patient and public involvement**.

## What CONSORT is

The randomised trial is the design that best controls [confounding](../../conceptos-y-metodos/confusion-y-modificacion-del-efecto/): by allocating participants at random, the groups end up alike in everything except the intervention. But only if randomisation is done properly and **concealed**, if losses do not differ between groups and if the analysis is the one that was planned. If the paper does not say so, readers cannot know, and methodological research in the 1990s showed that trials with unclear allocation concealment exaggerated treatment effects.

That led to the first **CONSORT statement in 1996** (*JAMA*), revised in **2001** and **2010**. The 2010 version, with 25 items, was the reference for fifteen years and was endorsed by hundreds of journals. In 2025 a full update was published, coordinated with that of its sister guideline for protocols, **SPIRIT 2025**.

## What CONSORT 2025 contains

The checklist has **30 items** grouped by section of the paper. The table summarises the content; exact numbering and full wording are in the official checklist.

| Section | What to report |
|---|---|
| Title and abstract | That it is a randomised trial; a structured summary of design, methods, results and conclusions |
| **Open science** (new) | Trial registration (registry name and number); where the protocol and statistical analysis plan can be accessed; data and code sharing; funding and conflicts of interest |
| Introduction | Background and rationale; specific objectives |
| Methods: design | Patient and public involvement (new); trial type (parallel, factorial, cluster…) and allocation ratio; important changes after the start, with reasons |
| Methods: participants and interventions | Setting and locations; eligibility criteria for participants and, where relevant, for sites and staff; interventions in enough detail to allow replication |
| Methods: outcomes | Prespecified primary and secondary outcomes, how and when measured; how **harms** were collected |
| Methods: size and randomisation | Sample size calculation; sequence generation; **allocation concealment** mechanism; who generated, enrolled and assigned |
| Methods: blinding and analysis | Who was blinded (participants, care providers, assessors) and how; statistical methods, including handling of missing data and additional analyses |
| Results | Flow diagram with numbers at each stage and losses with reasons; dates of recruitment and follow-up; how interventions were actually delivered; baseline characteristics; numbers analysed in each group; effect with its precision (95% CI), in **absolute and relative** terms for binary outcomes; harms in each group; ancillary analyses |
| Discussion | Interpretation consistent with results, balancing benefits and harms; limitations; generalisability |

Compared with CONSORT 2010, the authors **added seven items, revised three and deleted one**, and integrated elements from key extensions (harms, outcomes, describing interventions with TIDieR). They also released an **expanded checklist** with bullet points for each item and an explanation and elaboration paper with examples.

### The flow diagram

This is the most recognisable part of CONSORT. It covers four stages: **enrolment** (assessed for eligibility, excluded and why), **allocation** (how many to each group and how many received the allocated intervention), **follow-up** (losses and discontinuations with reasons) and **analysis** (how many were analysed and how many excluded). It shows at a glance whether losses were unequal, a classic source of [attrition bias](../../conceptos-y-metodos/sesgos-en-epidemiologia/).

## Why it matters: an example

*Hypothetical example.* A trial reports that a drug "cuts heart attacks by 33%". Under CONSORT the paper must give the absolute figures: 3% heart attacks in the control group versus 2% in the treated group over 5 years. The absolute risk reduction is 1% and the **[NNT](../../conceptos-y-metodos/numero-necesario-a-tratar/)** is 1 / 0.01 = **100**: 100 people must be treated for five years to prevent one heart attack. Together with the [confidence interval](../../conceptos-y-metodos/intervalos-de-confianza-y-valor-p/) and harms in each group, readers can now judge whether it is worthwhile. You can repeat the calculation with the [NNT calculator](../../calculadoras/calculadora-de-nnt/).

## Extensions

| Extension | Purpose |
|---|---|
| Cluster trials (2012) | When groups (practices, schools) rather than individuals are randomised |
| Non-inferiority and equivalence (2012) | When the aim is to show something is not worse |
| Pragmatic trials (2008) | Trials under real-world conditions |
| Non-pharmacological treatments (2017) | Surgery, rehabilitation, education |
| CONSORT Harms (2022) | Reporting of adverse effects (partly integrated in 2025) |
| CONSORT-Outcomes (2022) | Defining and reporting outcomes |
| CONSORT-AI (2020) | Interventions involving artificial intelligence |
| Pilot and feasibility trials (2016) | Studies preparing for a definitive trial |

The extensions will gradually be aligned with the 2025 structure. Trial **protocols** use **SPIRIT 2025**; intervention descriptions use **TIDieR**.

## How to use it

- **Before starting**: register the trial in a public registry (ClinicalTrials.gov, ISRCTN, the Spanish Clinical Studies Registry, the WHO ICTRP platform) and write the protocol using SPIRIT.
- **When writing**: complete the checklist with the page for each item and submit it. Most major journals require it.
- **When reading**: check allocation concealment, blinding, losses and whether the published primary outcome matches the registered one first. Risk of bias is assessed with Cochrane's **RoB 2** tool.
- **In systematic reviews**: the quality of trial reporting determines what a [systematic review](../../conceptos-y-metodos/revisiones-sistematicas-y-metaanalisis/) can do (see [PRISMA](../prisma/)).

## Common mistakes

- **Switching the primary outcome** from the registered one without saying so (outcome switching).
- **Giving only the relative risk reduction**. A relative risk without the absolute risk is uninformative.
- **Confusing randomisation with concealment**: a random sequence that recruiters can predict does not protect against selection bias.
- **Calling an analysis "intention to treat"** when participants were excluded.
- **Reporting p-values for baseline differences**: if randomisation was sound, any differences are due to chance by definition.
- **Staying silent on harms** or summarising them as "well tolerated".
- **Using CONSORT for an observational study** (that is what [STROBE](../strobe/) is for).

## Official links

- CONSORT 2025 and SPIRIT 2025 checklists and documents: consort-spirit.org
- EQUATOR Network: [equator-network.org](https://www.equator-network.org/reporting-guidelines/consort/)

## Sources

1. Hopewell S, Chan AW, Collins GS, Hróbjartsson A, Moher D, Schulz KF, et al. CONSORT 2025 statement: updated guideline for reporting randomised trials. *BMJ*. 2025;389:e081123. [doi:10.1136/bmj-2024-081123](https://doi.org/10.1136/bmj-2024-081123). Published simultaneously in *JAMA*, *Lancet*, *Nat Med* and *PLOS Med*.
2. Hopewell S, et al. CONSORT 2025 explanation and elaboration: updated guideline for reporting randomised trials. *BMJ*. 2025.
3. Chan AW, et al. SPIRIT 2025 statement: updated guideline for protocols of randomised trials. *BMJ*. 2025.
4. Schulz KF, Altman DG, Moher D; CONSORT Group. CONSORT 2010 statement: updated guidelines for reporting parallel group randomised trials. *BMJ*. 2010;340:c332.
5. Begg C, Cho M, Eastwood S, et al. Improving the quality of reporting of randomized controlled trials. The CONSORT statement. *JAMA*. 1996;276:637-9.
6. Campbell MK, Piaggio G, Elbourne DR, Altman DG. CONSORT 2010 statement: extension to cluster randomised trials. *BMJ*. 2012;345:e5661.
7. EQUATOR Network. [CONSORT](https://www.equator-network.org/reporting-guidelines/consort/). Accessed November 2026.

*Sources reviewed and updated in December 2026.*
