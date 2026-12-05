---
title: Artificial intelligence in epidemiology
desc: Artificial intelligence already helps detect outbreaks in news and social media, forecast epidemics and read screening mammograms. What the studies show (MASAI, PRAIM, EIOS), where it has failed (Google Flu Trends, bias) and how it is regulated.
img: noveda-inteligencia-artificial-en-
img_alt: Chart of the growth in computation used to train AI systems
img_pie: Algorithms process huge volumes of data, but their output needs epidemiological interpretation.
health: si
grupo: Advances
rel: vigilancia-y-control/vigilancia-epidemiologica, conceptos-y-metodos/modelos-epidemiologicos, prevencion-y-salud-publica/cribado-de-cancer-de-mama, conceptos-y-metodos/sesgos-en-epidemiologia, conceptos-y-metodos/sensibilidad-y-especificidad
---
**In brief**

- **What it is:** The use of algorithms that learn from data (machine learning, neural networks, large language models) for public health tasks: detecting outbreak signals, forecasting the course of epidemics, reading screening tests or analysing large databases.
- **What it has shown:** In breast cancer screening, the Swedish **MASAI** trial (more than 100,000 women) showed that AI-supported reading detects more cancers, almost halves radiologists' workload and does not increase interval cancers (final results in *The Lancet*, 2026). In surveillance, WHO uses AI in its **EIOS 2.0** system (October 2025).
- **Current status:** A support tool, not a substitute. The **EU Artificial Intelligence Act** (2024) classifies most health uses as high risk, and WHO has issued ethics and governance guidance (2021, 2024).
- **What we still do not know:** Whether it improves health outcomes (mortality, not just detection), how to avoid bias against under-represented groups and how to validate models that change over time.

## What it is

[Epidemiology](../../conceptos-y-metodos/que-es-la-epidemiologia/) has always worked with data, but the volume has changed: electronic health records, genomes, [wastewater](../vigilancia-de-aguas-residuales-tras-la-covid-19/), news reports or medical images. **Artificial intelligence (AI)** covers techniques able to find patterns in these data without a person writing every rule.

It helps to distinguish three families:

| Type | What it does | Public health example |
|---|---|---|
| **Classical machine learning** | Predicts an outcome from many variables | Forecasting dengue outbreaks from climate data |
| **Deep learning** (neural networks) | Recognises patterns in images, sound or text | Reading mammograms, chest X-rays for tuberculosis |
| **Large language models** | Read, summarise and generate text | Classifying outbreak news, extracting data from reports, supporting systematic reviews |

For an epidemiologist, an algorithm is essentially a **diagnostic test or a predictive model**, and it is assessed with the same tools: [sensitivity and specificity](../../conceptos-y-metodos/sensibilidad-y-especificidad/), [predictive values](../../conceptos-y-metodos/valores-predictivos-y-teorema-de-bayes/), calibration, external validity and impact on health.

## Key studies and experience

### Breast cancer screening: MASAI and PRAIM

- **MASAI** (Sweden; Lång and colleagues): the first randomised trial of AI in a [population breast cancer screening](../../prevencion-y-salud-publica/cribado-de-cancer-de-mama/) programme, with more than 105,000 women. With AI, low-risk mammograms were read by one radiologist and high-risk ones by two. Early analyses (*Lancet Oncology*, 2023; *Lancet Digital Health*, 2025) showed **29% more cancers detected** with no rise in false positives and a **44% reduction in reading workload**. The final results (*The Lancet*, 2026) showed **1.55 interval cancers per 1,000 women with AI versus 1.76 with standard double reading**: non-inferior, with 12% fewer.
- **PRAIM** (Germany; Eisemann and colleagues, *Nature Medicine*, 2025): an observational study within the German programme involving some **463,000 women**. Radiologists using AI detected **17.6% more cancers** (6.7 versus 5.7 per 1,000) without increasing the recall rate.

**Important**: detecting more cancers is not the same as saving lives. Some of the extra cancers may be lesions that would never have caused harm, that is, [overdiagnosis](../../conceptos-y-metodos/sobrediagnostico/). That is why MASAI chose interval cancers as its primary outcome, and why further screening rounds must be followed up.

### Tuberculosis: computer-read X-rays

Since **2021**, WHO has recommended **computer-aided detection** (CAD) to interpret chest X-rays when screening for [tuberculosis](../../enfermedades/tuberculosis/) in people aged 15 and over, as an alternative to human readers where radiologists are scarce.

### Epidemic intelligence: EIOS and signal detection

Event-based [epidemiological surveillance](../../vigilancia-y-control/vigilancia-epidemiologica/) scans news and social media for outbreak signals. WHO's **EIOS** (*Epidemic Intelligence from Open Sources*) system launched **version 2.0 in October 2025** at the WHO Hub in Berlin, with AI tools to filter and classify signals, a multilingual interface and even transcription of radio broadcasts from regions with poor connectivity.

### Forecasting epidemics

Classical [epidemiological models](../../conceptos-y-metodos/modelos-epidemiologicos/) are increasingly combined with machine learning. In the US and European COVID-19 forecast hubs, the **ensemble model** (the average of many models) was more reliable than almost any individual model (Cramer and colleagues, *PNAS*, 2022).

### Failures that teach

- **Google Flu Trends**: estimated [influenza](../../enfermedades/gripe/) activity from internet searches. In the 2012-2013 season it **overestimated the peak roughly twofold** (Lazer and colleagues, *Science*, 2014) and was abandoned. It had found a [correlation, not a cause](../../conceptos-y-metodos/correlacion-no-es-causalidad/): search behaviour changed and the model did not know.
- **Algorithmic bias**: an algorithm used in the United States to allocate care programmes to some 200 million people underestimated the needs of Black patients because it used **healthcare spending** as a proxy for illness (Obermeyer and colleagues, *Science*, 2019). It is a classic measurement [bias](../../conceptos-y-metodos/sesgos-en-epidemiologia/) that amplifies [health inequalities](../../prevencion-y-salud-publica/desigualdades-sociales-en-salud/).
- **Epic sepsis model**: when externally validated in Michigan, its discrimination was far lower than advertised and it missed two thirds of [sepsis](../../enfermedades/sepsis/) cases (Wong and colleagues, *JAMA Internal Medicine*, 2021). A model that works in one hospital may fail in another: a problem of [external validity](../../conceptos-y-metodos/validez-interna-y-externa/).

## Current status: regulation and guidance

- **European Union**: the **AI Act** (Regulation (EU) 2024/1689) entered into force in **August 2024**, with obligations phased in up to 2027; most clinical AI systems are **high risk**, with requirements on data quality, transparency and human oversight. The **European Health Data Space** (Regulation (EU) 2025/327) governs secondary use of health data for research and public health. In the UK, AI as a medical device is regulated by the MHRA.
- **WHO**: guidance on the ethics and governance of AI for health (2021) and specific guidance on large multi-modal models (January 2024).
- **Scientific reporting**: AI extensions of EQUATOR Network guidelines, such as **CONSORT-AI** and **SPIRIT-AI** (2020) for trials (see [CONSORT](../../guias-y-recursos/consort/)) and **TRIPOD+AI** (*BMJ*, 2024) for prediction models.

## Who it is for

- **Public health and surveillance services**: to filter large volumes of signals, not to decide alone.
- **Screening programmes**: with prior evaluation in the local population and outcome monitoring.
- **Researchers**: as support for systematic reviews or cause-of-death coding, documenting the method.
- **The public**: a chatbot is no substitute for seeing a clinician; if you have severe symptoms, call **112 in Europe, or your local emergency number**.

## Limitations and doubts

- **Garbage in, garbage out**: an algorithm inherits the biases of its training data.
- **Black box**: many models cannot explain why they decide as they do.
- **Drift**: models lose performance when the population, equipment or habits change.
- **Hallucinations**: large language models can invent references and figures; everything must be checked.
- **Thin evidence**: most studies are retrospective; randomised trials such as MASAI are still exceptional.

## What we still do not know

- Whether AI-supported screening reduces cancer **mortality** rather than just increasing detection.
- How these systems perform in **Spain**, the UK and populations different from those they were trained on.
- How to **monitor algorithms after deployment**, as is done with medicines.
- How to communicate their results without creating false confidence (see [risk communication](../../vigilancia-y-control/comunicacion-de-riesgos/)).

## Sources

1. Lång K, Josefsson V, Larsson AM, et al. Artificial intelligence-supported screen reading versus standard double reading in the Mammography Screening with Artificial Intelligence trial (MASAI). *Lancet Oncol*. 2023;24:936-944.
2. MASAI trial: final results on interval cancers. *The Lancet*. 2026. Lund University summary, January 2026.
3. Eisemann N, Bunk S, Mukama T, et al. Nationwide real-world implementation of AI for cancer detection in population-based mammography screening (PRAIM). *Nat Med*. 2025.
4. World Health Organization (WHO). *WHO upgrades its public health intelligence system to boost global health security* (EIOS 2.0). News release, 13 October 2025. who.int
5. WHO. *Ethics and governance of artificial intelligence for health: guidance on large multi-modal models*. Geneva, 2024.
6. WHO. *WHO consolidated guidelines on tuberculosis. Module 2: screening*. 2021.
7. Lazer D, Kennedy R, King G, Vespignani A. The parable of Google Flu: traps in big data analysis. *Science*. 2014;343:1203-1205.
8. Obermeyer Z, Powers B, Vogeli C, Mullainathan S. Dissecting racial bias in an algorithm used to manage the health of populations. *Science*. 2019;366:447-453.
9. Wong A, Otles E, Donnelly JP, et al. External validation of a widely implemented proprietary sepsis prediction model in hospitalized patients. *JAMA Intern Med*. 2021;181:1065-1070.
10. Cramer EY, Ray EL, Lopez VK, et al. Evaluation of individual and ensemble probabilistic forecasts of COVID-19 mortality in the United States. *Proc Natl Acad Sci USA*. 2022;119:e2113561119.
11. Collins GS, Moons KGM, Dhiman P, et al. TRIPOD+AI statement. *BMJ*. 2024;385:e078378.
12. Regulation (EU) 2024/1689 of the European Parliament and of the Council of 13 June 2024 laying down harmonised rules on artificial intelligence. *Official Journal of the European Union*.
