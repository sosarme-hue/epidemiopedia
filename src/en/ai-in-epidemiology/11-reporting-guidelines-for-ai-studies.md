---
title: Reporting guidelines for AI studies
desc: CONSORT-AI, SPIRIT-AI, DECIDE-AI, TRIPOD+AI, STARD-AI, TRIPOD-LLM and CHART: which reporting guideline fits each study that uses artificial intelligence, what they add to the classic guidelines and how to use them to write or critically read a paper.
img: ia-guias-publicacion
img_alt: Shelves of medical journals in the Liverpool Medical Institution library
img_pie: Reporting guidelines set out what a paper must report so that others can appraise and reproduce it.
health: si
grupo: Ethics and regulation
rel: guias-y-recursos/consort, guias-y-recursos/stard, guias-y-recursos/strobe, guias-y-recursos/prisma, ia-en-epidemiologia/sesgos-equidad-y-validacion-de-algoritmos, ia-en-epidemiologia/modelos-predictivos-de-riesgo-con-ia
---
**In brief**

- **What it is:** A set of checklists, most of them collected by the EQUATOR Network, stating the minimum information that a study developing, evaluating or using an artificial intelligence system in health should report.
- **What it is for in epidemiology:** To make sure a paper reports what is needed to judge its validity and reproduce it: which version of the algorithm was used, on what data, how uncertain cases were handled, how it was validated and in whom it fails.
- **Real example:** **TRIPOD+AI** (*BMJ*, 2024) replaced TRIPOD 2015 as the guideline for reporting any prediction model, whether built with classical regression or machine learning.
- **Limits:** A checklist improves transparency, not the quality of the study. Adherence is still patchy and several guidelines (for systematic reviews or AI diagnostic accuracy studies) are still in development.

## What it is and how it works

**Reporting guidelines** emerged in the 1990s to tackle incomplete papers: trials that did not say how randomisation was done, observational studies that did not explain where participants came from. The best known are [CONSORT](../../guias-y-recursos/consort/) for trials, [STROBE](../../guias-y-recursos/strobe/) for observational studies, [STARD](../../guias-y-recursos/stard/) for diagnostic accuracy and [PRISMA](../../guias-y-recursos/prisma/) for systematic reviews. The **EQUATOR** Network (*Enhancing the QUAlity and Transparency Of health Research*) brings them together on its website.

When the intervention or test is an algorithm, the classic guidelines fall short. Readers need to know things that did not exist in a drug trial:

- **Which version** of the algorithm was used and whether it changed during the study.
- **What data** it was trained on, and whether the study patients were among them (risk of data leakage).
- **What goes in** (images, text, variables), of what quality, and what happens with missing or poor-quality data.
- **What comes out** and how it is used: the chosen threshold, who sees the output and who decides.
- **Human-AI interaction**: user training, whether users could override the recommendation and how often they did.
- **Error analysis**: in which cases and groups the system fails.

That is why, since 2020, **"-AI" extensions** of the classic guidelines and some new guidelines have been published. Each one corresponds to a design and an evaluation stage.

| Guideline (year) | Type of study | What it adds |
|---|---|---|
| **SPIRIT-AI** (2020) | Protocol of a clinical trial with an AI intervention | Items on version, input data, interaction and error analysis, already in the protocol |
| **CONSORT-AI** (2020) | Report of a [randomised controlled trial](../../conceptos-y-metodos/ensayos-clinicos-aleatorizados/) with AI | The same aspects, in the final report |
| **DECIDE-AI** (2022) | First small-scale, live clinical evaluation of a decision support system | Safety, human factors, learning curve and changes to the algorithm before a large trial |
| **TRIPOD+AI** (2024) | Development or validation of a diagnostic or prognostic prediction model | Replaces TRIPOD 2015; fairness, data, validation, calibration, availability of code and model |
| **STARD-AI** (2025) | Diagnostic accuracy study whose index test is an AI system | 18 new or modified items on top of STARD 2015: data handling, description of the AI test, algorithmic bias |
| **TRIPOD-LLM** (2025) | Studies developing or evaluating large language models | Model version, prompts, parameters, human evaluation |
| **CHART** (2025) | Studies evaluating chatbots that give health advice | 12 items and 39 sub-items: model, prompts, criteria for assessing answers |
| **CLAIM** (2020; updated 2024) | AI studies in medical imaging | Specific checklist from the journal *Radiology: Artificial Intelligence* |

To these is added a tool that is for **risk of bias assessment** rather than reporting: **PROBAST+AI** (*BMJ*, 2025), with 16 questions for model development and 18 for model evaluation, used in systematic reviews of prediction models (see [bias, fairness and validation of algorithms](../sesgos-equidad-y-validacion-de-algoritmos/)).

### Choosing the guideline: an example

**Example** (made up): a public health team wants to publish three papers on an algorithm that predicts the risk of hospital admission for [influenza](../../enfermedades/gripe/) in older people from primary care records.

1. Paper 1: development of the model with 2018-2023 data and validation in another region → **TRIPOD+AI**.
2. Paper 2: pilot study in ten primary care centres, where professionals see the score when recommending the [flu vaccine](../../vacunas/vacuna-de-la-gripe/) → **DECIDE-AI**.
3. Paper 3: cluster randomised trial (centres with and without the algorithm), with vaccine uptake and hospital admissions as outcomes → protocol with **SPIRIT-AI** and results with **CONSORT-AI** (plus its extension for cluster trials).

If the team had also used a large language model to extract variables from clinical notes, it should describe it according to **TRIPOD-LLM** (see [large language models in research](../grandes-modelos-de-lenguaje-en-la-investigacion/) and [natural language processing and health records](../procesamiento-del-lenguaje-natural-e-historias-clinicas/)).

## Real studies and applications

- **The starting problem**: a systematic review of studies comparing deep learning with clinicians in medical imaging (Nagendran et al., *BMJ*, 2020) found very few randomised trials and prospective studies; most studies were at high risk of bias and did not follow existing reporting guidelines. This was one of the arguments for creating the "-AI" extensions.
- **Prediction models**: the living review of COVID-19 models (Wynants et al., *BMJ*, 2020) showed that many papers did not even describe the population or outcome properly, making it impossible to tell whether they were useful; it was a direct spur for TRIPOD+AI.
- **AI trials**: a review of randomised trials of machine learning interventions (Plana et al., *JAMA Network Open*, 2022) found that none met every CONSORT-AI item, and that error analysis and descriptions of input data were often missing.
- **Use in screening**: AI trials in cancer screening, such as MASAI, are exactly the kind of study CONSORT-AI and STARD-AI were designed for; reading them with the checklist in hand helps compare their designs (see [AI in cancer screening](../ia-en-el-cribado-de-cancer/)).

## What they add to the classic guidelines

- They require the **algorithm to be described as an intervention**: version, training, threshold and mode of use.
- They focus on **external validity** and **fairness**: performance by subgroup, representativeness of the data.
- They ask for **transparency** about data and code, or at least an explanation of why they are not shared.
- They introduce **human-AI interaction**, absent from the classic guidelines.
- They fit with the [evidence pyramid and GRADE](../../conceptos-y-metodos/piramide-de-la-evidencia-y-grade/): a well-reported study is easier to appraise and to include in a [systematic review](../../conceptos-y-metodos/revisiones-sistematicas-y-metaanalisis/).

## Limits, biases and common mistakes

- **Ticking the checklist is not doing a good study**: an overfitted model without external validation can be perfectly "reported according to TRIPOD+AI".
- **Patchy adherence**: many journals do not require the "-AI" extensions and reviewers do not always check them.
- **Guidelines that age**: technology moves faster than consensus; CONSORT and SPIRIT were updated in 2025, and their AI extensions, published in 2020, are based on the earlier versions.
- **Proliferation**: there are so many checklists that choosing is hard; using the wrong one (for example, STROBE for a prediction model) is a common mistake.
- **Gaps**: extensions for systematic reviews of AI studies and for quality assessment of AI diagnostic accuracy studies are still in development.

## How to read a study that uses AI critically

1. What design is it (model development, diagnostic accuracy, early evaluation, trial) and which guideline applies?
2. Do the authors state that they followed it and attach the completed checklist?
3. Is the algorithm **version** identified, and is it stated whether it changed during the study?
4. Are the training data described, and is it ruled out that the study patients were among them?
5. Is there **error analysis** and are results given by subgroup?
6. Are the code, model or data available, or is there an explanation of why not?
7. Is the use of generative AI in writing or analysis declared, as journals require?

## Situation in Spain, the UK and Europe

Reporting guidelines are not legal rules but editorial requirements: biomedical journals, in Spain, the UK and elsewhere, ask authors to submit the relevant checklist with their manuscript. The ICMJE recommendations also require authors to declare the use of AI tools in writing and do not accept them as authors. Several of these guidelines (CONSORT-AI, SPIRIT-AI, DECIDE-AI, STARD-AI) were led by UK groups, particularly in Birmingham, Oxford and London.

There is a useful overlap with regulation: the **EU AI Act** requires high-risk systems to have technical documentation on data, performance and limitations, and medical devices need clinical evaluation under Regulation (EU) 2017/745. A study reported according to TRIPOD+AI, STARD-AI or CONSORT-AI makes that evaluation easier (see [regulation and ethics of AI in health](../regulacion-y-etica-de-la-ia-en-salud/)).

## What we still need to know

- Whether using these guidelines really improves the quality and reproducibility of AI studies.
- How CONSORT-AI and SPIRIT-AI will be updated to match CONSORT 2025 and SPIRIT 2025.
- How to report studies of models that change every few months, such as large language models.

## Exam questions

1. **A team develops a machine learning model that predicts 30-day mortality after admission and validates it in another hospital. Which guideline should it follow?** TRIPOD+AI.
2. **What is the difference between TRIPOD+AI and PROBAST+AI?** TRIPOD+AI states what the paper must report (reporting); PROBAST+AI is used to assess the study's risk of bias and applicability (critical appraisal).
3. **Which guideline applies to the first test of a decision support system in real practice, with few patients, before a trial?** DECIDE-AI.

## Sources

1. Liu X, Cruz Rivera S, Moher D, Calvert MJ, Denniston AK; SPIRIT-AI and CONSORT-AI Working Group. Reporting guidelines for clinical trial reports for interventions involving artificial intelligence: the CONSORT-AI extension. *Nat Med*. 2020;26:1364-1374.
2. Cruz Rivera S, Liu X, Chan AW, et al. Guidelines for clinical trial protocols for interventions involving artificial intelligence: the SPIRIT-AI extension. *Nat Med*. 2020;26:1351-1363.
3. Vasey B, Nagendran M, Campbell B, et al. Reporting guideline for the early-stage clinical evaluation of decision support systems driven by artificial intelligence: DECIDE-AI. *Nat Med*. 2022;28:924-933.
4. Collins GS, Moons KGM, Dhiman P, et al. TRIPOD+AI statement: updated guidance for reporting clinical prediction models that use regression or machine learning methods. *BMJ*. 2024;385:e078378.
5. Sounderajah V, et al. The STARD-AI reporting guideline for diagnostic accuracy studies using artificial intelligence. *Nat Med*. 2025;31:3283-3289.
6. Gallifant J, Afshar M, Ameen S, et al. The TRIPOD-LLM reporting guideline for studies using large language models. *Nat Med*. 2025.
7. CHART Collaborative. Reporting guideline for chatbot health advice studies: the CHART statement. *BMC Med*. 2025;23. Published simultaneously in other journals.
8. Moons KGM, Damen JAA, Kaul T, et al. PROBAST+AI. *BMJ*. 2025;388:e082505.
9. Mongan J, Moy L, Kahn CE Jr. Checklist for Artificial Intelligence in Medical Imaging (CLAIM). *Radiol Artif Intell*. 2020;2:e200029.
10. Nagendran M, Chen Y, Lovejoy CA, et al. Artificial intelligence versus clinicians: systematic review of design, reporting standards, and claims of deep learning studies. *BMJ*. 2020;368:m689.
11. Plana D, Shung DL, Grimshaw AA, et al. Randomized clinical trials of machine learning interventions in health care: a systematic review. *JAMA Netw Open*. 2022;5:e2233946.
12. EQUATOR Network. Reporting guidelines for artificial intelligence studies. equator-network.org (accessed December 2026).
