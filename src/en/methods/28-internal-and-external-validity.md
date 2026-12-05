---
title: Internal and external validity
desc: Internal validity asks whether a study's result is true for its participants; external validity asks whether it applies to other people and places. Threats, a worked example of how the NNT changes when a trial is transferred, and real cases such as spironolactone and hormone therapy.
img: concep-validez-interna-y-externa
img_alt: Scientist pipetting in a laboratory
img_pie: A result can be true within a study and still not transfer in the same way to the whole population.
health: si
grupo: Error and validity
rel: conceptos-y-metodos/sesgos-en-epidemiologia, conceptos-y-metodos/confusion-y-modificacion-del-efecto, conceptos-y-metodos/ensayos-clinicos-aleatorizados, vacunas/eficacia-y-efectividad-vacunal, conceptos-y-metodos/numero-necesario-a-tratar, guias-y-recursos/consort
---
**In brief**

- **What it measures:** **Internal validity** is the degree to which a study's result reflects the truth **in the population studied**, free of bias and confounding. **External validity** (generalisability or transportability) is the degree to which that result applies **to other populations, places and times**.
- **How it is calculated:** There is no single formula. Internal validity is judged with risk-of-bias tools (RoB 2, ROBINS-I, ROBINS-E); external validity by comparing the participants and setting with the target population and, where possible, recalculating the absolute effect using the local baseline risk.
- **How it is interpreted:** Without internal validity there is nothing to generalise. A study can be flawless internally and of limited use elsewhere, and vice versa.
- **Common mistakes:** Assuming a randomised trial applies to any patient; transferring the relative risk without adjusting the absolute risk; dismissing a study as "unrepresentative" when its aim was explanatory.

## Two different questions

When reading any study, ask two questions, **in this order**:

1. **Is what it found true for its participants?** (internal validity)
2. **Is it also true for the people I want to apply it to?** (external validity)

The terms were popularised by the psychologist Donald Campbell in 1957 and are now part of the vocabulary of epidemiology, evidence-based medicine and policy evaluation. They should not be confused with **precision**, which depends on chance and sample size and is expressed through [confidence intervals](../intervalos-de-confianza-y-valor-p/).

## Internal validity and its threats

Internal validity is lost for three broad reasons, each with its own entry:

| Threat | Example | How to protect against it |
|---|---|---|
| **[Selection bias](../sesgos-en-epidemiologia/)** | Hospital controls with less exposure than the population | Controls from the same source population; minimise losses |
| **Information bias** | Recall bias in case-control studies | Prior records, blinding, validated instruments |
| **[Confounding](../confusion-y-modificacion-del-efecto/)** | Coffee and lung cancer confounded by smoking | Randomisation, adjustment, restriction, matching |

In a well-conducted [randomised controlled trial](../ensayos-clinicos-aleatorizados/), randomisation with allocation concealment, blinding and intention-to-treat analysis protect internal validity better than any other design. In observational studies ([cohort](../estudios-de-cohortes/), [case-control](../estudios-de-casos-y-controles/)), the current strategy is **target trial emulation**: designing the analysis as if it were a trial that cannot be run, to avoid errors such as immortal time bias. The **TARGET** guideline for reporting such studies was published in 2025.

## External validity: generalising and transporting

External validity depends on how **similar** the study participants and setting are to those where the result will be applied:

- **The people:** age, sex, severity, comorbidities, concomitant medicines, socioeconomic position. For decades trials excluded older people, pregnant women and people with several conditions, precisely those who receive the most medicines.
- **The intervention:** dose, adherence, staff experience, close trial follow-up versus everyday practice.
- **The setting:** health system, disease prevalence, circulating strains (crucial for vaccines), climate, culture.
- **Time:** a result from thirty years ago may not hold with today's treatments.

A different population does not automatically invalidate a result. What matters is whether there is a reason to think the **effect** changes in it, that is, whether there is [effect modification](../confusion-y-modificacion-del-efecto/) by those characteristics. Relative effects usually transfer better than absolute ones.

### Worked example: transferring a trial (invented example)

A trial in high-risk people shows that a drug reduces heart attacks with an **RR of 0.75** (a 25% relative reduction). The five-year risk in the control group was **10%**.

- Absolute risk reduction (ARR) = 10% × 0.25 = **2.5%**.
- [Number needed to treat](../numero-necesario-a-tratar/) (NNT) = 1 / 0.025 = **40**.

A general practice wants to use it in low-risk people, with a five-year baseline risk of **2%**. Assuming the RR holds:

- ARR = 2% × 0.25 = **0.5%**.
- NNT = 1 / 0.005 = **200**.

The same relative effect means treating five times as many people to prevent one heart attack, with the same adverse effects per person treated. If adverse effects are also more frequent in that population (older, for example), the balance may tip the other way. That is why **a relative risk without the absolute risk tells you nothing**.

## Real cases

**Spironolactone in heart failure.** The RALES trial (1999) showed that spironolactone reduced mortality in severe heart failure, in selected participants with close monitoring of potassium and kidney function. After publication, a study in Ontario (Juurlink and colleagues, *NEJM*, 2004) observed a marked rise in hospital admissions and deaths from hyperkalaemia in older people: in practice the drug was prescribed to patients unlike those in the trial and without the same monitoring. The trial had internal validity; the problem was extrapolation.

**Menopausal hormone therapy.** Observational studies suggested it protected against heart attacks; the Women's Health Initiative trial (2002) found the opposite. Part of the discrepancy was confounding (users were healthier to begin with), and part was differences in population: trial participants were on average about 63 years old, many long past the menopause, whereas cohort participants usually started treatment close to it. Internal and external validity together help explain [why one study says one thing and another the opposite](../../preguntas-frecuentes/por-que-un-estudio-dice-una-cosa-y-otro-la-contraria/).

**Vaccines: efficacy versus effectiveness.** Efficacy in a trial (ideal conditions) is usually higher than **effectiveness** in the population (cold chain, incomplete schedules, new variants, older or immunocompromised people). See [vaccine efficacy and effectiveness](../../vacunas/eficacia-y-efectividad-vacunal/).

## The dilemma: explanatory versus pragmatic

Gaining internal validity often costs external validity: strict inclusion criteria, monitored adherence and expert centres reduce "noise" but move the study away from real life.

| | Explanatory trial | Pragmatic trial |
|---|---|---|
| Question | Can it work under ideal conditions? | Does it work in routine practice? |
| Participants | Highly selected | Those who will actually be treated |
| Intervention | Rigid protocol, monitored adherence | Flexible, as in everyday care |
| Internal validity | Maximal | High, if randomised |
| External validity | Limited | Greater |

The **PRECIS-2** tool (Loudon and colleagues, *BMJ*, 2015) helps place a trial on that continuum across nine domains. The [CONSORT](../../guias-y-recursos/consort/) guideline asks for an explicit section on generalisability, and [STROBE](../../guias-y-recursos/strobe/) asks for it in observational studies.

## How to judge external validity when reading a study

- Who was **excluded**, and how many of those screened were eventually enrolled?
- Does table 1 look like my patients or my population?
- Are there relevant **subgroups** (age, sex, severity) with different results, planned in advance?
- Is the intervention **reproducible** in my setting?
- What is the **baseline risk** in my population, and what would the absolute effect be?
- Do other studies in other settings confirm it? [Systematic reviews](../revisiones-sistematicas-y-metaanalisis/) and the [GRADE](../piramide-de-la-evidencia-y-grade/) system (the "indirectness" domain) partly answer this question.

**Important**: a study with an unrepresentative sample can have excellent internal validity. Statistical representativeness is essential for estimating a prevalence (for example, in a [cross-sectional study](../estudios-transversales/)), but not always for estimating a causal effect.

## Common mistakes, including in the media

- "**A study in mice shows…**": almost no external validity for people.
- "**The study is from another country, so it doesn't apply here**": not necessarily; ask whether there is any reason for the effect to differ.
- Generalising from a small subgroup or a single hospital.
- Applying to individuals what was seen in an [ecological study](../estudios-ecologicos/) (the ecological fallacy).

## Typical exam questions

**1. A trial with very strict exclusion criteria has highly reliable results, but clinicians hesitate to apply them. Which type of validity is in question?** Answer: **external validity**.

**2. An RR of 0.8 obtained in a population with a baseline risk of 20% is applied to one with a risk of 5%. What is the NNT in each?** Answer: ARR 4% (NNT 25) versus ARR 1% (NNT 100).

**3. Which comes first, internal or external validity?** Answer: **internal**; a biased result does not deserve to be generalised.

## Sources

1. Celentano DD, Szklo M, Farag YMK. *Gordis Epidemiology*. 7th ed. Philadelphia: Elsevier; 2024.
2. Cashin AG, Hansford HJ, Hernán MA, et al. Transparent reporting of observational studies emulating a target trial: the TARGET statement. *JAMA*. 2025;334(12):1084-1093.
3. Higgins JPT, Morgan RL, Rooney AA, et al. A tool to assess risk of bias in non-randomized follow-up studies of exposure effects (ROBINS-E). *Environ Int*. 2024;186:108602.
4. Hernán MA, Robins JM. *Causal Inference: What If*. Boca Raton: Chapman & Hall/CRC; 2020 (online revision 2024).
5. Loudon K, Treweek S, Sullivan F, et al. The PRECIS-2 tool: designing trials that are fit for purpose. *BMJ*. 2015;350:h2147.
6. Juurlink DN, Mamdani MM, Lee DS, et al. Rates of hyperkalemia after publication of the Randomized Aldactone Evaluation Study. *N Engl J Med*. 2004;351(6):543-551.
7. Writing Group for the Women's Health Initiative Investigators. Risks and benefits of estrogen plus progestin in healthy postmenopausal women. *JAMA*. 2002;288(3):321-333.
8. Rothwell PM. External validity of randomised controlled trials: "to whom do the results of this trial apply?". *Lancet*. 2005;365:82-93.
9. Lash TL, VanderWeele TJ, Haneuse S, Rothman KJ. *Modern Epidemiology*. 4th ed. Philadelphia: Wolters Kluwer; 2021.
