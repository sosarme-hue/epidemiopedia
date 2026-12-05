---
title: What AI means for epidemiology
desc: What "artificial intelligence" really means in public health: supervised and unsupervised learning, neural networks and large language models, explained for epidemiologists, with real examples, limitations and what European rules require.
img: ia-que-es
img_alt: Abstract diagram of data going into an algorithm and coming out as predictions
img_pie: An AI algorithm learns patterns from its training data; how useful it is depends on those data and on how it is validated.
health: si
grupo: Foundations
rel: ia-en-epidemiologia/aprendizaje-automatico-frente-a-estadistica-clasica, ia-en-epidemiologia/modelos-predictivos-de-riesgo-con-ia, ia-en-epidemiologia/inferencia-causal-y-aprendizaje-automatico, novedades/inteligencia-artificial-en-epidemiologia, conceptos-y-metodos/sensibilidad-y-especificidad, conceptos-y-metodos/validez-interna-y-externa
---
**In brief**

- **What it is:** A set of computing techniques that **learn patterns from data** instead of following hand-written rules. In epidemiology the main ones are machine learning, deep neural networks and, since 2022, large language models.
- **What it is for in epidemiology:** To **predict** (who will fall ill, how many cases there will be next week), **classify** (an X-ray, a report, a news item), **extract information** from text and images, and **sort large volumes of data** so that a person can review them.
- **Real-world example:** In 2018 the FDA authorised IDx-DR, the first autonomous system for diagnosing diabetic retinopathy, after a prospective study of 900 people (sensitivity 87%, specificity 91%).
- **Limitations:** An algorithm inherits the biases in its data, can **overfit**, fails when the population changes and **cannot tell correlation from causation**. Almost all the evidence is retrospective.

## What it is and how it works

"Artificial intelligence" is a broad and somewhat misleading label. In public health we are almost never talking about machines that think, but about **programs that tune millions of parameters so that their output matches a known result as closely as possible**. For an epidemiologist the idea is familiar: it is **a very flexible regression**, with more variables, more interactions and fewer prior assumptions than logistic regression.

### The four families worth knowing

| Family | What it does | Epidemiological analogy | Public health example |
|---|---|---|---|
| **Supervised learning** | Learns to predict a known label (ill/well, number of cases) | A diagnostic test or a prognostic model | Predicting influenza admission from the health record |
| **Unsupervised learning** | Looks for groups or structure with no prior label | Cluster analysis, detecting aggregations | Identifying multimorbidity phenotypes in primary care |
| **Deep learning** (neural networks) | Learns directly from raw images, sound or text | An expert reader who has seen millions of cases | Reading retinal photographs, mammograms or chest X-rays |
| **Large language models** | Read, summarise, classify and generate text | An assistant who codes and summarises documents | Extracting variables from reports, supporting systematic reviews |

### How an algorithm "learns": an example

A public health service wants to anticipate which weeks will see a peak in consultations for gastroenteritis in a city.

1. **Training data.** It gathers ten years of weekly data: consultations, temperature, public holidays, sales of antidiarrhoeal drugs, norovirus load in [wastewater](../../vigilancia-y-control/vigilancia-de-aguas-residuales/).
2. **Target.** It defines what it wants to predict: "next week the epidemic threshold will be exceeded, yes or no".
3. **Fitting.** The algorithm (for example a random forest, which combines hundreds of decision trees) tries combinations of variables and thresholds until it is as accurate as possible.
4. **Validation.** The last two years, which the model has **never seen**, are held back to measure how accurate it really is.
5. **Use and follow-up.** If it works, it is built into [public health surveillance](../../vigilancia-y-control/vigilancia-epidemiologica/) and reviewed every season.

**Example** (made-up data): in the validation years there were 12 epidemic weeks. The model raised the alert in 10 of them (sensitivity 10/12 = 83%) and gave 8 false alarms in the 92 weeks without a peak (specificity 84/92 = 91%). Of the 18 alerts, 10 were real: **positive predictive value 10/18 = 56%**. Almost half the alarms would be false, a direct consequence of peaks being uncommon, as explained in [predictive values and Bayes' theorem](../../conceptos-y-metodos/valores-predictivos-y-teorema-de-bayes/).

The lesson is that **an algorithm is evaluated like any test**: with [sensitivity and specificity](../../conceptos-y-metodos/sensibilidad-y-especificidad/), predictive values, calibration and, above all, with data different from those used to build it.

## Real studies and applications

The advances page on [artificial intelligence in epidemiology](../../novedades/inteligencia-artificial-en-epidemiologia/) covers the mammography screening trials (MASAI, PRAIM), WHO's EIOS system and famous failures such as Google Flu Trends. Here we add other examples that illustrate the different uses.

### Autonomous diagnosis in primary care: IDx-DR (2018)

[Type 2 diabetes](../../enfermedades/diabetes-tipo-2/) requires a retinal check every one or two years, and many people do not get one. The IDx-DR system (now LumineticsCore) analyses retinal photographs without a doctor's input. In a **prospective trial in 10 US primary care sites with 900 people** with diabetes, it detected more-than-mild retinopathy with a **sensitivity of 87.2%** and a **specificity of 90.7%** against the reference standard (Abràmoff and colleagues, *npj Digital Medicine*, 2018). The FDA authorised it in April 2018: it was the first autonomous AI device approved in medicine. It is a good example because it was **evaluated prospectively** against an independent reference standard.

### Event-based surveillance: HealthMap

Since 2006 the **HealthMap** system (Boston Children's Hospital) has automatically scanned news and official alerts in several languages and classified them by disease and place. In March 2014 it picked up reports of a "mysterious haemorrhagic fever" in Guinea days before WHO announced the [Ebola outbreak in West Africa](../../brotes-y-pandemias/ebola-en-africa-occidental-2014-2016/). The algorithms **filter and prioritise** signals that an epidemiologist then verifies: that is how [AI for surveillance and outbreak detection](../ia-en-la-vigilancia-y-la-deteccion-de-brotes/) should be understood.

### The flood of COVID-19 models

The living systematic review by Wynants and colleagues (*BMJ*, 2020, with later updates) assessed hundreds of diagnostic and prognostic models for [COVID-19](../../enfermedades/covid-19/) and found that **almost all were at high risk of bias**: small samples, overfitting and no external validation. Roberts and colleagues (*Nature Machine Intelligence*, 2021) reviewed 62 machine learning studies using chest X-rays and CT scans and concluded that **none was ready for clinical use**.

## Advantages over classical methods

- **Unstructured data:** images, free text from health records or news, which classical statistics handles poorly (see [natural language processing and health records](../procesamiento-del-lenguaje-natural-e-historias-clinicas/)).
- **Many variables and interactions** without specifying them one by one.
- **Scale and automation:** reviewing thousands of signals, images or article abstracts a day.

With simple tabular data, however, the advantage is usually small or nil compared with a good regression, as explained in [machine learning versus classical statistics](../aprendizaje-automatico-frente-a-estadistica-clasica/).

## Limitations, biases and common errors

- **Overfitting:** brilliant performance on the development data and mediocre performance elsewhere.
- **Data leakage:** information about the outcome slips into the predictors (for example, including an antibiotic prescription to predict an infection). The model looks excellent and is useless.
- **No external validation:** the same model can fail in another centre, country or period (a problem of [external validity](../../conceptos-y-metodos/validez-interna-y-externa/)).
- **Opacity:** knowing which variables carry weight does not explain why.
- **Dataset shift:** equipment, codes or the population change.
- **Inherited bias:** if a group is under-represented or poorly measured in the data, the algorithm performs worse for it (see [bias, fairness and validation of algorithms](../sesgos-equidad-y-validacion-de-algoritmos/)). These are classical [biases](../../conceptos-y-metodos/sesgos-en-epidemiologia/) wearing a new face.
- **Mistaking prediction for cause:** a variable that "weighs" heavily in a model does not mean that changing it will change the outcome. **Correlation is not causation**, in AI too (see [causal inference and machine learning](../inferencia-causal-y-aprendizaje-automatico/)).

**Important**: a high area under the curve in a single-centre retrospective study does not show that the algorithm improves anyone's health. What matters is whether using it **improves health outcomes** without added harms such as [overdiagnosis](../../conceptos-y-metodos/sobrediagnostico/).

## How to critically read a study that uses AI

1. **What question does it answer?** Describing, predicting and estimating a causal effect are not the same.
2. **Where do the data come from?** Do they resemble my population?
3. **How was the outcome defined?** An independent reference standard or administrative codes?
4. **Was there data leakage?** Is any predictor measured after the outcome or dependent on it?
5. **Were the data split properly?** By patient and by time, not by record.
6. **Is there external validation?** In another centre or period, ideally by another team.
7. **Is calibration reported**, not just discrimination (AUC)?
8. **Is performance analysed by subgroup** (sex, age, ethnicity, socioeconomic position)?
9. **Is it prospective or retrospective?** Is there a trial measuring health outcomes?
10. **Does it follow a reporting guideline** (TRIPOD+AI, CONSORT-AI, STARD-AI)? See [reporting guidelines for AI studies](../guias-para-publicar-estudios-con-ia/).

## The situation in Spain, the UK and Europe

- **EU Artificial Intelligence Act** (Regulation (EU) 2024/1689): in force since 1 August 2024, applying in stages. Prohibitions have applied since February 2025 and obligations for general-purpose models since August 2025. Most health systems are **high risk**. In May 2026 Parliament and Council reached a provisional agreement (the "Digital Omnibus" package) to postpone high-risk obligations to December 2027 and, for AI embedded in regulated products such as medical devices, to August 2028.
- **Medical devices:** AI software with a medical purpose needs CE marking (Regulation (EU) 2017/745); in Spain it is overseen by the **AEMPS**.
- **European Health Data Space** (Regulation (EU) 2025/327): governs the secondary use of health data for research and public health, applying progressively.
- **Spain:** the Spanish Agency for the Supervision of Artificial Intelligence (**AESIA**), based in A Coruña, is the market surveillance authority for AI.
- **United Kingdom:** AI as a medical device is regulated by the MHRA, and NICE assesses digital health technologies. The regulatory detail is in [regulation and ethics of AI in health](../regulacion-y-etica-de-la-ia-en-salud/).

## What we still do not know

- How many of the thousands of published models **improve health outcomes** when actually used.
- How to **monitor algorithms after deployment**, as is done with medicines.
- How to make sure they work equally well **for every group**.

## Exam questions

1. **An AI model reaches an AUC of 0.95 on its training data and 0.68 in another hospital. What has probably happened?** Overfitting and lack of external validity (or dataset shift between centres). The real performance is the one seen on external validation.
2. **What kind of learning would you use to discover groups of patients with multimorbidity patterns without a prior label?** Unsupervised learning (for example, cluster analysis).
3. **An outbreak alert algorithm has 90% sensitivity and 95% specificity, but outbreaks occur in 2% of weeks. Will its positive predictive value be high?** No: at that prevalence, PPV = (0.90 × 0.02) / (0.90 × 0.02 + 0.05 × 0.98) ≈ 27%. Most alerts will be false.

## Sources

1. Abràmoff MD, Lavin PT, Birch M, Shah N, Folk JC. Pivotal trial of an autonomous AI-based diagnostic system for detection of diabetic retinopathy in primary care offices. *npj Digit Med*. 2018;1:39.
2. Wynants L, Van Calster B, Collins GS, et al. Prediction models for diagnosis and prognosis of covid-19: systematic review and critical appraisal. *BMJ*. 2020;369:m1328.
3. Roberts M, Driggs D, Thorpe M, et al. Common pitfalls and recommendations for using machine learning to detect and prognosticate for COVID-19 using chest radiographs and CT scans. *Nat Mach Intell*. 2021;3:199-217.
4. Collins GS, Moons KGM, Dhiman P, et al. TRIPOD+AI statement: updated guidance for reporting clinical prediction models that use regression or machine learning methods. *BMJ*. 2024;385:e078378.
5. Moons KGM, et al. PROBAST+AI: an updated quality, risk of bias, and applicability assessment tool for prediction models using regression or artificial intelligence methods. *BMJ*. 2025;388:e082505.
6. World Health Organization (WHO). *Ethics and governance of artificial intelligence for health: guidance on large multi-modal models*. Geneva: WHO; 2024.
7. Regulation (EU) 2024/1689 of the European Parliament and of the Council of 13 June 2024 laying down harmonised rules on artificial intelligence. *Official Journal of the European Union*.
8. Regulation (EU) 2025/327 of the European Parliament and of the Council on the European Health Data Space. *Official Journal of the European Union*. 2025.
9. Council of the EU and European Parliament. Provisional agreement on the AI "Digital Omnibus" (amendment of the AI Act). May 2026.
10. Brownstein JS, Freifeld CC, Madoff LC. Digital disease detection: harnessing the web for public health surveillance. *N Engl J Med*. 2009;360:2153-2157.
