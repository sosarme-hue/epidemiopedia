---
title: Evidence hierarchy and GRADE
desc: The evidence pyramid ranks study designs by their risk of bias; GRADE goes further and rates the certainty of each outcome (high, moderate, low or very low) and the strength of recommendations. How they work, a worked example and common mistakes.
img: concep-piramide-de-la-evidencia-y-
img_alt: Medical library with scientific journals
img_pie: The evidence pyramid places the designs most prone to bias at the base and syntheses of trials at the top.
health: si
grupo: Study designs
rel: conceptos-y-metodos/revisiones-sistematicas-y-metaanalisis, conceptos-y-metodos/ensayos-clinicos-aleatorizados, conceptos-y-metodos/causalidad-y-criterios-de-bradford-hill, conceptos-y-metodos/sesgos-en-epidemiologia, guias-y-recursos/organizacion-mundial-de-la-salud
---
**In brief**

- **What it measures:** How **confident** we can be that an estimated effect is close to the true one. The pyramid does this quickly, by **design**; GRADE does it more finely, **outcome by outcome**.
- **How it is calculated:** In GRADE, randomised trials start at **high** certainty and observational studies at **low**; certainty is **rated down** for risk of bias, inconsistency, indirectness, imprecision and publication bias, and **rated up** for a large effect, a dose-response gradient or confounding that would work against the effect.
- **How it is interpreted:** High, moderate, low or very low certainty; **strong** or **conditional** recommendations, which also depend on the balance of benefits and harms, patients' values and resources.
- **Common mistakes:** Believing that every trial beats every observational study; confusing "low certainty" with "does not work"; treating the pyramid as a rigid rule.

## The evidence pyramid

The **evidence pyramid** is a teaching device that ranks study designs by their **vulnerability to bias** when the question is about the effect of an intervention. From base to top:

| Level | Design | Why it is there |
|---|---|---|
| 1 (top) | [Systematic reviews and meta-analyses](../revisiones-sistematicas-y-metaanalisis/) of trials | Bring together all the best-quality evidence |
| 2 | [Randomised controlled trials](../ensayos-clinicos-aleatorizados/) | Chance controls confounding, known and unknown |
| 3 | [Cohort studies](../estudios-de-cohortes/) | Clear temporal sequence, but possible confounding |
| 4 | [Case-control studies](../estudios-de-casos-y-controles/) | Efficient, but exposed to selection and recall bias |
| 5 | Case series, [cross-sectional](../estudios-transversales/) and [ecological](../estudios-ecologicos/) studies | Do not establish temporal sequence, or work with groups |
| 6 (base) | Expert opinion, single case reports, pathophysiological reasoning | No controlled comparison |

Evidence-based medicine, driven from McMaster University in the early 1990s by Gordon Guyatt, David Sackett and others, popularised these hierarchies. The Oxford Centre for Evidence-Based Medicine (CEBM) published a table of levels in 2011 that distinguishes by type of question: the best design for a treatment is not the best for prevalence (a well-run cross-sectional survey) or for prognosis (a cohort).

### Criticisms of the pyramid

- **Design is not everything.** A small trial without allocation concealment and with many losses to follow-up may be less reliable than a large, well-analysed cohort.
- **Not every question can be tested in a trial**: nobody can be randomised to smoke. The link between [smoking](../../enfermedades/tabaquismo/) and lung cancer, established with observational studies by Doll and Hill (see [Richard Doll and Austin Bradford Hill](../../personajes/richard-doll-y-austin-bradford-hill/)), is one of the most solid certainties in medicine.
- **A systematic review is not just another design** but a "lens" for looking at studies. In 2016 Murad et al. proposed a "new pyramid" with wavy edges (quality can move up or down within each step) and with the systematic review set apart from the pyramid.

GRADE was the answer to these criticisms.

## What GRADE is

**GRADE** (Grading of Recommendations Assessment, Development and Evaluation) is a system for **rating the certainty of evidence** and the **strength of recommendations**, developed by an international working group since 2000. It is used by the [WHO](../../guias-y-recursos/organizacion-mundial-de-la-salud/), Cochrane, NICE, many professional societies, vaccine committees such as the US ACIP and, in Spain, GuíaSalud. In 2025 *The BMJ* published the **Core GRADE** series, seven papers that set out the essential elements of the method in an orderly way.

Two ideas set it apart from the pyramid:

1. **Each outcome** is rated (mortality, hospital admission, adverse effects), not the study or the topic as a whole. Evidence on mortality may be high certainty while evidence on quality of life is low.
2. Design is only the **starting point**; certainty is then moved up or down according to explicit criteria.

### The four levels of certainty

| Certainty | Meaning |
|---|---|
| **High** | Very confident that the true effect lies close to the estimate |
| **Moderate** | Moderately confident: the true effect is probably close, but could be substantially different |
| **Low** | Limited confidence: the true effect may be substantially different |
| **Very low** | Very little confidence: the true effect is likely to be substantially different |

### How it is calculated: starting point and domains

**Starting point**: randomised trials → **high**; observational studies → **low** (if they are assessed with ROBINS-I or ROBINS-E, they can start at high and let the tool itself rate down for risk of bias).

| Reasons to rate down (−1 or −2 levels) | What is assessed |
|---|---|
| **Risk of bias** | Flaws in randomisation, concealment, blinding, losses; confounding in observational studies (see [bias in epidemiology](../sesgos-en-epidemiologia/)) |
| **Inconsistency** | Unexplained heterogeneous results (high I², effects in opposite directions) |
| **Indirectness** | Population, intervention, comparator or outcome different from those in the question; surrogate outcomes |
| **Imprecision** | Few events or a [confidence interval](../intervalos-de-confianza-y-valor-p/) that includes effects leading to different conclusions |
| **Publication bias** | Suspicion of unpublished studies (asymmetrical funnel, only small industry-funded trials) |

| Reasons to rate up (observational only) | Example |
|---|---|
| **Large effect** (RR > 2 or < 0.5; very large if > 5 or < 0.2) | Smoking and lung cancer |
| **Dose-response gradient** | More cigarettes, more risk |
| **Plausible residual confounding that would work against** the observed effect | If plausible biases would tend to hide the effect, and it still appears |

These criteria echo those of [Bradford Hill](../causalidad-y-criterios-de-bradford-hill/) for causation: strength of association and biological gradient.

### Worked example (example, invented data)

A meta-analysis of five trials of a post-discharge home-visit programme gives an RR for readmission of 0.76 (95% CI 0.66 to 0.89), with I² = 0%. Baseline risk in the control group: 100 readmissions per 1,000 patients.

1. **Starting point**: randomised trials → **high** certainty.
2. **Risk of bias**: three of the five trials, contributing most of the weight, were not blinded and the outcome depended partly on clinicians' judgement → **rate down 1** (moderate).
3. **Inconsistency**: I² = 0% → not rated down.
4. **Indirectness**: population and outcome match the question → not rated down.
5. **Imprecision**: with 100 readmissions per 1,000, the interval runs from 34 fewer (100 × 0.66 = 66) to 11 fewer per 1,000 (100 × 0.89 = 89). If the panel sets the threshold of importance at 10 per 1,000, the whole interval lies beyond it → not rated down.
6. **Publication bias**: not detected → not rated down.

**Result**: **moderate** certainty. A Summary of Findings table would read: "The programme **probably reduces** readmissions: 24 fewer per 1,000 (from 11 to 34 fewer); moderate certainty". GRADE suggests exactly this wording: "reduces" (high), "probably reduces" (moderate), "may reduce" (low), "we are uncertain whether it reduces" (very low). The absolute effect can be expressed as a [number needed to treat](../numero-necesario-a-tratar/): 1/0.024 ≈ 42.

## From evidence to recommendation

A GRADE recommendation is **strong** or **conditional** (formerly "weak"), for or against. Certainty is only one factor; the Evidence to Decision (EtD) framework adds:

| Factor | Question |
|---|---|
| Balance of benefits and harms | Do the desirable effects clearly outweigh the undesirable ones? |
| Certainty of evidence | How confident are we in those effects? |
| Values and preferences | Would the people affected value the outcomes similarly? |
| Resources and costs | Is it worth the expense? |
| Equity, acceptability and feasibility | Does it widen inequalities? Can it be implemented? |

| Recommendation | For patients | For clinicians | For policy-makers |
|---|---|---|---|
| **Strong** | Nearly everyone would want the recommended option | Nearly everyone should receive it | Can be adopted as policy in most situations |
| **Conditional** | Many would want it, but not all | Shared decision-making according to each person's values | Requires debate and stakeholder involvement |

With low or very low certainty, recommendations are usually conditional, except in special situations (for example, when there is a possible catastrophic harm).

## A real example: hormone therapy

For years, observational studies suggested that hormone replacement therapy at the menopause protected against coronary heart disease. Women who took it were, on average, healthier and better off ([confounding](../confusion-y-modificacion-del-efecto/) and "healthy user" bias). The **Women's Health Initiative** trial (*JAMA*, 2002) not only found no protection but an increase in coronary risk with oestrogen plus progestogen. GRADE was born partly from lessons like this: observational evidence starts at low certainty unless there are reasons to rate it up.

## Common mistakes

- **"It's a trial, so it's high-quality evidence"**: a poorly conducted trial is rated down.
- **"Low certainty" = "does not work"**: it means we do not know precisely how well it works; the true effect may be larger or smaller.
- **"Conditional recommendation" = "not recommended"**: it means the decision depends on each person's circumstances and preferences.
- **Rating the evidence "for a topic"** instead of for each outcome.
- **Forgetting that GRADE is a judgement**, structured and transparent, not an algorithm: two panels may disagree, but they must explain why.

## Typical exam questions

**1. At what level of certainty do observational studies start in GRADE?** Low certainty (unless tools such as ROBINS-I are used, which allow them to start at high and then account for risk of bias).

**2. Give three reasons for rating up the certainty of observational evidence.** A large effect, a dose-response gradient and plausible residual confounding that would work against the observed effect.

**3. Apart from certainty, which factors determine the strength of a recommendation?** The balance of benefits and harms, the values and preferences of those affected, costs and resources, and equity, acceptability and feasibility.

## Sources

1. Guyatt G, et al. Core GRADE 1: overview of the Core GRADE approach. *BMJ*. 2025. [doi:10.1136/bmj-2024-081903](https://doi.org/10.1136/bmj-2024-081903).
2. Guyatt G, et al. Core GRADE series (seven papers, April-June 2025). *BMJ*. 2025.
3. Higgins JPT, Thomas J, Chandler J, et al., eds. [*Cochrane Handbook for Systematic Reviews of Interventions*, version 6.5](https://www.cochrane.org/authors/handbooks-and-manuals/handbook/current) (chapter 14: Summary of findings tables and GRADE). Cochrane; 2024.
4. Celentano DD, Szklo M, Farag YMK. *Gordis Epidemiology*. 7th ed. Philadelphia: Elsevier; 2024.
5. Guyatt GH, Oxman AD, Vist GE, et al. GRADE: an emerging consensus on rating quality of evidence and strength of recommendations. *BMJ*. 2008;336(7650):924-926.
6. Schünemann H, Brożek J, Guyatt G, Oxman A, eds. *GRADE Handbook for grading quality of evidence and strength of recommendations*. GRADE Working Group; 2013.
7. Murad MH, Asi N, Alsawas M, Alahdab F. New evidence pyramid. *Evid Based Med*. 2016;21(4):125-127.
8. Writing Group for the Women's Health Initiative Investigators. Risks and benefits of estrogen plus progestin in healthy postmenopausal women: principal results from the Women's Health Initiative randomized controlled trial. *JAMA*. 2002;288(3):321-333.
