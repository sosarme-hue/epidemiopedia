---
title: Kermack and McKendrick
desc: A chemist who went blind at 26 and an army doctor with a passion for mathematics who in 1927, in Edinburgh, published the mathematical theory of epidemics that gave rise to the SIR model, the epidemic threshold and much of today's modelling.
vida: 1898-1970 / 1876-1943
pais: United Kingdom (Scotland)
campo: Mathematical epidemiology, biochemistry, medicine
aporte: Formulated the mathematical theory of epidemics, with the epidemic threshold and the SIR model as a special case
premio: Kermack, Fellow of the Royal Society (1944)
img: person-kermack-mckendrick
img_alt: Photographic portrait of Anderson Gray McKendrick around 1940
grupo: Pioneers
rel: conceptos-y-metodos/modelos-epidemiologicos, calculadoras/simulador-sir-de-una-epidemia, conceptos-y-metodos/numero-reproductivo-basico-y-efectivo, conceptos-y-metodos/inmunidad-de-grupo, personajes/ronald-ross, brotes-y-pandemias/pandemia-de-covid-19
---
**In brief**

- **Who they were:** **William Ogilvy Kermack**, a Scottish chemist, and **Anderson Gray McKendrick**, a doctor of the Indian Medical Service, who worked together in the laboratory of the Royal College of Physicians of Edinburgh.
- **Their major contribution:** In **1927** they published *A contribution to the mathematical theory of epidemics*, which showed that an epidemic only takes off if the density of susceptibles exceeds a **threshold**, and that it ends before everyone has been infected.
- **Why they matter in epidemiology:** Their theory underpins compartmental [epidemiological models](../../conceptos-y-metodos/modelos-epidemiologicos/), the [basic reproduction number](../../conceptos-y-metodos/numero-reproductivo-basico-y-efectivo/) and [herd immunity](../../conceptos-y-metodos/inmunidad-de-grupo/).
- **Beware of:** Their model is more general than the SIR model taught today; SIR is merely its simplest case.

## Who they were

**Anderson Gray McKendrick** was born in **Edinburgh** on **8 September 1876**, the son of the physiologist John Gray McKendrick. He qualified in medicine at Glasgow (1900) and joined the **Indian Medical Service**. He worked with [Ronald Ross](../ronald-ross/), from whom he took his interest in applying mathematics to medicine, and directed the Pasteur Institute at **Kasauli** (1914–1920), devoted mainly to [rabies](../../enfermedades/rabia/). From India he published models of bacterial growth and of birth-and-death processes. Invalided home in 1920, he ran the laboratory of the **Royal College of Physicians of Edinburgh** until his death on **30 May 1943** at Carrbridge.

**William Ogilvy Kermack** was born on **26 April 1898** in **Kirriemuir** (Scotland). He read Mathematics and Natural Philosophy at Aberdeen and became a chemist. In 1921 he joined the Edinburgh laboratory. On **2 June 1924**, while working alone, a preparation exploded and alkali burned his eyes: he was **permanently blind** at 26. He carried on researching with the help of colleagues who read and wrote for him, and with exceptional memory and mental arithmetic. He was Professor of Biological Chemistry at Aberdeen (1949–1968) and died on **20 July 1970**, at his desk.

## Their major contribution: the mathematical theory of epidemics

### The problem

Why does an epidemic end? In the early 20th century there were two common explanations: susceptibles ran out, or the microbe lost virulence. Kermack and McKendrick showed mathematically that **neither is needed**.

### The model

They divided the population into three groups: **susceptible (S)**, **infected (I)** and **removed (R)**, through recovery with immunity, isolation or death. In its simplest form, with constant rates:

| Equation (in text) | What it means |
|---|---|
| dS/dt = -β·S·I | Susceptibles are infected through contact with infected people (law of mass action) |
| dI/dt = β·S·I - γ·I | The infected increase through transmission and decrease as they are removed |
| dR/dt = γ·I | Infected people are removed at rate γ (1/γ is the mean infectious period) |

### The two great conclusions

1. **The threshold theorem.** The epidemic only grows if the initial number of susceptibles exceeds γ/β. Put another way, if β·S/γ is greater than 1: this is what we now call **R0** (or Rt, when there is prior immunity).
2. **The final size.** The epidemic dies out when susceptibles fall below the threshold, not when they run out: **some people always escape infection**. The final-size equation gives the proportion that will be infected in total.

Their original model was more general: infectiousness and the probability of removal could **depend on the time since infection**. That version, forgotten for decades, has been used again in studying [COVID-19](../../brotes-y-pandemias/pandemia-de-covid-19/).

### The Bombay plague

As an example they applied the model to weekly plague deaths in **Bombay in 1905–1906** and obtained a curve very close to the one observed. We now know the fit was a little too convenient: plague spread mainly via rats and fleas, not from person to person.

## Other contributions

- **Endemicity (1932–1933).** In two sequels they studied how an infection remains endemic as new susceptibles arrive.
- **Mortality cohorts (1934).** With P. L. McKinlay they published in *The Lancet* an analysis of mortality in Great Britain and Sweden showing that each **generation** keeps its level of risk, in parallel with the work of [Wade Hampton Frost](../wade-hampton-frost/).
- **McKendrick the mathematician.** His 1926 paper *Applications of mathematics to medical problems* contains the McKendrick–von Foerster equation for age-structured populations.
- **Kermack the chemist.** Before losing his sight he worked with Robert Robinson on the "curly arrow" notation used by organic chemists.

## Myths and anecdotes

- **"They invented the SIR model."** In part. William Hamer had already applied mass action to measles (1906), and Ross and Hudson had written epidemic equations. Kermack and McKendrick's contribution was the threshold and final-size theorems within a general theory.
- **A blind man doing calculus.** True and documented: Kermack did much of his mathematical work unable to see, dictating and calculating from memory.

## Their legacy today

Whenever a public health agency estimates Rt, calculates the vaccine coverage needed with the [herd immunity calculator](../../calculadoras/calculadora-de-inmunidad-de-grupo/) or projects scenarios for a [pandemic](../../vigilancia-y-control/preparacion-ante-pandemias/), it is using the logic of 1927. You can reproduce their curves with this site's [SIR simulator](../../calculadoras/simulador-sir-de-una-epidemia/).

**Important:** SIR assumes a homogeneous population in which everyone mixes equally. Reality (ages, contact networks, [non-pharmaceutical interventions](../../vigilancia-y-control/medidas-no-farmacologicas/), behaviour change) calls for richer models; a model is a tool for reasoning, not a forecast.

## Sources

1. Kermack WO, McKendrick AG. A contribution to the mathematical theory of epidemics. *Proc R Soc Lond A*. 1927;115(772):700-721.
2. Kermack WO, McKendrick AG, McKinlay PL. Death-rates in Great Britain and Sweden: some general regularities and their significance. *Lancet*. 1934;223(5770):698-703.
3. Davidson JN. William Ogilvy Kermack, 1898-1970. *Biogr Mem Fellows R Soc*. 1971;17:399-429.
4. Heesterbeek JAP, Dietz K. The concept of R0 in epidemic theory. *Stat Neerl*. 1996;50(1):89-110.
5. Breda D, Diekmann O, de Graaf WF, Pugliese A, Vermiglio R. On the formulation of epidemic models (an appraisal of Kermack and McKendrick). *J Biol Dyn*. 2012;6(Suppl 2):103-117.
