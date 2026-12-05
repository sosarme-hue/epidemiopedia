---
title: AI in cancer screening
desc: Artificial intelligence already reads mammograms, flags polyps during colonoscopy and analyses lung CT scans. What the trials have shown (MASAI, ScreenTrustCAD, PRAIM), what is still unknown (mortality, overdiagnosis) and how to appraise it as an epidemiologist.
img: ia-cribado-cancer
img_alt: Mammogram showing a small cancerous lesion and vascular calcifications
img_pie: AI systems flag suspicious areas, but the decision to recall a person remains a human one.
health: si
grupo: Applications
rel: prevencion-y-salud-publica/cribado-de-cancer-de-mama, conceptos-y-metodos/criterios-de-un-buen-cribado, conceptos-y-metodos/sobrediagnostico, conceptos-y-metodos/valores-predictivos-y-teorema-de-bayes, ia-en-epidemiologia/sesgos-equidad-y-validacion-de-algoritmos, novedades/inteligencia-artificial-en-epidemiologia
---
**In brief**

- **What it is:** The use of algorithms, almost always neural networks trained on images, to help read the tests used in cancer screening programmes: mammograms, colonoscopies, low-dose lung CT and cervical cytology or images.
- **What it is for in epidemiology:** To share out readers' workload better, detect more cancers at an early stage and, in theory, reduce interval cancers. For an epidemiologist, an algorithm is just another test, assessed with sensitivity, specificity, predictive values and impact on health outcomes.
- **Real example:** In the Swedish randomised **MASAI** trial (about 106,000 women), AI-supported reading cut radiologists' workload by 44% and left **1.55 interval cancers per 1,000 women versus 1.76** with standard double reading (*The Lancet*, 2026).
- **Limits:** Detecting more is not the same as saving lives: there are no mortality data yet, some of the extra cancers may be overdiagnosis, and performance changes from one population and one machine to another.

## What it is and how it works

A population screening programme examines thousands of people without symptoms to find the few who have an early-stage cancer. It meets the [criteria for good screening](../../conceptos-y-metodos/criterios-de-un-buen-cribado/) only if early detection reduces mortality and the harms (false positives, [overdiagnosis](../../conceptos-y-metodos/sobrediagnostico/)) are acceptable. AI comes in at the most labour-intensive stage: **reading the tests**.

Current systems are almost always **convolutional neural networks**: they are trained on tens or hundreds of thousands of labelled images (confirmed cancer or not) and learn to give each image a **suspicion score**. They do not "see" a tumour as a radiologist does; they detect pixel patterns associated with the positive cases in the training data. That is why they work well on data similar to what they learned from and can fail on other data (see [machine learning versus classical statistics](../aprendizaje-automatico-frente-a-estadistica-clasica/)).

There are four ways of building them into a programme:

| Mode of use | How it works | Example |
|---|---|---|
| **Second reader** | AI replaces one of the two radiologists in double reading | ScreenTrustCAD (Sweden) |
| **Risk-based triage** | Low-risk tests are read by one radiologist and high-risk ones by two | MASAI (Sweden) |
| **Real-time aid** | The system marks suspicious areas while the professional reads or examines | Polyp detection in colonoscopy (CADe) |
| **Safety net** | AI reviews tests already read as normal and flags the most suspicious | Studied mainly in retrospective analyses |

**Example** (made up, to understand the numbers): a programme screens 100,000 women with a cancer prevalence of 0.6% (600 cancers). A reader with 85% sensitivity and 96% specificity detects 510 cancers and generates about 3,976 false positives; the positive predictive value is 510 / (510 + 3,976) ≈ 11%. If AI raises sensitivity to 90% without changing specificity, 540 cancers are found (30 more) and the PPV rises only to 12%. The lesson: in a low-prevalence population, most positives are still false even when the algorithm is very good (see [predictive values and Bayes' theorem](../../conceptos-y-metodos/valores-predictivos-y-teorema-de-bayes/) and the [sensitivity, specificity and predictive value calculator](../../calculadoras/calculadora-de-sensibilidad-especificidad-y-valores-predictivos/)).

## Real studies and applications

### Breast cancer: the strongest evidence

[Breast cancer screening](../../prevencion-y-salud-publica/cribado-de-cancer-de-mama/) is where AI has the most prospective studies, because mammography is digital, standardised and read in large volumes.

| Study | Design and population | Main result |
|---|---|---|
| **MASAI** (Lång et al., *Lancet Oncol* 2023; *The Lancet* 2026) | Randomised trial, about 106,000 women in Sweden | 44% fewer reads; more cancers detected; 1.55 versus 1.76 interval cancers per 1,000 (non-inferior, 12% fewer) |
| **ScreenTrustCAD** (Dembrower et al., *Lancet Digit Health* 2023) | Prospective, population-based, Stockholm | One radiologist plus AI detected 261 cancers versus 250 with two radiologists (non-inferior) and reduced false positives |
| **PRAIM** (Eisemann et al., *Nat Med* 2025) | Observational, German programme, about 463,000 women | 6.7 versus 5.7 cancers per 1,000 with AI, with no increase in recalls |
| **EDITH** (United Kingdom, started November 2026) | Randomised trial in the NHS, about 660,000-700,000 women at around 30 centres | No results yet |

MASAI matters because of its **primary outcome**: it did not just measure how many cancers were detected, but **interval cancers**, those that appear between two screening rounds and are generally more aggressive. A fall suggests that AI finds cancers that matter, not just slow-growing lesions. According to Lund University, the AI group had fewer large and aggressive-subtype interval cancers.

**Important**: an increase in detection of 17-29% may partly reflect overdiagnosis (carcinoma *in situ* or low-grade tumours that would never have caused symptoms). Only long-term follow-up, with advanced cancers and [mortality](../../conceptos-y-metodos/tasas-de-mortalidad-y-letalidad/) as outcomes, will tell whether the benefit is real.

### Colorectal cancer: polyp detection in colonoscopy

In [colorectal cancer screening](../../prevencion-y-salud-publica/cribado-de-cancer-colorrectal/), colonoscopy after a positive faecal occult blood test is the key step. **Computer-aided detection (CADe)** systems draw a box on the screen when they see a lesion. Dozens of randomised trials show that they increase the **adenoma detection rate**, especially of small adenomas; the effect on advanced adenomas, which carry most of the cancer risk, is less clear.

An observational study at four centres in Poland (Budzyń et al., *Lancet Gastroenterol Hepatol*, 2025) added a warning: after a few months of routine AI use, the adenoma detection rate in colonoscopies performed **without** AI fell from **28.4% to 22.4%**. It is a before-and-after study, open to confounding, but it raises the risk of **deskilling** if professionals get used to the machine keeping watch for them.

### Lung and cervical cancer

In [lung cancer screening](../../prevencion-y-salud-publica/cribado-de-cancer-de-pulmon/) with low-dose CT, algorithms help measure nodules and estimate their probability of malignancy. A deep learning model trained on data from the US NLST trial (Ardila et al., *Nat Med*, 2019) matched or outperformed radiologists on a retrospective test set; prospective evidence that it reduces mortality or false positives in real programmes is lacking.

In [cervical cancer screening](../../prevencion-y-salud-publica/cribado-de-cancer-de-cuello-uterino/), where the test of choice is now [human papillomavirus](../../enfermedades/virus-del-papiloma-humano/) testing, AI is being studied mainly to triage HPV-positive women using digitised cytology or photographs of the cervix.

## Advantages over classical methods

- **Capacity**: radiologists and endoscopists are in short supply; MASAI cut reads by 44% without lowering quality.
- **Consistency**: the algorithm does not tire, although it can vary between machines.
- **Stratification**: the score could allow screening intervals to be tailored to risk.
- **Surveillance**: linked to [cancer registries](../../vigilancia-y-control/registros-de-cancer-y-de-mortalidad/), it allows interval cancers to be audited.

## Limits, biases and common mistakes

- **Spectrum bias**: retrospective studies with cancer-enriched datasets inflate sensitivity.
- **Lack of external validation**: an algorithm trained on one manufacturer's mammography units may perform worse on another's, or in women with dense breasts or of a different ethnicity (see [bias, fairness and validation of algorithms](../sesgos-equidad-y-validacion-de-algoritmos/)).
- **Data shift**: machines, software and the screened population change; performance must be monitored after deployment.
- **Automation bias**: readers tend to accept what the machine says, and relax when the machine is silent.
- **Intermediate outcomes**: detection, recalls or adenoma detection rate are not mortality. [Lead-time and length biases](../../conceptos-y-metodos/sesgos-en-epidemiologia/) can make screening look better than it is.
- **Equity**: if AI is rolled out first in better-resourced centres, it may widen [social inequalities in health](../../prevencion-y-salud-publica/desigualdades-sociales-en-salud/).

## How to read an AI screening study critically

1. Is it a **randomised or prospective trial** in a real programme, or a retrospective study with selected images?
2. Does the study population resemble yours (age, breast density, machines, prevalence)?
3. What is the primary outcome: detection, **interval cancers**, stage or mortality?
4. Are **recalls, false positives and PPV** reported, not just sensitivity?
5. Are subgroups (age, ethnicity, density) analysed and is calibration reported?
6. Was the appropriate reporting guideline followed: CONSORT-AI, STARD-AI or DECIDE-AI (see [reporting guidelines for AI studies](../guias-para-publicar-estudios-con-ia/))?

## Situation in Spain, the UK and Europe

Spanish breast, bowel and cervical screening programmes are run by the autonomous communities, so the use of AI in reading depends on each regional programme. There is no national recommendation yet and no Spanish trial comparable to MASAI; any roll-out should be evaluated with the programme's own data. In the UK, the NHS has chosen to test AI in the national breast screening programme through the randomised EDITH trial before adopting it.

In the European Union, reading algorithms are **medical devices** (Regulation (EU) 2017/745) and, at the same time, **high-risk** AI systems under the EU AI Act; their specific high-risk obligations will apply from August 2028 following the postponement agreed in 2026 (see [regulation and ethics of AI in health](../regulacion-y-etica-de-la-ia-en-salud/)).

## What we still need to know

- Whether AI-supported screening reduces cancer **mortality** and advanced cancers, not just whether it detects more.
- How much **overdiagnosis** it adds and how to communicate it to those invited (see [risk communication](../../vigilancia-y-control/comunicacion-de-riesgos/)).
- How it performs in **populations different** from the training ones and with new machines.
- Whether reliance on AI **erodes professionals' skills** in the long term.
- Whether it will enable **risk-based screening** with a better balance of benefits and harms.

## Exam questions

1. **A mammography reading algorithm increases cancer detection by 20%. Is that enough to recommend it?** No. We need to know whether it reduces interval cancers, advanced cancers and, ultimately, mortality, and how much it increases overdiagnosis and recalls.
2. **Why did the MASAI trial choose interval cancers as its primary outcome?** Because they are clinically relevant cancers that screening missed; reducing them indicates that AI finds tumours that matter, not just indolent lesions.
3. **An AI tool with 96% specificity is applied to a population with 0.5% prevalence. What happens to the PPV?** It will be low: most positives will be false, because the number of healthy people is huge compared with the number who are ill.

## Sources

1. Lång K, Josefsson V, Larsson AM, et al. Artificial intelligence-supported screen reading versus standard double reading in the Mammography Screening with Artificial Intelligence trial (MASAI). *Lancet Oncol*. 2023;24:936-944.
2. MASAI trial: final results on interval cancers. *The Lancet*. 2026;407:505-514.
3. Dembrower K, et al. Artificial intelligence for breast cancer detection in screening mammography in Sweden: a prospective, population-based, paired-reader, non-inferiority study (ScreenTrustCAD). *Lancet Digit Health*. 2023.
4. Eisemann N, Bunk S, Mukama T, et al. Nationwide real-world implementation of AI for cancer detection in population-based mammography screening (PRAIM). *Nat Med*. 2025.
5. Budzyń K, et al. Endoscopist deskilling risk after exposure to artificial intelligence in colonoscopy: a multicentre, observational study. *Lancet Gastroenterol Hepatol*. 2025;10:896-903.
6. Ardila D, Kiraly AP, Bharadwaj S, et al. End-to-end lung cancer screening with three-dimensional deep learning on low-dose chest computed tomography. *Nat Med*. 2019;25:954-961.
7. University of Warwick / NHS England. EDITH trial: Artificial intelligence to help healthcare professionals detect cancer in the UK breast screening programme. ISRCTN81384017. 2026.
8. Sounderajah V, et al. The STARD-AI reporting guideline for diagnostic accuracy studies using artificial intelligence. *Nat Med*. 2025;31:3283-3289.
9. Regulation (EU) 2024/1689 on artificial intelligence, as amended by Regulation (EU) 2026/1744. *Official Journal of the European Union*.
