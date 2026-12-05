---
title: Investigating an outbreak step by step
desc: How epidemiologists investigate an outbreak, from the first phone call to the final report: confirm it exists, define a case, find cases, describe by time, place and person, generate and test hypotheses, control and communicate. With a worked attack-rate example and real cases.
img: vigila-investigacion-de-un-brote-p
img_alt: Public health team investigating a cholera outbreak in Bangladesh
img_pie: An outbreak investigation combines fieldwork, laboratory work and epidemiological analysis.
health: si
grupo: Outbreak response
rel: vigilancia-y-control/la-curva-epidemica, conceptos-y-metodos/riesgo-relativo, conceptos-y-metodos/estudios-de-casos-y-controles, brotes-y-pandemias/el-colera-de-broad-street-1854, brotes-y-pandemias/brote-de-e-coli-en-alemania-2011, vigilancia-y-control/estudio-de-contactos
---
**In brief**

- **What it is:** The structured procedure public health uses when more cases than expected of a disease appear in a particular place and time: finding out what is happening, why, and how to stop it.
- **What it is for:** Interrupting transmission, finding the source (a food, a water supply, a cooling tower, a person), protecting those exposed and learning how to prevent future outbreaks.
- **How it works:** A sequence of roughly ten to thirteen steps (confirm the outbreak, verify the diagnosis, define a case, find cases, describe, generate and test hypotheses, control, monitor and communicate) that overlap in practice: **control measures do not wait until the end**.
- **Limitations:** Time pressure, recall bias among interviewees, samples that no longer exist, too few cases to reach statistical significance and sources that are never identified.

## What it is

An **outbreak** is the occurrence of more cases than expected, linked to one another, in a given population, place and period. In the practice of Spain's National Epidemiological Surveillance Network (RENAVE), **two or more cases** with an epidemiological link already count as an outbreak, and **a single case** of certain rare or eliminated diseases (for example diphtheria, poliomyelitis or botulism) is treated as an alert requiring immediate investigation. Outbreaks of any disease must be notified urgently (see [notifiable diseases](../enfermedades-de-declaracion-obligatoria/)).

The classic model is [John Snow](../../personajes/john-snow/) and the [Broad Street cholera outbreak](../../brotes-y-pandemias/el-colera-de-broad-street-1854/) of 1854: he counted cases, plotted them on a map, compared those who drank from one pump with those who did not, and proposed a measure. Today investigations add laboratory work, genomic sequencing and statistics, but the logic is the same.

The volume is huge: according to the EFSA and ECDC *One Health* zoonoses report (published in December 2025), in **2024** European Union countries reported **6,558 foodborne outbreaks**, with **62,481 cases**, 3,336 hospitalisations and 53 deaths; *Salmonella*, norovirus and *Campylobacter* were the most common identified causes.

## How it works: the steps

The CDC manual *Principles of Epidemiology in Public Health Practice* describes thirteen steps; the ECDC field epidemiology manual groups them similarly. They are not a linear recipe: several happen at once.

| Step | What is done | Key question |
|---|---|---|
| 1. Prepare for fieldwork | Assemble the team (epidemiology, laboratory, environmental health, food safety), review the literature, permissions, sampling kits | Who does what? |
| 2. Establish that an outbreak exists | Compare observed with expected cases (surveillance data from previous years) | Is there a real excess or an artefact? |
| 3. Verify the diagnosis | Review clinical records, confirm in the laboratory, talk to clinicians | Is it the disease we think? |
| 4. Define a case | Clinical and laboratory criteria plus **time, place and person**; confirmed, probable and possible categories | Whom do we count? |
| 5. Find cases systematically | Calls to health centres and laboratories, attendee lists, active case finding | How many are there really? |
| 6. Descriptive epidemiology | [Epidemic curve](../la-curva-epidemica/), map, age and sex table | When, where and who? |
| 7. Generate hypotheses | In-depth exploratory interviews with early cases | What do they have in common? |
| 8. Test hypotheses | Retrospective cohort study (closed group) or case-control study (open population) | Which exposure explains the cases? |
| 9. Reconsider and refine | If nothing fits, re-interview, widen the definition, look for new sources | Are we missing something? |
| 10. Reconcile with laboratory and environment | Samples of food, water, surfaces; typing and [sequencing](../vigilancia-genomica/) | Do patient and source strains match? |
| 11. Implement control measures | Withdraw the food, close the facility, [isolate](../aislamiento-y-cuarentena/), vaccinate, give chemoprophylaxis, [trace contacts](../estudio-de-contactos/) | How do we stop it now? |
| 12. Maintain surveillance | Keep or strengthen surveillance to see whether measures work | Are new cases appearing? |
| 13. Communicate | Report to authorities, those affected, the media and, where appropriate, publish | What have we learnt? |

**Important:** if there is an obvious and dangerous source (a contaminated food batch, a swimming pool with failed chlorination), measures are applied **as soon as there is reasonable evidence**, without waiting for statistical confirmation. Prudence in public health means acting on the best available evidence and correcting course later.

### Worked example: a wedding

**Example (invented data):** after a wedding with 120 guests, 46 develop diarrhoea and vomiting 12 to 48 hours later. Because the guest list is closed, a **retrospective cohort study** is carried out: everyone is interviewed about what they ate.

| Food | Ate: ill / total | Attack rate in exposed | Did not eat: ill / total | Attack rate in unexposed | [Relative risk](../../conceptos-y-metodos/riesgo-relativo/) |
|---|---|---|---|---|---|
| Seafood salad | 40 / 60 | 66.7% | 6 / 60 | 10.0% | **6.7** |
| Roast chicken | 30 / 85 | 35.3% | 16 / 35 | 45.7% | 0.8 |
| Cake | 38 / 100 | 38.0% | 8 / 20 | 40.0% | 0.95 |

Step by step for the salad:

1. Attack rate in exposed = 40 / 60 = 0.667 (66.7%).
2. Attack rate in unexposed = 6 / 60 = 0.10 (10%).
3. RR = 0.667 / 0.10 = **6.7**: those who ate the salad had almost seven times the risk.
4. The salad also **accounts for most cases**: 40 of the 46 ill guests ate it (87%). A good candidate must have a high RR **and** explain most of the cases.

The six ill guests who did not eat salad may reflect cross-contamination, recall errors or secondary transmission (norovirus spreads from person to person). The 12-48-hour incubation period and vomiting point to [norovirus](../../enfermedades/norovirus/); this would be confirmed by stool PCR and kitchen inspection.

If the population is not closed (cases scattered across a city), a [case-control study](../../conceptos-y-metodos/estudios-de-casos-y-controles/) is used and the [odds ratio](../../conceptos-y-metodos/odds-ratio/) is calculated.

## Real examples in Spain and worldwide

- **Toxic oil syndrome (1981).** Spain's largest foodborne outbreak was attributed, through epidemiological studies, to denatured rapeseed oil sold in bulk (see [toxic oil syndrome](../../brotes-y-pandemias/sindrome-del-aceite-toxico-1981/)).
- **Shiga toxin-producing E. coli in Germany (2011).** Epidemiology pointed to fenugreek sprouts before the laboratory did, after Spanish cucumbers had been wrongly blamed, a premature accusation with heavy economic losses (see [E. coli outbreak in Germany](../../brotes-y-pandemias/brote-de-e-coli-en-alemania-2011/)).
- **Legionnaires' disease.** Community outbreaks of legionellosis in Spain are investigated by overlaying cases' homes and movements on the census of cooling towers, and comparing clinical and environmental strains.
- **Listeriosis (2019).** The [listeriosis](../../enfermedades/listeriosis/) outbreak linked to a stuffed meat product in Andalusia, with more than 200 cases, showed the importance of rapid alerts and product recall.
- **Cross-border salmonellosis.** ECDC and EFSA publish rapid outbreak assessments of multi-country outbreaks in which whole-genome sequencing links cases in several countries that would otherwise look sporadic (see salmonellosis). In the UK, UKHSA routinely sequences *Salmonella* and STEC isolates for the same purpose.

## Effectiveness and limitations

A well-conducted investigation identifies the source in a variable proportion of outbreaks: in the European report for 2024, in many foodborne outbreaks the evidence linking the food was only "weak". The most frequent obstacles are:

- **Recall bias:** nobody remembers well what they ate five days ago.
- **Time:** by the time a food is suspected, it has been eaten or thrown away.
- **Few cases:** wide confidence intervals; an RR of 3 with 15 cases may not be significant (see [confidence intervals and p-values](../../conceptos-y-metodos/intervalos-de-confianza-y-valor-p/)).
- **Misclassification:** too broad a case definition dilutes the association; too strict a definition misses cases.
- **Multiple comparisons:** ask about 40 foods and one will come out "significant" by chance.

## Current situation

**Whole-genome sequencing** has changed detection: many outbreaks are now discovered because the laboratory finds near-identical isolates in people who do not know each other. Spain's Law 7/2025 created the **State Public Health Agency**, which will coordinate the response to alerts with the regions; fieldwork remains the responsibility of regional public health services. Internationally, the [International Health Regulations](../reglamento-sanitario-internacional/), with the 2024 amendments in force since September 2025, require notification to WHO of events that may constitute a public health emergency of international concern.

## Debates and common mistakes

- **"We must be certain first."** Waiting for statistical certainty can cost cases; proportionate measures are taken on reasonable evidence.
- **Naming culprits too early.** The 2011 cucumber episode shows that communicating a hypothesis as a finding has costs ([risk communication](../comunicacion-de-riesgos/)).
- **Confusing correlation and causation.** An association in an outbreak needs plausibility, correct temporality and, where possible, laboratory confirmation ([causality and the Bradford Hill criteria](../../conceptos-y-metodos/causalidad-y-criterios-de-bradford-hill/)).
- **Not closing the outbreak.** It is usually declared over when **two maximum incubation periods** pass without new cases, and it should always end with a report.

## Sources

1. European Food Safety Authority, European Centre for Disease Prevention and Control. The European Union One Health 2024 Zoonoses Report. *EFSA Journal*. 2025. doi:10.2903/j.efsa.2025.9759
2. Centers for Disease Control and Prevention. *Principles of Epidemiology in Public Health Practice*. 3rd ed. Atlanta: CDC; 2012. Lesson 6: investigating an outbreak.
3. European Centre for Disease Prevention and Control. *Field Epidemiology Manual (FEM wiki)*: outbreak investigation. Stockholm: ECDC; accessed 2026.
4. Rasmussen SA, Goodman RA, eds. *The CDC Field Epidemiology Manual*. New York: Oxford University Press; 2019.
5. Centro Nacional de Epidemiología (ISCIII). *Protocolos de la Red Nacional de Vigilancia Epidemiológica*. Madrid: ISCIII; periodic updates.
6. Ley 7/2025, de 28 de julio, por la que se crea la Agencia Estatal de Salud Pública y se modifica la Ley 33/2011, General de Salud Pública. *BOE*, 29 July 2025.
7. Celentano DD, Szklo M. *Gordis Epidemiology*. 7th ed. Philadelphia: Elsevier; 2024.
