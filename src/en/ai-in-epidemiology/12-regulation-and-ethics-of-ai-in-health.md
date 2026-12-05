---
title: Regulation and ethics of AI in health
desc: What the EU AI Act requires of health systems and when, how it fits with medical device regulation, the GDPR and the European Health Data Space, the roles of AESIA and AEMPS in Spain and the MHRA in the UK, and the ethical principles proposed by WHO.
img: ia-regulacion-etica
img_alt: Hemicycle of the European Parliament in Brussels
img_pie: Regulating health AI combines rules on medical devices, personal data and artificial intelligence.
health: si
grupo: Ethics and regulation
rel: ia-en-epidemiologia/sesgos-equidad-y-validacion-de-algoritmos, ia-en-epidemiologia/ia-en-el-cribado-de-cancer, ia-en-epidemiologia/guias-para-publicar-estudios-con-ia, guias-y-recursos/organizacion-mundial-de-la-salud, prevencion-y-salud-publica/desigualdades-sociales-en-salud, novedades/inteligencia-artificial-en-epidemiologia
---
**In brief**

- **What it is:** The body of rules (EU AI Act, medical device regulations, data protection, European Health Data Space) and ethical principles (WHO, UNESCO) governing how artificial intelligence is developed, authorised and used in healthcare and public health.
- **What it is for in epidemiology:** To know what can be done with the population's health data, what checks an algorithm must pass before it is used with patients, and who is accountable when it fails.
- **Real example:** **Regulation (EU) 2024/1689** on AI has been in force since August 2024; after its amendment by **Regulation (EU) 2026/1744**, high-risk obligations will apply from **2 December 2027** for Annex III systems and from **2 August 2028** for those embedded in medical devices.
- **Limits:** Rules lag behind the technology, overlap with each other and do not cover well uses such as general-purpose chatbots that people consult about their health.

## What it is and how it works

### Ethical principles

The [World Health Organization](../../guias-y-recursos/organizacion-mundial-de-la-salud/) published its guidance on the ethics and governance of AI for health in 2021, with **six principles**:

1. **Protect autonomy**: humans remain in control of clinical decisions and of their data.
2. **Promote human well-being, safety and the public interest**: systems must meet safety and efficacy requirements.
3. **Ensure transparency, explainability and intelligibility**: enough information before design and deployment.
4. **Foster responsibility and accountability**: it must be clear who answers for errors.
5. **Ensure inclusiveness and equity**: AI must not widen [social inequalities in health](../../prevencion-y-salud-publica/desigualdades-sociales-en-salud/).
6. **Promote AI that is responsive and sustainable**: continuous evaluation and attention to environmental and workforce impact.

In January 2024 WHO added specific guidance on **large multi-modal models** (such as those behind chatbots), with recommendations for governments, developers and health service providers (see [large language models in research](../grandes-modelos-de-lenguaje-en-la-investigacion/)).

### The layers of European regulation

A health algorithm in the European Union can be subject to several rules at once:

| Rule | What it regulates | Relevance to AI in health |
|---|---|---|
| **AI Act** (EU) 2024/1689, amended by 2026/1744 | AI systems according to their level of risk | Requirements on data, documentation, transparency, human oversight and post-market monitoring |
| **Medical device regulations** (EU) 2017/745 and 2017/746 | Medical devices and *in vitro* diagnostics, including software | CE marking, clinical evaluation, notified body according to risk class |
| **GDPR** (EU) 2016/679 | Personal data; health data are a special category | Legal basis, impact assessment, right not to be subject to solely automated decisions |
| **European Health Data Space** (EU) 2025/327 | Primary and secondary use of electronic health data | Access to data for research, public health and algorithm training, through health data access bodies |

### The AI Act: a risk-based approach

- **Prohibited practices** (since February 2025): for example, social scoring or manipulation that exploits vulnerabilities; the 2026 amendment added new prohibitions.
- **High risk**: AI systems that are (or are part of) medical devices requiring notified body assessment, and some Annex III uses, such as assessing eligibility for public healthcare benefits or triaging emergency calls. They must meet requirements on risk management, data quality and governance (including examination for bias), logging, transparency, **human oversight** and accuracy.
- **Transparency risk**: chatbots must tell people they are talking to an AI, and generated content must be identifiable.
- **General-purpose models** (since August 2025): documentation obligations and, for those with systemic risk, evaluation and mitigation.

**Example** (made up, to see how classification works): a public health service runs three tools. (1) An algorithm that reads screening mammograms: it is a **medical device** with CE marking and a **high-risk** AI system (see [AI in cancer screening](../ia-en-el-cribado-de-cancer/)). (2) A chatbot answering the public's questions about vaccines: it has **transparency** obligations and, if it gave individual diagnostic or treatment recommendations, it could be considered a medical device. (3) A system that classifies news items for event-based [epidemiological surveillance](../../vigilancia-y-control/vigilancia-epidemiologica/): it does not make decisions about patients and is probably not high risk, but the GDPR applies if it processes personal data (see [AI for surveillance and outbreak detection](../ia-en-la-vigilancia-y-la-deteccion-de-brotes/)).

### AI Act timeline

| Date | What starts to apply |
|---|---|
| 1 August 2024 | Entry into force |
| 2 February 2025 | Prohibited practices and AI literacy |
| 2 August 2025 | Obligations for general-purpose AI models and governance |
| 2 August 2026 | Transparency obligations and most general provisions |
| 2 December 2027 | Annex III high-risk systems (date postponed by Regulation 2026/1744) |
| 2 August 2028 | High-risk systems embedded in Annex I regulated products, including medical devices (postponed) |

## Real studies and applications

- **Number of authorised products**: the US FDA had authorised **more than 1,600 AI-enabled devices** by September 2026; around three in four are in radiology. Few have clinical trial evidence.
- **First regulatory sandbox in the EU**: in June 2026 Spain completed Europe's first AI regulatory sandbox, in which 12 systems from 12 companies tested how to meet high-risk requirements before they apply.
- **Deskilling**: the Polish colonoscopy study (*Lancet Gastroenterol Hepatol*, 2025), which observed lower adenoma detection without AI after endoscopists had become used to it, shows why human oversight is not just a legal formality.
- **Biases with consequences**: the cases of the healthcare-cost algorithm (*Science*, 2019) and the Epic sepsis model (2021) show the harms that requirements on data governance and validation aim to prevent (see [bias, fairness and validation of algorithms](../sesgos-equidad-y-validacion-de-algoritmos/)).

## What regulation adds compared with the previous situation

- **Safety**: like [pharmacovigilance](../../vacunas/seguridad-y-farmacovigilancia-de-vacunas/), it requires systems to be monitored after they reach the market and serious incidents to be reported.
- **Transparency**: technical documentation and instructions for use stating for which population and under which conditions the system was validated.
- **Accountability**: it divides obligations between the provider that develops the system and the deployer (hospital, health service).
- **Data access**: the European Health Data Space creates a legal route for using population health data in research and public health, with safeguards.

## Limits, biases and common mistakes

- **Confusing CE marking with proven effectiveness**: the marking certifies safety and performance for the intended purpose, not that the system improves health outcomes in your population.
- **Nominal human oversight**: a professional validating hundreds of outputs a day can fall into **automation bias**.
- **Limited explainability**: many models cannot explain each decision; transparency focuses on documenting data, performance and limits.
- **Gaps**: general-purpose chatbots that the public uses for health questions are not designed as medical devices.
- **Consent and secondary use**: using health record data to train algorithms requires a legal basis, anonymisation or pseudonymisation and, in the European Health Data Space, respects the right to opt out.
- **Fragmentation**: overlapping rules weigh on small developers and public centres.

## How to read a study that uses AI (and the tool behind it) critically

1. What is the declared **intended purpose**, and does it match the study's?
2. Does it have **CE marking** (or UKCA marking) as a medical device, and in which class?
3. Was it validated in a population similar to the target one, with results by subgroup?
4. How is **human oversight** guaranteed and who makes the final decision?
5. What legal basis covers the use of the data, and was an impact assessment carried out?
6. Is there a plan for **post-deployment monitoring** and incident reporting?
7. Are patients and the public told that AI is involved?

## Situation in Spain, the UK and Europe

In Spain, the **Spanish Agency for the Supervision of Artificial Intelligence (AESIA)**, based in A Coruña, is the supervisory authority for the AI Act and coordinates the regulatory sandbox. The **AEMPS** remains the competent authority for medical devices, including AI software. On 26 May 2026 the Council of Ministers approved the **draft Organic Law on the proper use and governance of AI**, which adapts the EU regulation, designates the supervisory authorities and sets out penalties; as of December 2026 it is still going through Parliament. The Spanish Data Protection Agency oversees the processing of personal data.

In the European Union, the **European Health Data Space** entered into force in March 2025 with phased application: most secondary-use rules will apply from March 2029 and the rest from 2031. The **Council of Europe Framework Convention on AI and human rights** (2024) is the first binding international treaty on AI.

The UK is not bound by the EU AI Act. AI as a medical device is regulated by the **MHRA**, which runs its own regulatory sandbox (*AI Airlock*), under the UK GDPR for data protection; the NHS has chosen to test AI in breast screening through the randomised EDITH trial before adopting it.

## What we still need to know

- How the high-risk requirements will work in practice from 2027-2028 and how they will be coordinated with medical device assessment.
- Who is legally liable when a professional follows, or ignores, an algorithm's wrong recommendation.
- How to regulate models that learn and change after authorisation.
- Whether the European Health Data Space will improve the representativeness of algorithms.
- How to monitor real impact on [global health](../../prevencion-y-salud-publica/salud-global/), including in countries with less regulatory capacity.

## Exam questions

1. **A mammography reading algorithm has CE marking. Does that mean it reduces breast cancer mortality?** No. CE marking certifies safety and technical performance for the intended purpose; health impact requires prospective studies and follow-up.
2. **From when do the AI Act's high-risk obligations apply to AI-enabled medical devices?** From 2 August 2028, following the postponement in Regulation (EU) 2026/1744 (originally August 2027).
3. **Name three of WHO's six ethical principles for AI in health.** Protect autonomy; promote well-being, safety and the public interest; transparency and explainability; responsibility and accountability; inclusiveness and equity; responsive and sustainable AI.

## Sources

1. Regulation (EU) 2024/1689 of the European Parliament and of the Council of 13 June 2024 laying down harmonised rules on artificial intelligence. *Official Journal of the European Union*.
2. Regulation (EU) 2026/1744 of the European Parliament and of the Council of 8 July 2026 amending Regulation (EU) 2024/1689 (Digital Omnibus on AI). *Official Journal of the European Union*, 24 July 2026.
3. Regulation (EU) 2025/327 of the European Parliament and of the Council on the European Health Data Space. *Official Journal of the European Union*, 5 March 2025.
4. Regulation (EU) 2017/745 on medical devices. *Official Journal of the European Union*.
5. World Health Organization (WHO). *Ethics and governance of artificial intelligence for health: WHO guidance*. Geneva, 2021.
6. WHO. *Ethics and governance of artificial intelligence for health: guidance on large multi-modal models*. Geneva, 2024.
7. Spanish Ministry for Digital Transformation and the Civil Service. Government approves the draft Organic Law on the proper use and governance of artificial intelligence. Press release, 26 May 2026.
8. Spanish Ministry for Digital Transformation and the Civil Service. Government successfully concludes Europe's first artificial intelligence sandbox. Press release, June 2026.
9. U.S. Food and Drug Administration. Artificial Intelligence-Enabled Medical Devices (updated list). fda.gov, 2026.
10. Council of Europe. Framework Convention on Artificial Intelligence and Human Rights, Democracy and the Rule of Law. 2024.
11. Budzyń K, et al. Endoscopist deskilling risk after exposure to artificial intelligence in colonoscopy. *Lancet Gastroenterol Hepatol*. 2025;10:896-903.
