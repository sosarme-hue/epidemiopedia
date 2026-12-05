---
title: Bias in epidemiology
desc: Bias is a systematic error that pulls a study's result away from the truth, and recruiting more participants does not fix it. Selection and information bias, worked numerical examples, real cases and how to spot bias when reading a study or a news story.
img: concep-sesgos-en-epidemiologia
img_alt: Illustration of survivorship bias showing damage on a bomber
img_pie: A biased study can be very precise and still point at the wrong spot.
health: si
grupo: Error and validity
rel: conceptos-y-metodos/confusion-y-modificacion-del-efecto, conceptos-y-metodos/validez-interna-y-externa, conceptos-y-metodos/estudios-de-casos-y-controles, conceptos-y-metodos/sobrediagnostico, guias-y-recursos/strobe
---
**In brief**

- **What it measures:** Bias is not measured like a rate: it is a **systematic error** in the design, the selection of participants or the collection of data that shifts an estimate (a [relative risk](../riesgo-relativo/), an [odds ratio](../odds-ratio/)) in a particular direction.
- **How it is calculated:** It is estimated by comparing the observed result with the result that would have been obtained without the error; sensitivity analysis and quantitative bias analysis calculate how much the measure might change.
- **How it is interpreted:** Bias can create an association that does not exist, hide one that does, or exaggerate it. Unlike chance, it **does not shrink as the sample size grows**.
- **Common mistakes:** Believing that a huge study or a tiny p value guarantees the truth; mixing up bias with confounding; calling any limitation a "bias".

## What bias is

In epidemiology, **bias** is any systematic error that makes a study's estimate depart from the true value. The key word is **systematic**: the error always pushes in the same direction. **Random error** (chance) falls as the number of participants rises and is expressed through [confidence intervals](../intervalos-de-confianza-y-valor-p/); bias does not. A study of a million poorly selected people produces a very narrow confidence interval around the wrong value.

The classic image is a target: **precision** means the shots are tightly grouped; **validity** means they are grouped around the bullseye. Biases undermine a study's [internal validity](../validez-interna-y-externa/). In 1979 the epidemiologist David Sackett catalogued more than thirty named biases, and catalogues now exceed a hundred, but almost all fit into three broad families:

| Family | What goes wrong | Question to detect it |
|---|---|---|
| **Selection bias** | Who enters or stays in the study | Do the participants represent the source population well, and equally in the groups being compared? |
| **Information** (measurement) **bias** | How exposure or outcome is measured | Was it measured equally well in every group? |
| **Confounding** | A third variable mixes its effect with that of the exposure | Is there a factor linked to the exposure that, on its own, causes the outcome? |

Some textbooks treat confounding as a type of bias and others as a separate category; it has its own entry. Here we focus on the first two.

## Selection bias

It arises when the relationship between exposure and outcome **among participants** differs from that **in the target population**, because of how people were recruited or lost.

- **Berkson's bias** (hospital admission bias): described by Joseph Berkson in 1946. If cases and controls are recruited in hospital, differing probabilities of admission can manufacture associations between diseases that do not exist in the population.
- **Healthy worker effect:** workers have lower mortality than the general population because you need to be reasonably healthy to work. Comparing an occupational cohort with the general population underestimates the risks of the workplace exposure (see [occupational health](../../prevencion-y-salud-publica/salud-laboral/)).
- **Loss to follow-up:** in a [cohort study](../estudios-de-cohortes/), if exposed people who fall ill drop out more often, the risk in the exposed will look lower.
- **Non-response or volunteer bias:** people who agree to take part in a survey or screening tend to be healthier, better educated and have better habits.
- **Immortal time bias:** in cohorts built from health records, if someone who started a drug months after entry is classified as "treated" from the start, the earlier period (during which, by definition, they could not have died) is wrongly credited to the treatment.

### Numerical example of selection bias (invented example)

In the population, the true odds ratio between a habit and a disease is 1. We have 200 cases (100 exposed and 100 unexposed), and the source population has the same 50% exposed. If controls are chosen from a clinic where the exposure is **under-represented** (for instance, because its patients have been advised to give it up) and only 30% are exposed:

| | Exposed | Unexposed |
|---|---|---|
| Cases | 100 | 100 |
| Controls (hospital) | 60 | 140 |

OR = (a × d) / (b × c) = (100 × 140) / (100 × 60) = 14,000 / 6,000 = **2.33**.

With no real relationship at all, the study "finds" that the exposure more than doubles the odds of disease. This really happened: in 1981 a [case-control study](../estudios-de-casos-y-controles/) published in the *NEJM* linked coffee with pancreatic cancer; some of the controls were patients with digestive disorders who had cut down on coffee on medical advice. Later studies did not confirm the association.

## Information bias

It occurs when the exposure, the outcome or both are **measured badly** and people are misclassified.

- **Non-differential misclassification:** the error is the same in both groups (for example, a diet questionnaire that is equally imprecise for everyone). With a binary exposure it usually **pulls the measure towards 1** (dilutes the effect), though not always, and with more than two categories it can go either way.
- **Differential misclassification:** the error differs between groups and can go in any direction.
- **Recall bias:** mothers of babies with congenital anomalies remember the medicines they took in pregnancy in more detail than mothers of healthy babies.
- **Interviewer or observer bias:** someone who knows whether a person is a case or a control probes harder. It is prevented by **blinding**.
- **Detection or surveillance bias:** exposed people are examined more and so are diagnosed more (for example, extra tests for people on a closely monitored drug).
- **Hawthorne effect:** knowing you are being observed changes behaviour.

### Numerical example of non-differential misclassification (invented example)

A cohort has 1,000 exposed people (100 fall ill) and 1,000 unexposed (50 fall ill): **true RR = 0.10 / 0.05 = 2.0**. Now the questionnaire misclassifies 20% of each group, equally among the ill and the well: 200 exposed people (20 ill) move to the unexposed group and 200 unexposed people (10 ill) move to the exposed group.

- Observed "exposed": 800 + 200 = 1,000 people; ill 80 + 10 = 90 → risk 0.09.
- Observed "unexposed": 800 + 200 = 1,000; ill 40 + 20 = 60 → risk 0.06.
- **Observed RR = 0.09 / 0.06 = 1.5.** The real effect has been diluted.

## Biases specific to screening

[Screening](../criterios-de-un-buen-cribado/) programmes have specific biases that make them look better than they are:

| Bias | What happens | How it is avoided |
|---|---|---|
| **Lead-time bias** | Earlier diagnosis lengthens survival from diagnosis even if the person dies on the same day | Measure disease-specific **mortality**, not survival |
| **Length-time bias** | Screening mostly picks up slow-growing tumours with a better prognosis | Randomised trials |
| **[Overdiagnosis](../sobrediagnostico/)** | Detects lesions that would never have caused symptoms; inflates survival | Compare incidence and mortality between randomised groups |
| **Self-selection** | People who attend screening are healthier | Analysis by invitation to screening (intention to screen) |

That is why [breast cancer screening](../../prevencion-y-salud-publica/cribado-de-cancer-de-mama/) and bowel cancer screening programmes are evaluated with [randomised controlled trials](../ensayos-clinicos-aleatorizados/) and mortality, not with five-year survival.

## Publication and interpretation biases

Beyond the individual study, the body of evidence can also be biased: positive results are published more often and sooner (**publication bias**), authors highlight favourable outcomes (**selective outcome reporting**) and the media amplify the eye-catching. [Systematic reviews](../revisiones-sistematicas-y-metaanalisis/) look for it with funnel plots and trial registries, and the [GRADE](../piramide-de-la-evidencia-y-grade/) system downgrades the certainty of evidence when the risk of bias is high.

## How bias is prevented and assessed

Most biases **are prevented at the design stage**; once the data are collected, little can be fixed.

- **Selection:** define the source population carefully, choose controls from the same population base as the cases, minimise and document losses.
- **Information:** validated instruments, the same methods in every group, blinding of interviewers and assessors, data from records collected before the outcome occurred.
- **Analysis:** sensitivity analyses, quantitative bias analysis and, in reviews, structured tools: **RoB 2** for trials, and **ROBINS-I** and **ROBINS-E** (2024) for observational studies of interventions and exposures.
- **Reporting:** the [STROBE](../../guias-y-recursos/strobe/) guideline asks authors to describe potential sources of bias explicitly.

**Important**: a study that "controls for everything" with advanced statistical techniques does not correct selection bias or poor measurement. Statistical techniques adjust for measured confounding; they do not rescue badly collected data.

## Common mistakes, including in the media

- "**It is a study of 500,000 people, so it is reliable**": size reduces chance, not bias.
- "**People who take X live longer**": perhaps the people who take X are those who look after themselves (healthy user bias), a mixture of selection and confounding.
- "**Cancer survival has improved thanks to screening**": it may be lead time and overdiagnosis; look at mortality.
- Calling a lack of external validity "bias": that a study in 50-year-old men cannot be applied to girls is not bias, it is a problem of generalisation.

## Relationship with other measures and concepts

Biases affect every measure of association: relative risk, odds ratio, [hazard ratio](../hazard-ratio-y-analisis-de-supervivencia/). They also affect test performance: verification bias (confirming only positives with the reference standard) inflates [sensitivity](../sensibilidad-y-especificidad/). That is why, before weighing [causation with the Bradford Hill criteria](../causalidad-y-criterios-de-bradford-hill/), chance, bias and confounding must be ruled out.

## Typical exam questions

**1. In a case-control study of medicines in pregnancy and congenital anomalies, which bias is most likely?** Answer: **recall bias**, a differential information bias; it is reduced by using prescription records collected before birth.

**2. A cohort of factory workers has mortality 20% lower than the general population. Does that mean the factory is protective?** Answer: no; it is probably the **healthy worker effect**, a selection bias. The comparison should be with other workers.

**3. What happens to bias if the sample size is doubled?** Answer: **nothing**; the confidence interval narrows, but the systematic error remains.

## Sources

1. Celentano DD, Szklo M, Farag YMK. *Gordis Epidemiology*. 7th ed. Philadelphia: Elsevier; 2024.
2. Higgins JPT, Morgan RL, Rooney AA, et al. A tool to assess risk of bias in non-randomized follow-up studies of exposure effects (ROBINS-E). *Environ Int*. 2024;186:108602.
3. Hernán MA, Robins JM. *Causal Inference: What If*. Boca Raton: Chapman & Hall/CRC; 2020 (online revision 2024).
4. Lash TL, VanderWeele TJ, Haneuse S, Rothman KJ. *Modern Epidemiology*. 4th ed. Philadelphia: Wolters Kluwer; 2021.
5. Sackett DL. Bias in analytic research. *J Chronic Dis*. 1979;32(1-2):51-63.
6. Berkson J. Limitations of the application of fourfold table analysis to hospital data. *Biometrics Bulletin*. 1946;2(3):47-53.
7. MacMahon B, Yen S, Trichopoulos D, Warren K, Nardi G. Coffee and cancer of the pancreas. *N Engl J Med*. 1981;304(11):630-633.
8. Sterne JAC, Savović J, Page MJ, et al. RoB 2: a revised tool for assessing risk of bias in randomised trials. *BMJ*. 2019;366:l4898.
9. Von Elm E, Altman DG, Egger M, et al. The Strengthening the Reporting of Observational Studies in Epidemiology (STROBE) statement. *Lancet*. 2007;370:1453-1457.
