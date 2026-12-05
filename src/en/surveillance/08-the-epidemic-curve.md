---
title: The epidemic curve
desc: A histogram of cases by date of symptom onset that tells the story of an outbreak: whether the source was a point source, continuous or person to person, when exposure happened and whether control measures are working. How to build it, how to read it, a worked example and common mistakes.
img: vigila-la-curva-epidemica
img_alt: Epidemic curve of a Salmonella outbreak
img_pie: The shape of the epidemic curve points to the type of source and the timing of exposure.
health: si
grupo: Outbreak response
rel: vigilancia-y-control/investigacion-de-un-brote-paso-a-paso, conceptos-y-metodos/periodo-de-incubacion-e-intervalo-serial, conceptos-y-metodos/numero-reproductivo-basico-y-efectivo, brotes-y-pandemias/el-colera-de-broad-street-1854, calculadoras/simulador-sir-de-una-epidemia, conceptos-y-metodos/modelos-epidemiologicos
---
**In brief**

- **What it is:** A **histogram** showing the number of cases in an outbreak (vertical axis) by their **date or time of symptom onset** (horizontal axis). It is the most useful descriptive tool in an investigation.
- **What it is for:** Knowing what stage the outbreak is at, inferring the **type of source** (point common source, continuous common source, propagated or mixed), estimating **when exposure occurred**, spotting outliers and checking whether control measures work.
- **How it works:** Cases are counted per time interval, with adjoining bars and an interval width of roughly **a quarter to a third of the mean incubation period**; it is interpreted alongside the known incubation period of the disease.
- **Limitations:** The last few days always appear to fall because of **reporting delay**; dates of report or diagnosis distort the shape; with few cases the shape is ambiguous.

## What it is

The epidemic curve answers the **"when?"** of descriptive epidemiology (time, place and person). It is step 6 of [investigating an outbreak](../investigacion-de-un-brote-paso-a-paso/) and is usually drawn from day one, because its shape guides hypotheses before any laboratory result is available.

It is not a line chart but a **histogram**: each case occupies a square or a slice of a bar, and the bars touch because time is continuous. Bars can be shaded by category (confirmed/probable, age group, place, primary or secondary case) to add information without losing the shape.

## How it works

### How to build it

| Step | What to do | Tip |
|---|---|---|
| 1. Choose the date | **Date (or time) of symptom onset** | If unknown, use specimen or diagnosis date and say so |
| 2. Choose the interval | Hours, days or weeks | Roughly 1/4 to 1/3 of the mean incubation period |
| 3. Leave margins | Include empty intervals before and after | Shows background cases and the end of the outbreak |
| 4. Mark key events | Suspected exposure, control measures, change in case definition | Arrows or vertical lines |
| 5. Title and label | Which disease, where, when, which date is used, total n | A curve without a legend informs nobody |

For [norovirus](../../enfermedades/norovirus/), with an incubation of 12-48 hours, 6- or 8-hour intervals are used; for [hepatitis A](../../enfermedades/hepatitis-a/), with a mean incubation of about four weeks, one-week intervals; for [measles](../../enfermedades/sarampion/), a few days.

### How to read it: the main patterns

| Pattern | Typical shape | Example |
|---|---|---|
| **Point common source** | Steep rise and slightly slower fall; all cases within **one incubation period** | A wedding meal, a banquet |
| **Continuous common source** | Irregular plateau lasting while exposure persists, falling when it is removed | Water contaminated for weeks, a batch distributed gradually |
| **Intermittent source** | Irregular, separate peaks | Repeated chlorination failures |
| **Propagated (person to person)** | Successive waves separated by **one serial interval**, rising while R is above 1 | [Measles](../../enfermedades/sarampion/) in a school, [whooping cough](../../enfermedades/tos-ferina/) |
| **Mixed** | Common-source peak followed by secondary cases | Norovirus on a cruise ship or in a care home |

The waves of a propagated outbreak are separated roughly by the [serial interval](../../conceptos-y-metodos/periodo-de-incubacion-e-intervalo-serial/): for measles, about 11-12 days. In a large epidemic the waves merge and the curve takes the smooth shape of [SIR models](../../conceptos-y-metodos/modelos-epidemiologicos/), which you can explore in the [SIR simulator](../../calculadoras/simulador-sir-de-una-epidemia/).

### Worked example: estimating the time of exposure

**Example (invented data):** a hepatitis A outbreak in a city. The first case had symptom onset on **25 May**, the last on **20 June**, and the peak was on **8 June**. The incubation period of hepatitis A ranges from **15 to 50 days**, with a mean of about **28 days**.

1. **Peak method:** peak − mean incubation = 8 June − 28 days = **11 May**.
2. **Extremes method:**
   - Last case − maximum incubation = 20 June − 50 days = **1 May** (exposure cannot have been earlier).
   - First case − minimum incubation = 25 May − 15 days = **10 May** (exposure cannot have been later).
3. **Conclusion:** the most likely exposure occurred between **1 and 11 May**. Investigators will ask what cases ate or did on those dates (for example, a batch of frozen berries or a particular event).
4. Because all cases fall within one incubation period (27 days between first and last, less than the 35-day difference between maximum and minimum), the curve is compatible with a **point common source**.

A case on 15 July, beyond the maximum incubation from the exposure window, would probably be a **secondary case** (infected by a primary case) or unrelated.

### Seeing whether measures work

With a continuous source, the curve should begin to fall **one incubation period after** the source is removed. This is the often misunderstood lesson of the Broad Street pump: the cholera epidemic was already declining when [John Snow](../../personajes/john-snow/) had the handle removed, largely because many people had fled or fallen ill; the measure probably prevented a resurgence, but the curve shows it did not cause the decline (see [the Broad Street cholera outbreak](../../brotes-y-pandemias/el-colera-de-broad-street-1854/)).

## Real examples in Spain and worldwide

- **COVID-19 in Spain, 2020.** RENAVE published curves by date of symptom onset and by date of notification; the latter showed weekend dips and Monday peaks that were administrative artefacts, not real changes in transmission (see [COVID-19 pandemic](../../brotes-y-pandemias/pandemia-de-covid-19/)). The UK dashboard similarly distinguished "by specimen date" from "by reporting date".
- **Seasonal influenza.** SiVIRA's weekly [influenza](../../enfermedades/gripe/) rate curves are population-scale epidemic curves, with intensity thresholds.
- **Measles in Europe.** ECDC reported **9,603 measles cases** in 30 EU/EEA countries between November 2024 and October 2025; its monthly reports show curves by month of onset and by country.
- **Foodborne outbreaks.** ECDC and EFSA rapid outbreak assessments include curves by week of isolation when onset dates are unavailable, and flag this.

## Effectiveness and limitations

| Problem | What it causes | Solution |
|---|---|---|
| Reporting delay | False fall in the last days | Shade the incomplete period; nowcasting |
| Wrong date | Shifted or distorted curves | Use onset date wherever possible |
| Poorly chosen interval | Too wide hides the shape; too narrow fragments it | The 1/4 to 1/3 of incubation rule |
| Few cases | Ambiguous shape | Combine with interviews and laboratory data |
| Changes in testing | More tests = more apparent cases | Also look at positivity and hospital admissions |

**Important:** a curve that "falls" in the last days of a report is almost always **incomplete**. Before announcing that an epidemic has peaked, wait for data to consolidate or use nowcasting methods, which estimate cases not yet reported. Comparing curves from countries with different testing capacity is also misleading: compare [rates](../../conceptos-y-metodos/incidencia-y-prevalencia/), not absolute numbers.

## Current situation

Epidemic curves are now published on interactive dashboards updated daily, combined with [wastewater surveillance](../vigilancia-de-aguas-residuales/) (which does not depend on people seeking care) and stratified by variant thanks to [genomic surveillance](../vigilancia-genomica/). Nowcasting and estimation of the [effective reproduction number (Rt)](../../conceptos-y-metodos/numero-reproductivo-basico-y-efectivo/) from the curve, developed extensively during COVID-19, are now routine in many public health agencies.

## Debates and common mistakes

- **Using separated bars or a line.** With few cases, a line suggests a continuity that does not exist; the histogram is the norm.
- **Logarithmic scale without warning.** Useful for seeing exponential growth, but misleading for readers who do not recognise it.
- **Confusing cumulative with new cases.** A cumulative curve never falls, even when the epidemic ends.
- **Reading the shape without knowing the incubation period.** Without it, a continuous source cannot be distinguished from propagated transmission.

## Sources

1. Centers for Disease Control and Prevention. *Principles of Epidemiology in Public Health Practice*. 3rd ed. Atlanta: CDC; 2012. Lesson 6.
2. European Centre for Disease Prevention and Control. *Field Epidemiology Manual (FEM wiki)*: epidemic curves. Stockholm: ECDC; accessed 2026.
3. European Centre for Disease Prevention and Control. *Measles and rubella monthly monitoring*. Stockholm: ECDC; December 2025.
4. European Food Safety Authority, European Centre for Disease Prevention and Control. The European Union One Health 2024 Zoonoses Report. *EFSA Journal*. 2025. doi:10.2903/j.efsa.2025.9759
5. Celentano DD, Szklo M. *Gordis Epidemiology*. 7th ed. Philadelphia: Elsevier; 2024.
6. Rasmussen SA, Goodman RA, eds. *The CDC Field Epidemiology Manual*. New York: Oxford University Press; 2019.
7. Centro Nacional de Epidemiología (ISCIII). *Informes de la Red Nacional de Vigilancia Epidemiológica sobre COVID-19*. Madrid: ISCIII; 2020-2022.
