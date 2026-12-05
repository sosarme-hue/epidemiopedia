---
title: Natural language processing and health records
desc: Much of what we know about each patient is written as free text. How natural language processing turns those notes into data for epidemiology, what studies have shown and which errors to watch for.
img: ia-lenguaje-natural
img_alt: Illustration of clinical text from which key words are extracted into a data table
img_pie: Natural language processing turns written notes into variables that can be counted.
health: si
grupo: Methods
rel: ia-en-epidemiologia/grandes-modelos-de-lenguaje-en-la-investigacion, conceptos-y-metodos/sensibilidad-y-especificidad, conceptos-y-metodos/sesgos-en-epidemiologia, vigilancia-y-control/registros-de-cancer-y-de-mortalidad, ia-en-epidemiologia/sesgos-equidad-y-validacion-de-algoritmos, guias-y-recursos/fuentes-de-datos-abiertos-de-salud
---
**In brief**

- **What it is:** Natural language processing (NLP) is the branch of artificial intelligence that lets a computer "read" text written by people, such as progress notes, discharge summaries or death certificates, and turn it into structured variables.
- **What it is used for in epidemiology:** To identify cases of a disease that are poorly coded, extract risk factors (smoking, alcohol, social circumstances), code causes of death or diagnoses, and feed surveillance with more complete data.
- **Real example:** A systematic review (Ford and colleagues, *JAMIA*, 2016) found that adding free text to diagnostic codes improved case detection in most of the studies analysed, especially sensitivity.
- **Limits:** Clinical text is full of abbreviations, negations ("no fever") and notes copied from earlier visits; a system that works in one hospital may fail in another, and using these data requires privacy safeguards.

## What it is and how it works

When an epidemiologist uses the electronic health record for a study, they almost always work with **structured data**: ICD-10 codes, laboratory results, prescriptions, dates. But much of the information sits in **free text**: "ex-smoker for 5 years", "lives alone, no family support", "tuberculosis ruled out". Codes only capture what someone decided to code, and they do so with well-known errors: under-coding of mild conditions, "billing" codes and differences between centres. This introduces [misclassification bias](../../conceptos-y-metodos/sesgos-en-epidemiologia/) that NLP can reduce.

Clinical NLP has gone through three generations:

| Generation | How it works | Advantages | Drawbacks |
|---|---|---|---|
| **Rules and dictionaries** (1990s to 2010) | Term lists, regular expressions and rules for negation (the NegEx algorithm) | Transparent, easy to audit | Brittle with synonyms, typos and abbreviations; a lot of manual work |
| **Classical machine learning** | A model learns to classify sentences from examples annotated by experts | More flexible | Needs hundreds or thousands of annotated texts |
| **Language models** (BERT from 2018, [large language models](../grandes-modelos-de-lenguaje-en-la-investigacion/) from 2022) | Models pre-trained on huge amounts of text, adapted to the task with few examples | Better at context, synonyms and negation | Opaque, expensive to run, can invent information |

### A concrete example (teaching example, invented data)

We want to estimate the prevalence of current smoking among 10,000 patients at a primary care centre. The structured "smoker" field is filled in for only 6,000 records. An NLP system reads the notes and classifies each patient as a smoker, ex-smoker or never-smoker.

To know whether we can trust it, a **sample of 300 records is reviewed by hand** (the reference standard) and the usual 2×2 table is built:

| | Smoker on manual review | Non-smoker on manual review |
|---|---|---|
| **NLP says smoker** | 54 (a) | 6 (b) |
| **NLP says non-smoker** | 6 (c) | 234 (d) |

- Sensitivity = a/(a+c) = 54/60 = **90%**
- Specificity = d/(b+d) = 234/240 = **97.5%**
- Positive predictive value = a/(a+b) = 54/60 = **90%**

This is exactly the logic of [sensitivity and specificity](../../conceptos-y-metodos/sensibilidad-y-especificidad/) and of [predictive values](../../conceptos-y-metodos/valores-predictivos-y-teorema-de-bayes/): for an epidemiologist, an NLP algorithm is **a measuring instrument** that must be validated like any other. You can do the sums with the [sensitivity, specificity and predictive values calculator](../../calculadoras/calculadora-de-sensibilidad-especificidad-y-valores-predictivos/).

**Important**: if NLP is used to look for a **rare** disease, its positive predictive value can fall sharply even when specificity is high, just as with a screening test in a low-prevalence population.

## Real studies and applications

### Identifying cases and phenotypes

- **Review by Ford and colleagues** (*JAMIA*, 2016): analysed 67 studies that used the text of the health record to identify cases. In the great majority, combining text and codes improved detection compared with codes alone, especially sensitivity. The authors warned that few studies validated the method outside the centre where it was developed.
- **eMERGE network** (United States): a consortium of biobanks that since 2007 has developed "phenotyping algorithms" combining codes, medicines and NLP to define cases of diseases (type 2 diabetes, cataracts, hypothyroidism) reproducibly across hospitals.

### Hospital platforms: CogStack and MedCAT

At King's College Hospital and the South London and Maudsley (London), researchers developed **CogStack**, a platform that indexes millions of clinical documents, and **MedCAT** (Kraljevic and colleagues, *Artificial Intelligence in Medicine*, 2021), a tool that recognises medical concepts in text and links them to terminologies such as SNOMED CT. It was used, for example, to describe patients admitted with [COVID-19](../../enfermedades/covid-19/) during the first wave using variables that were not coded. In mental health, the CRIS register at the South London and Maudsley uses NLP to detect self-harm, symptoms or substance use in the notes, information that is key to studying [suicide](../../enfermedades/suicidio/) and [mental health](../../enfermedades/depresion-y-salud-mental/) in the population.

### Coding causes of death and diagnoses

[Mortality statistics](../../vigilancia-y-control/registros-de-cancer-y-de-mortalidad/) depend on translating what the doctor writes on the death certificate into ICD-10 codes. Automatic systems have been used for years, and the CLEF eHealth challenges (2016-2018) evaluated NLP methods for coding certificates in several languages.

### NLP in Spanish

Clinical Spanish has its own resources. Under Spain's Plan for the Advancement of Language Technologies, the Barcelona Supercomputing Center organised shared tasks with Spanish clinical texts, such as **MEDDOCAN** (2019, de-identification of clinical documents), **CodiEsp** (2020, automatic ICD-10 coding) and **CANTEMIST** (2020, tumour morphology, useful for [cancer registries](../../vigilancia-y-control/registros-de-cancer-y-de-mortalidad/)), and released biomedical language models in Spanish. In 2025 the Spanish government presented **ALIA**, a family of public, open language models in Spanish and Spain's co-official languages, trained on the MareNostrum 5 supercomputer. In the UK, NHS trusts and research platforms such as CogStack and CRIS are the main examples of clinical NLP at scale.

## Advantages over classical methods

- **Greater sensitivity** for finding cases that were never coded.
- **Variables that do not exist in structured fields**: social circumstances, alcohol use, severity of a symptom, reasons for not being vaccinated (useful for studying [vaccine hesitancy](../../vacunas/reticencia-vacunal/)).
- **Speed** in [surveillance](../ia-en-la-vigilancia-y-la-deteccion-de-brotes/): emergency department or microbiology reports can be processed almost in real time.

## Limits, biases and common errors

- **Negation and timing**: "pneumonia ruled out", "history of breast cancer in mother" or "smoked until 2010" fool simple systems.
- **Copy and paste**: notes are carried over from one visit to the next; the same item appears repeatedly and can inflate prevalence or misdate a diagnosis.
- **Data drift**: templates, software, terminology or the way clinicians write change, and performance drops without anyone noticing.
- **Lack of external validation**: the model is trained and evaluated in the same hospital; in another centre, with other abbreviations, it performs worse (a problem of [external validity](../../conceptos-y-metodos/validez-interna-y-externa/)).
- **Documentation bias**: more is written about some patients than others (those who attend more, those with more conditions, those who speak the clinician's language). What is not written cannot be extracted, and this can worsen [inequalities](../../prevencion-y-salud-publica/desigualdades-sociales-en-salud/). More in [bias, fairness and validation of algorithms](../sesgos-equidad-y-validacion-de-algoritmos/).
- **Data leakage**: if the note used to "predict" a diagnosis already contains it (for example, the discharge summary), performance is overestimated.
- **Privacy**: free text contains names and highly sensitive data; automatic de-identification is never perfect.

## How to read a study that uses NLP critically

1. What **reference standard** was used (manual review by two people, with agreement measured), and on how many documents?
2. Are **sensitivity, specificity and predictive values** reported, with their [confidence interval](../../conceptos-y-metodos/intervalos-de-confianza-y-valor-p/), and not just an overall "accuracy"?
3. Was it validated in **another centre or another period** from the development one?
4. How were **negation**, uncertainty and information about relatives handled?
5. Was performance checked to be **equal across subgroups** (age, sex, language, socioeconomic position)?
6. Is the code or algorithm published so that others can reproduce it?
7. If a commercial model or a large language model was used, are **the version and date** stated, and where were the data processed?

The **TRIPOD+AI** (2024) and **TRIPOD-LLM** (2025) guidelines cover these points; they are explained in [reporting guidelines for AI studies](../guias-para-publicar-estudios-con-ia/).

## Situation in Spain, the UK and Europe

- **European Health Data Space** (Regulation (EU) 2025/327): regulates the secondary use of electronic health data for research, public health and statistics through health data access bodies and secure processing environments. It applies in stages over the coming years.
- **EU AI Act** (Regulation (EU) 2024/1689): an NLP system that is part of a medical device or influences clinical decisions may be **high-risk**; purely research uses are treated differently. See [regulation and ethics of AI in health](../regulacion-y-etica-de-la-ia-en-salud/).
- **Data protection**: the General Data Protection Regulation and Spain's Organic Law 3/2018 (seventeenth additional provision) allow research with pseudonymised data under safeguards. In the UK, the UK GDPR and the Data Protection Act 2018 apply.
- In Spain, databases such as **SIDIAP** (Catalan primary care) and **BIFAP** (Spanish Agency of Medicines, AEMPS) have long been used in pharmacoepidemiology; systematic use of their free text is still in development.

## What we still do not know

- Whether large language models keep their performance **on real clinical Spanish** (or real NHS notes), with local abbreviations, and not just on sample texts.
- How to **monitor the performance** of algorithms once deployed, just as an [epidemiological surveillance](../../vigilancia-y-control/vigilancia-epidemiologica/) system is monitored.
- Whether variables extracted by NLP actually change estimates of [incidence and prevalence](../../conceptos-y-metodos/incidencia-y-prevalencia/) or the associations we use to make decisions.

## Exam questions

**1. An NLP algorithm identifies cases of heart failure with 98% specificity. Is this enough to use it in a prevalence study?**
No. You also need the sensitivity and, above all, the positive predictive value in the specific population: with low prevalence, even 2% false positives can make up a large share of the "cases".

**2. What error is made if the text used to predict a diagnosis includes the discharge summary in which that diagnosis already appears?**
Data leakage: the model "sees" the answer and its performance is overestimated; in real practice it will fail.

**3. Why can an algorithm validated in one hospital perform worse in another?**
Because of lack of external validity and data drift: templates, abbreviations, the population served and documentation habits all change.

## Sources

1. Ford E, Carroll JA, Smith HE, Scott D, Cassell JA. Extracting information from the text of electronic medical records to improve case detection: a systematic review. *J Am Med Inform Assoc*. 2016;23(5):1007-1015.
2. Kraljevic Z, Searle T, Shek A, et al. Multi-domain clinical natural language processing with MedCAT: the Medical Concept Annotation Toolkit. *Artif Intell Med*. 2021;117:102083.
3. Miranda-Escalada A, Gonzalez-Agirre A, Armengol-Estapé J, Krallinger M. Overview of automatic clinical coding: annotations, guidelines, and solutions for non-English clinical cases at CodiEsp track of CLEF eHealth 2020. *CLEF Working Notes*. 2020.
4. Gallifant J, Afshar M, Ameen S, et al. The TRIPOD-LLM reporting guideline for studies using large language models. *Nat Med*. 2025;31(1):60-69.
5. Collins GS, Moons KGM, Dhiman P, et al. TRIPOD+AI statement: updated guidance for reporting clinical prediction models that use regression or machine learning methods. *BMJ*. 2024;385:e078378.
6. Regulation (EU) 2025/327 of the European Parliament and of the Council of 11 February 2025 on the European Health Data Space. *Official Journal of the European Union*. 2025.
7. Regulation (EU) 2024/1689 of the European Parliament and of the Council of 13 June 2024 laying down harmonised rules on artificial intelligence. *Official Journal of the European Union*. 2024.
8. Barcelona Supercomputing Center. [ALIA, Europe's first public, open and multilingual AI infrastructure](https://bsc.es/news/bsc-news/alia-europes-first-public-open-and-multilingual-ai-infrastructure). 2025.
9. World Health Organization. *Ethics and governance of artificial intelligence for health: guidance on large multi-modal models*. Geneva: WHO; 2024.
