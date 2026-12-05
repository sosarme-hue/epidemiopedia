---
title: Genomic surveillance
desc: Sequencing the genomes of the microorganisms that cause infections to find out which variants are circulating, how outbreak cases are related and how resistance evolves. How it works, examples (SARS-CoV-2 variants, food-borne outbreaks, tuberculosis), RELECOV in Spain, COG-UK, the WHO 2022-2032 strategy and limitations.
img: vigila-vigilancia-genomica
img_alt: Row of DNA sequencers
img_pie: Sequencing makes it possible to read a pathogen's genome and compare it with thousands of others.
health: si
grupo: Surveillance
rel: vigilancia-y-control/vigilancia-epidemiologica, enfermedades/covid-19, vigilancia-y-control/investigacion-de-un-brote-paso-a-paso, enfermedades/resistencia-a-los-antimicrobianos, enfermedades/listeriosis, vigilancia-y-control/una-sola-salud
---
**In brief**

- **What it is:** The systematic use of **genome sequencing** of viruses, bacteria, fungi or parasites, combined with epidemiological data, to monitor infections in a population.
- **What it is for:** Detecting new variants (more transmissible, more severe or able to escape vaccines), confirming or ruling out that cases form an outbreak, tracing the source of a food-borne outbreak, tracking resistance genes and updating vaccines and diagnostic tests.
- **How it works:** Positive specimens selected according to a sampling scheme, sequencing in reference laboratories, bioinformatic analysis (lineage, mutations, phylogenetic tree) and data sharing through national and international databases such as GISAID.
- **Limitations:** Cost, inequality between countries, sampling bias, delays and difficulties in sharing data fairly; a sequence without epidemiological data says little.

## What it is

For more than a century, microbiology classified microorganisms by their appearance, metabolism or antigens (serotypes). Sequencing makes it possible to read their **genome** directly: millions of "letters" that change slightly each time the pathogen replicates. Those small differences work like a **barcode**: two cases with almost identical genomes probably belong to the same chain of transmission; two cases with many differences do not.

Genomic surveillance does not replace [public health surveillance](../vigilancia-epidemiologica/); it completes it. The sequence tells us *what* it is and *which family* it comes from; epidemiology tells us *who*, *where* and *when*. Together they allow the [chain of transmission](../../conceptos-y-metodos/cadena-de-transmision/) to be reconstructed with a precision that was previously impossible.

## How it works

| Step | What is done | Key point |
|---|---|---|
| 1. Specimen selection | Random or representative sampling of positives, plus targeted specimens (severe cases, vaccinated people, travellers, outbreaks) | Without a strategy, the data are biased |
| 2. Sequencing | Whole genome or fragments on short-read or long-read platforms | Minimum quality and coverage |
| 3. Bioinformatics | Assembly, lineage assignment (for example the Pango nomenclature for SARS-CoV-2), identification of mutations and resistance genes | Tools such as Nextstrain or Nextclade |
| 4. Phylogenetic analysis | Tree of relationships between sequences; clusters | Interpretation alongside epidemiological data |
| 5. Sharing | Upload to national databases (in Spain, through RELECOV and RENAVE) and international ones (GISAID, ENA, GenBank) | Speed and complete metadata |
| 6. Action | Variant alerts, outbreak investigation, vaccine updates | Communication with public health |

### How many sequences are needed?

**Example (calculation with invented data):** we want to detect a variant when it accounts for **1%** of infections, with a **95%** probability of finding at least one sequence. The probability of missing it in *n* specimens is 0.99^n. We need 1 − 0.99^n ≥ 0.95, that is, 0.99^n ≤ 0.05 → n ≥ ln(0.05) / ln(0.99) = −2.996 / −0.01005 ≈ **299 sequences**, provided the sample is random. Detecting it at 0.1% would take about 3,000. That is why the European Commission asked in 2021 for at least 5%, and preferably 10%, of SARS-CoV-2 positives to be sequenced.

## Real examples

### SARS-CoV-2 variants

The [COVID-19 pandemic](../../brotes-y-pandemias/pandemia-de-covid-19/) was the first to be followed in real time through genomes. In December 2020 the UK's COG-UK consortium identified the Alpha variant in south-east England; in November 2021 laboratories in South Africa and Botswana described Omicron and alerted the world within days. By 31 January 2026, some **17.6 million SARS-CoV-2 sequences** from 222 countries and territories had been shared on GISAID.

In **Spain**, the **SARS-CoV-2 Sequencing Laboratory Network (RELECOV)**, set up in early 2021 and coordinated by the ISCIII National Centre of Microbiology with the Ministry of Health, brings together laboratories from every autonomous community and from Ceuta and Melilla; it grew from 43 to 49 laboratories and allowed Spain to reach the sequencing percentages requested by the European Commission. It now covers other respiratory viruses within [SiVIRA](../vigilancia-sindromica-y-centinela/).

### Food-borne outbreaks

The CDC's **PulseNet** network, created in 1996 to compare bacterial "fingerprints" of food-borne bacteria, moved to whole-genome sequencing in the 2010s. In Europe, the ECDC and EFSA compare sequences of *[Listeria](../../enfermedades/listeriosis/)*, *[Salmonella](../../enfermedades/salmonelosis/)* and Shiga toxin-producing *E. coli* across countries: scattered cases in several states, months apart, can turn out to be a single outbreak linked to the same food. It is the leap from the traditional [outbreak investigation](../investigacion-de-un-brote-paso-a-paso/), which relied on questionnaires, to genome-guided investigation.

### Tuberculosis and resistance

In England, what was then Public Health England began in 2017 to use whole-genome sequencing routinely to identify *Mycobacterium* [tuberculosis](../../enfermedades/tuberculosis/) and predict drug susceptibility, cutting weeks of culture. Sequencing also makes it possible to follow the spread of [antimicrobial resistance](../../enfermedades/resistencia-a-los-antimicrobianos/) clones and plasmids between hospitals, people, animals and the environment, the heart of the [One Health](../una-sola-salud/) approach.

### Mpox, avian influenza and poliovirus

Sequencing made it possible to describe clade Ib of the [mpox](../../enfermedades/mpox/) virus in 2023-2024, follow the adaptation of [avian influenza](../../enfermedades/gripe-aviar/) H5N1 to mammals, and link the polioviruses found in European [wastewater](../vigilancia-de-aguas-residuales/) in 2024 to a lineage that emerged in Nigeria.

## Current situation

- **WHO:** the *Global genomic surveillance strategy for pathogens with pandemic and epidemic potential, 2022–2032* calls for every country to have access to sequencing, either directly or through regional networks. In 2023 the WHO launched the International Pathogen Surveillance Network (IPSN) from its Hub for Pandemic and Epidemic Intelligence in Berlin.
- **Sharing rules:** the amended [International Health Regulations](../reglamento-sanitario-internacional/) (in force since September 2025) and the WHO Pandemic Agreement (adopted in May 2025) address the sharing of pathogens and sequences; the annex on pathogen access and benefit-sharing (PABS) was negotiated separately, and the agreement does not enter into force until it is adopted. Check its current status on the page about [the WHO Pandemic Agreement](../../novedades/el-acuerdo-de-la-oms-sobre-pandemias/).

## Effectiveness and limitations

- **Sampling bias:** if only severe cases or travellers are sequenced, the share of a variant does not represent the population.
- **Inequality:** during the pandemic a handful of high-income countries contributed most sequences; variants may emerge where least attention is paid.
- **Delays:** weeks can pass between specimen collection and a published sequence, reducing its value for immediate decisions.
- **Interpretation:** a mutation does not mean greater severity; clinical and laboratory data are needed. Two identical genomes suggest, but do not prove, direct transmission.
- **Ethics and privacy:** metadata (date, place, age) are necessary but may identify people in small populations.

## Debates and common errors

- **"A new variant is always worse."** The vast majority of mutations change nothing relevant. Variants are classified as "under monitoring", "of interest" or "of concern" according to the evidence.
- **"Sequencing diagnoses the infection."** No: it is done on specimens that are already positive, and its role is public health.
- **"A variant's name shows where it came from."** The WHO uses Greek letters precisely to avoid geographical stigma.

## Sources

1. World Health Organization. *Global genomic surveillance strategy for pathogens with pandemic and epidemic potential, 2022–2032*. Geneva: WHO; 2022.
2. GISAID. [SARS-CoV-2 data sharing: 222 countries and territories](https://gisaid.org/fileadmin/c/gisaid/files/pdfs/222_Countries_SARS-CoV-2_data_sharing.pdf). Data as of 31 January 2026.
3. Ministerio de Sanidad, ISCIII. [Integración de la secuenciación genómica en el sistema de vigilancia del SARS-CoV-2: Red de laboratorios de secuenciación](https://www.sanidad.gob.es/profesionales/saludPublica/ccayes/alertasActual/nCov/documentos/RED_VIGILANCIA_GENOMICA.pdf). Madrid: Ministry of Health.
4. Centro Nacional de Epidemiología y Centro Nacional de Microbiología (ISCIII). [Informe anual SiVIRA. Temporada 2024-2025](https://cne.isciii.es/documents/d/cne/informe_anual_sivira_2024_2025_20260312_publicar). Madrid: ISCIII; 2026.
5. Rambaut A, Holmes EC, O'Toole Á, et al. A dynamic nomenclature proposal for SARS-CoV-2 lineages to assist genomic epidemiology. *Nat Microbiol*. 2020;5(11):1403-1407.
6. [Notes from the Field: Detection of vaccine-derived poliovirus type 2 in wastewater — five European countries, September–December 2024](https://www.cdc.gov/mmwr/volumes/74/wr/mm7407a4.htm). *MMWR Morb Mortal Wkly Rep*. 2025;74(7).
7. World Health Organization. [Amended International Health Regulations enter into force](https://www.who.int/news/item/19-09-2025-amended-international-health-regulations-enter-into-force). Geneva: WHO; 19 September 2025.
