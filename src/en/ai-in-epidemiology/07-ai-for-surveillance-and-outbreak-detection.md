---
title: AI for surveillance and outbreak detection
desc: From HealthMap to EIOS and BEACON: how algorithms read millions of news items, reports and syndromic data looking for the first signal of an outbreak, what they have really achieved and why the final word still belongs to an epidemiologist.
img: ia-vigilancia-brotes
img_alt: Situation map of the Ebola outbreak in Uganda with cases and deaths by district, September 2022
img_pie: Epidemic intelligence systems filter thousands of signals so that human teams can verify the relevant ones.
health: si
grupo: Applications
rel: vigilancia-y-control/vigilancia-epidemiologica, vigilancia-y-control/vigilancia-sindromica-y-centinela, vigilancia-y-control/investigacion-de-un-brote-paso-a-paso, vigilancia-y-control/reglamento-sanitario-internacional, ia-en-epidemiologia/ia-en-los-modelos-y-pronosticos-de-epidemias
---
**In brief**

- **What it is:** The use of artificial intelligence techniques (automatic text classification, translation, anomaly detection and, increasingly, large language models) to find the signals of an outbreak earlier among huge volumes of information.
- **What it is used for in epidemiology:** Above all in **event-based surveillance**: scanning news, social media, official statements and professional forums in dozens of languages, removing duplicates and ranking what an epidemiologist should review. Also in detecting unusual increases in syndromic, laboratory or wastewater data.
- **Real example:** On 14 March 2014, HealthMap picked up news of a "mystery haemorrhagic fever" in Guinea, nine days before WHO announced the Ebola outbreak. WHO uses its **EIOS** platform, whose version 2.0 (October 2025) includes AI tools.
- **Limits:** Machines detect signals, not outbreaks: they generate many false positives, depend on what gets published (and in which language) and need human verification and contact with national authorities.

## What it is and how it works

[Epidemiological surveillance](../../vigilancia-y-control/vigilancia-epidemiologica/) has two main routes:

- **Indicator-based surveillance**: structured data arriving regularly, such as [notifiable diseases](../../vigilancia-y-control/enfermedades-de-declaracion-obligatoria/), [syndromic and sentinel surveillance](../../vigilancia-y-control/vigilancia-sindromica-y-centinela/) or [wastewater surveillance](../../vigilancia-y-control/vigilancia-de-aguas-residuales/).
- **Event-based surveillance** (epidemic intelligence): unstructured information about events that may pose a risk, such as a local news story about unexplained deaths, a post on a veterinary forum or a ministry statement.

AI helps with both, but in different ways:

| Task | Technique | Example |
|---|---|---|
| Collect and translate news from around the world | Web crawling, machine translation | MedISys (European Commission), GPHIN (Canada) |
| Decide whether a text is about an outbreak and which disease | Text classification, named-entity recognition | HealthMap, EIOS |
| Group news about the same event and remove duplicates | Clustering | EIOS |
| Summarise and draft a first report | Large language models | BEACON (2025) |
| Detect an unusual increase in time series | Classical statistics (Farrington algorithms, CUSUM) and machine learning | Syndromic surveillance, wastewater |

### The epidemic intelligence funnel (teaching example, invented data)

An epidemic intelligence team receives **50,000 articles** in one week. The automated system discards the irrelevant ones and groups the rest into **800 events**. A classifier ranks these events by their probability of being relevant, and epidemiologists review the **top 150**. Of these, **12 are verified** with official sources and **2** end up as a notification to the authorities.

What AI contributes is **sorting the haystack so the needle comes to the top**. If the classifier has low sensitivity, the important event ends up at position 600 and nobody sees it; if it has low specificity, the team drowns in noise. It is the same trade-off as in any screening test, with the same logic of [sensitivity and specificity](../../conceptos-y-metodos/sensibilidad-y-especificidad/) and [predictive value](../../conceptos-y-metodos/valores-predictivos-y-teorema-de-bayes/).

## Real studies and applications

### The pioneers: GPHIN, ProMED and HealthMap

- **GPHIN** (Global Public Health Intelligence Network, Canada, 1997): scans news in several languages; in late 2002 it picked up reports of an outbreak of respiratory illness in the Chinese province of Guangdong, later recognised as the start of [SARS](../../brotes-y-pandemias/sars-2003/).
- **ProMED** (1994): a network of experts that publishes annotated alerts; it is a human, not automated, system, but many automated systems rely on it.
- **HealthMap** (Boston Children's Hospital, 2006): automatically classifies and geolocates outbreak news. On 14 March 2014 it picked up reports of a haemorrhagic fever in south-eastern Guinea, nine days before WHO announced the [Ebola](../../brotes-y-pandemias/ebola-en-africa-occidental-2014-2016/) outbreak (23 March). **Important**: the signal came from news that already reported local alerts; the algorithm did not "discover" the outbreak but made it visible internationally sooner.
- In late December 2019, ProMED, HealthMap and the company BlueDot circulated alerts about a cluster of pneumonia of unknown cause in Wuhan, at the start of the [COVID-19 pandemic](../../brotes-y-pandemias/pandemia-de-covid-19/).

### WHO's EIOS

**EIOS** (*Epidemic Intelligence from Open Sources*) is the epidemic intelligence platform of WHO and its partners, used by WHO, agencies such as ECDC and many countries. In **October 2025** version **EIOS 2.0** was presented from the WHO Hub for Pandemic and Epidemic Intelligence in Berlin, with more AI tools to filter and classify signals (the entry on [artificial intelligence in epidemiology](../../novedades/inteligencia-artificial-en-epidemiologia/) summarises what is new).

### BEACON: large language models with expert review

In **April 2025** Boston University launched **BEACON** (*Biothreats Emergence, Analysis and Communications Network*), an open platform that uses large language models to draft reports on infectious threats from internet signals (largely from HealthMap). Each report is reviewed by an expert in its network before publication. It is a good example of today's hybrid model: **the machine proposes, the person decides**. There are as yet no published independent evaluations of its performance.

### Social media: epitweetr

ECDC developed **epitweetr**, an open-source tool that monitored Twitter messages by topic and language and flagged unusual increases using a statistical anomaly-detection algorithm. In its evaluation (Espinosa and colleagues, *Eurosurveillance*, 2022) it was more sensitive than manual Twitter monitoring (**78.6% versus 47.9%**) but had a lower positive predictive value (**74.6% versus 97.9%**), and its geolocation identified the correct country only about 30% of the time: the classic trade-off between detecting more and generating more noise. There is also a deeper problem: when the platform restricted free access to its data in 2023, tools of this kind were compromised. **A surveillance system cannot depend on a single private platform.**

### Syndromic surveillance and wastewater

[Syndromic surveillance](../../vigilancia-y-control/vigilancia-sindromica-y-centinela/) systems (emergency departments, calls to health helplines such as NHS 111, medicine sales) have used statistical aberration-detection algorithms for decades, such as the Farrington algorithm used by UKHSA and other European agencies. Machine learning is being tested to combine several sources and to classify the free-text reason for attending the emergency department, although it often does not clearly outperform well-calibrated classical methods.

## Advantages over classical methods

- **Speed**: local news often appears before official notification, especially where health systems are weak.
- **Language coverage**: machine translation makes it possible to follow sources in dozens of languages that no team could read.
- **Capacity**: hundreds of thousands of documents can be processed every day.
- **A [One Health](../../vigilancia-y-control/una-sola-salud/) view**: signals from animal health, the environment and food can be included.

## Limits, biases and common errors

- **False positives and alert fatigue**: too many irrelevant signals make teams stop paying attention.
- **Publication and language bias**: what does not appear in digital media, or appears in poorly covered languages, does not exist for the system. Areas with less press coverage and connectivity, which tend to be the most vulnerable, are monitored less well.
- **Data drift**: the media, social networks and vocabulary change (for example, the name of a new disease), and the classifier loses performance.
- **Misinformation**: rumours and fake news also generate signals; verification is essential (see [risk communication](../../vigilancia-y-control/comunicacion-de-riesgos/)).
- **Opacity**: if it is not known why a system prioritises a signal, it is hard to audit.
- **Lack of evaluation**: there are many descriptions of systems and few studies that measure, against a reference standard, how many events they detect, how many they miss and with how much lead time.

## How to read an AI surveillance study critically

1. What **reference standard** was it compared against (official list of outbreaks, notifications under the International Health Regulations)?
2. Is the **lead time** over the official source measured, and does it distinguish whether the signal was independent or a news item about the official announcement?
3. Does it report **how many alerts** the team had to review for each true event (equivalent to the positive predictive value)?
4. Was it evaluated **prospectively** or only by reconstructing past events (retrospectively), when it is already known what to look for?
5. How does it perform in **languages and regions** other than those where it was developed?
6. What does the system do when data sources change?
6. How is it integrated into the [outbreak investigation](../../vigilancia-y-control/investigacion-de-un-brote-paso-a-paso/) and response process?

## Situation in Spain, the UK and Europe

- **International Health Regulations**: the 2024 amendments entered into force in September 2025 and strengthen surveillance and event notification (see [International Health Regulations](../../vigilancia-y-control/reglamento-sanitario-internacional/)).
- **ECDC**: carries out daily epidemic intelligence with open sources, including EIOS, and publishes its weekly *Communicable Disease Threats Report*.
- **Spain**: the National Epidemiological Surveillance Network ([RENAVE](../../guias-y-recursos/centro-nacional-de-epidemiologia-y-renave/)) and the Ministry of Health's Coordination Centre for Health Alerts and Emergencies (CCAES) combine indicator-based and event-based surveillance. The incorporation of AI tools into these processes is under development and, as far as we know, there are no published evaluations. In the UK, UKHSA runs both indicator-based and event-based surveillance, including syndromic systems.
- **EU AI Act**: requires transparency and human oversight for high-risk systems; public health surveillance must document how algorithms are used. See [regulation and ethics of AI in health](../regulacion-y-etica-de-la-ia-en-salud/).

## What we still do not know

- How much **real lead time** these systems provide over official notification, measured prospectively and in different settings.
- Whether large language models **improve detection** or only the summarising of what has already been detected.
- How to prevent digital surveillance from **leaving behind** regions with less connectivity.
- How to combine text signals, wastewater and [genomic surveillance](../../vigilancia-y-control/vigilancia-genomica/) in a single alert system.

## Exam questions

**1. What is the difference between indicator-based and event-based surveillance?**
The first analyses structured data that arrive systematically (notified cases, rates); the second captures unstructured information about unusual events (news, rumours, statements). AI is used mainly in the second.

**2. An automated system generates 1,000 alerts a month and only 10 correspond to real events. What measure summarises this problem?**
A positive predictive value of 1%: for each true event, 100 alerts must be reviewed, with a risk of alert fatigue.

**3. Did HealthMap detect the 2014 Ebola outbreak before anyone else?**
Not exactly: it picked up news of local alerts nine days before WHO's announcement. Its value was making the signal visible internationally sooner, not discovering the outbreak.

## Sources

1. World Health Organization. *WHO upgrades its public health intelligence system to boost global health security* (EIOS 2.0). News release, October 2025. who.int
2. Boston University Center on Emerging Infectious Diseases. [Infectious disease surveillance platform BEACON launches as a new open-source global resource](https://www.bu.edu/ceid/2025/04/23/press-release-infectious-disease-surveillance-platform-beacon-launches-as-a-new-open-source-global-resource). April 2025.
3. Brownstein JS, Freifeld CC, Madoff LC. Digital disease detection: harnessing the web for public health surveillance. *N Engl J Med*. 2009;360(21):2153-2157.
4. Espinosa L, et al. Epitweetr: early warning of public health threats using Twitter data. *Euro Surveill*. 2022;27(39):2200177.
5. Noufaily A, Enki DG, Farrington P, et al. An improved algorithm for outbreak detection in multiple surveillance systems. *Stat Med*. 2013;32(7):1206-1222.
6. World Health Organization. *International Health Regulations (2005)* and amendments adopted by the 77th World Health Assembly (2024), in force since September 2025.
7. European Centre for Disease Prevention and Control. *Communicable Disease Threats Report*. Stockholm: ECDC; weekly reports 2025-2026.
8. Regulation (EU) 2024/1689 of the European Parliament and of the Council of 13 June 2024 laying down harmonised rules on artificial intelligence. *Official Journal of the European Union*. 2024.
