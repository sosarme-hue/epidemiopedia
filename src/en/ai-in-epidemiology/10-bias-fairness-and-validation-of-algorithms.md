---
title: Bias, fairness and validation of algorithms
desc: An algorithm inherits the biases of its data and may fail in a hospital other than the one where it was built. Where algorithmic bias comes from, how fairness is measured, why external validation is essential, and what the Obermeyer and Epic sepsis cases teach us.
img: ia-sesgos-equidad
img_alt: Chart of training and validation error illustrating model overfitting
img_pie: An algorithm is only as fair and reliable as the data used to train and validate it.
health: si
grupo: Ethics and regulation
rel: conceptos-y-metodos/sesgos-en-epidemiologia, conceptos-y-metodos/validez-interna-y-externa, prevencion-y-salud-publica/desigualdades-sociales-en-salud, ia-en-epidemiologia/modelos-predictivos-de-riesgo-con-ia, ia-en-epidemiologia/guias-para-publicar-estudios-con-ia, ia-en-epidemiologia/regulacion-y-etica-de-la-ia-en-salud
---
**In brief**

- **What it is:** The study of algorithms' systematic errors (bias), of whether those errors fall more heavily on some groups than others (fairness) and of whether a model still works outside the data it was built on (validation).
- **What it is for in epidemiology:** To decide whether a prediction model or AI system can be used in a given population without worsening inequalities. These are the old concepts of [bias](../../conceptos-y-metodos/sesgos-en-epidemiologia/) and [external validity](../../conceptos-y-metodos/validez-interna-y-externa/) applied to new tools.
- **Real example:** An algorithm used in the United States for some 200 million people underestimated the care needs of Black patients because it predicted **healthcare costs**, not illness (Obermeyer et al., *Science*, 2019).
- **Limits:** There is no single definition of fairness: several reasonable metrics are mathematically incompatible, and removing the "race" or "sex" variable does not remove bias.

## What it is and how it works

### Where an algorithm's biases come from

An algorithm has no prejudices of its own: it learns the regularities in its data, including the unfair ones. For an epidemiologist, algorithmic biases are variants of familiar ones:

| Source | What happens | Classical equivalent |
|---|---|---|
| **Unrepresentative training data** | Few women, older people or people with dark skin; the model learns their patterns less well | Selection bias |
| **Label or proxy variable** | Something measurable (cost, recorded diagnosis) is predicted instead of what matters (disease) | Measurement or misclassification bias |
| **Labels that already reflect inequality** | If a group is diagnosed less often, the model learns that it falls ill less often | Detection bias |
| **Different data quality** | More incomplete records for people with less access to care | Differential measurement error |
| **Deployment** | The model is used in another population, period or hospital | Lack of external validity |
| **Human use** | Professionals trust the machine more or less depending on the patient | Automation bias |

### What it means for an algorithm to be "fair"

There are several formal definitions of fairness, and each protects something different:

- **Demographic parity**: the algorithm flags the same proportion of people as positive in each group.
- **Equal opportunity**: **sensitivity** is the same in all groups (no group loses more cases).
- **Equalised odds**: equal sensitivity and specificity in all groups.
- **Calibration within groups**: a risk score of 20% means a true 20% risk in every group.

**Example** (made up): an algorithm has 80% sensitivity and 90% specificity in two groups of 1,000 people. In group A prevalence is 10%: it detects 80 of 100 people with the disease and gives 90 false positives among 900 healthy people; PPV = 80 / 170 ≈ 47%. In group B prevalence is 30%: it detects 240 of 300 and gives 70 false positives among 700; PPV = 240 / 310 ≈ 77%. The algorithm satisfies equalised odds, but a positive result **does not mean the same** in both groups. When prevalence differs, it is impossible to achieve both equalised odds and calibration, except with a perfect model (Kleinberg et al., 2016; Chouldechova, 2017). Choosing which metric to prioritise is an **ethical and public health decision**, not a technical one (see [predictive values and Bayes' theorem](../../conceptos-y-metodos/valores-predictivos-y-teorema-de-bayes/)).

### How a model is validated

| Level | What is done | What it shows |
|---|---|---|
| **Internal validation** | Cross-validation or bootstrapping in the same data | That the model is not badly overfitted |
| **Temporal validation** | Tested on later patients from the same centre | That it withstands change over time |
| **External validation** | Tested in other centres, regions or countries | That it is transportable |
| **Impact evaluation** | Trial or prospective study with the model in use | That it improves decisions and health outcomes |
| **Post-deployment monitoring** | Periodic audits of performance and fairness | That it does not degrade over time |

At every level, **discrimination** (area under the ROC curve or C statistic), **calibration** (whether predicted probabilities match observed ones) and **clinical utility** (for example, net benefit) should be reported, always by subgroup (Collins et al., *BMJ*, 2024). Calibration is the "Achilles heel" of prediction models: a model can rank patients well and still systematically overestimate their risk (see [AI risk prediction models](../modelos-predictivos-de-riesgo-con-ia/)).

## Real studies and applications

- **Cost as a proxy for illness** (Obermeyer et al., *Science*, 2019): at the same risk score, Black patients were sicker than white patients, because historically less had been spent on them. When the target variable was changed to health indicators, the proportion of Black patients selected for the care programme rose substantially. It is a textbook example of how [social inequalities in health](../../prevencion-y-salud-publica/desigualdades-sociales-en-salud/) enter an algorithm through the outcome variable.
- **Underdiagnosis on chest X-rays** (Seyyed-Kalantari et al., *Nat Med*, 2021): classifiers trained on three large public X-ray datasets labelled patients from under-served groups (women, Black and Hispanic patients, people on public insurance) as healthy more often, and the problem was greater at the intersection of several groups.
- **AI recognises race in images** (Gichoya et al., *Lancet Digit Health*, 2022): models predicted self-reported race from radiographs with high accuracy, although radiologists cannot. Removing the variable is not enough: the model can reconstruct it.
- **Epic sepsis model** (Wong et al., *JAMA Intern Med*, 2021): on external validation in Michigan, its discrimination was much lower than the developer reported and it missed about two thirds of [sepsis](../../enfermedades/sepsis/) cases, while generating many alerts.
- **COVID-19 models**: a living systematic review (Wynants et al., *BMJ*, 2020 and updates) found hundreds of diagnostic and prognostic models for [COVID-19](../../enfermedades/covid-19/), almost all at high risk of bias: small samples, overfitting and little external validation.
- **A precedent without AI**: pulse oximeters overestimate oxygen saturation in people with dark skin, and occult hypoxaemia was about three times more common in Black than in white patients (Sjoding et al., *NEJM*, 2020). Any device or algorithm must be evaluated by subgroup.

## Advantages over classical methods

AI did not invent bias: traditional clinical scores and human judgement are also unequal. What is new is that an algorithm can be **audited systematically**: its performance can be measured in each group, the effect of changing the threshold can be simulated and it can be corrected. Used well, fairness metrics force decisions that used to stay hidden into the open.

## Limits, biases and common mistakes

- **Overfitting**: the model memorises noise in the training data and performs poorly on new data; it is more likely with many variables and few events.
- **Data leakage**: information about the outcome slips into the predictors (for example, a test ordered because the diagnosis was already suspected) or the same patient appears in both training and test data.
- **Confusing internal with external validation**: randomly splitting one hospital's database does not show that the model works in another.
- **Dataset shift**: the population, diagnostic codes, machines or clinical practice change, and the model degrades without warning. It happened to Google Flu Trends with [influenza](../../enfermedades/gripe/).
- **Overall metrics hiding subgroups**: an area under the curve of 0.85 can conceal poor performance in women or older people.
- **Removing the sensitive variable**: does not remove bias if other variables (postcode, type of insurance) act as proxies.
- **Insufficient sample size**: developing and validating a model needs enough events in each subgroup (see the [sample size calculator](../../calculadoras/calculadora-de-tamano-muestral/)).

## How to read a study that uses AI critically

1. Where do the data come from, whom do they represent and whom do they leave out?
2. What exactly is being predicted? Is it the variable that matters or a proxy?
3. Were patients (not just records) separated between training and testing? Is there a risk of data leakage?
4. Is there **external validation** in another population or period?
5. Are discrimination **and calibration** reported, including by sex, age, ethnicity and socioeconomic position?
6. Was the sample size justified?
7. Was risk of bias assessed with **PROBAST+AI** and was **TRIPOD+AI** followed (see [reporting guidelines for AI studies](../guias-para-publicar-estudios-con-ia/))?
8. Is there a post-deployment monitoring plan?

## Situation in Spain, the UK and Europe

The **EU AI Act** (Regulation (EU) 2024/1689) requires high-risk systems, which include most health applications, to have **data governance** that examines possible biases in training, validation and test datasets, and allows special categories of data to be processed strictly to detect and correct them; it also requires post-market monitoring. The **European Health Data Space** (Regulation (EU) 2025/327) will, from 2029, make it easier to use health data from several countries for secondary purposes to train and validate algorithms on more diverse populations (see [regulation and ethics of AI in health](../regulacion-y-etica-de-la-ia-en-salud/)).

On the scientific side, the international **STANDING Together** initiative, led from the UK, published recommendations in 2024 for documenting the diversity of health datasets, and the **PROBAST+AI** tool (*BMJ*, 2025) adds specific questions on fairness. In Spain, primary care databases and regional registries allow models to be validated in the local population, but they record variables such as ethnicity or social class poorly, which limits fairness audits.

## What we still need to know

- Which fairness metric is preferable for each health use, and who should decide.
- How to routinely monitor the performance of algorithms already deployed, as is done with medicines.
- How to validate models that are continuously updated.
- Whether methods to "correct" bias improve real health outcomes or only the metrics.

## Exam questions

1. **A cardiovascular risk model has an area under the curve of 0.82 in cross-validation. Is it ready for use in another country?** No: cross-validation is internal. External validation, including calibration, is needed in the target population, and probably recalibration.
2. **Why did the algorithm studied by Obermeyer discriminate against Black patients if it did not use race as a variable?** Because it predicted healthcare costs, which were lower for them owing to inequalities in access; the proxy variable carried the bias.
3. **An algorithm has the same sensitivity and specificity in two groups with different prevalence. Will it have the same PPV?** No. The PPV will be lower in the group with the lower prevalence.

## Sources

1. Obermeyer Z, Powers B, Vogeli C, Mullainathan S. Dissecting racial bias in an algorithm used to manage the health of populations. *Science*. 2019;366:447-453.
2. Seyyed-Kalantari L, Zhang H, McDermott MBA, Chen IY, Ghassemi M. Underdiagnosis bias of artificial intelligence algorithms applied to chest radiographs in under-served patient populations. *Nat Med*. 2021;27:2176-2182.
3. Gichoya JW, Banerjee I, Bhimireddy AR, et al. AI recognition of patient race in medical imaging: a modelling study. *Lancet Digit Health*. 2022;4:e406-e414.
4. Wong A, Otles E, Donnelly JP, et al. External validation of a widely implemented proprietary sepsis prediction model in hospitalized patients. *JAMA Intern Med*. 2021;181:1065-1070.
5. Wynants L, Van Calster B, Collins GS, et al. Prediction models for diagnosis and prognosis of covid-19: systematic review and critical appraisal. *BMJ*. 2020;369:m1328.
6. Sjoding MW, Dickson RP, Iwashyna TJ, Gay SE, Valley TS. Racial bias in pulse oximetry measurement. *N Engl J Med*. 2020;383:2477-2478.
7. Collins GS, Dhiman P, Ma J, et al. Evaluation of clinical prediction models (part 1): from development to external validation. *BMJ*. 2024;384:e074819.
8. Moons KGM, Damen JAA, Kaul T, et al. PROBAST+AI: an updated quality, risk of bias, and applicability assessment tool for prediction models using regression or artificial intelligence methods. *BMJ*. 2025;388:e082505.
9. STANDING Together collaboration. Tackling algorithmic bias and promoting transparency in health datasets: the STANDING Together consensus recommendations. 2024.
10. Kleinberg J, Mullainathan S, Raghavan M. Inherent trade-offs in the fair determination of risk scores. arXiv. 2016.
11. Regulation (EU) 2024/1689 on artificial intelligence (Article 10, data and data governance). *Official Journal of the European Union*.
