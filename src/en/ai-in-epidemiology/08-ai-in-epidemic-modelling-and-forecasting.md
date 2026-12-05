---
title: AI in epidemic modelling and forecasting
desc: SIR models, machine learning and model ensembles: what AI adds to forecasting influenza, COVID-19 or dengue, what the evaluations of FluSight and the European hubs show, and why no model is accurate beyond a few weeks.
img: ia-pronosticos
img_alt: Chart of an epidemic curve with a shaded forecast band extending into the future
img_pie: A good epidemic forecast does not give a single number but a range of likely values.
health: si
grupo: Applications
rel: conceptos-y-metodos/modelos-epidemiologicos, calculadoras/simulador-sir-de-una-epidemia, conceptos-y-metodos/numero-reproductivo-basico-y-efectivo, vigilancia-y-control/preparacion-ante-pandemias, ia-en-epidemiologia/ia-en-la-vigilancia-y-la-deteccion-de-brotes, enfermedades/gripe
---
**In brief**

- **What it is:** The use of machine learning, alone or combined with classical epidemiological models (such as SIR), to forecast how many cases, hospital admissions or deaths there will be in the coming weeks, or to estimate the course of an epidemic.
- **What it is used for in epidemiology:** To anticipate hospital demand in the influenza season, help plan resources in a pandemic, predict dengue outbreaks using climate data, or combine many surveillance sources into a single estimate.
- **Real example:** In the 2021-22 and 2022-23 seasons, the CDC's FluSight ensemble was one of the most reliable forecasters of influenza hospital admissions in the United States but, like all models, it performed worse during rapid changes and further ahead (*Nature Communications*, 2024).
- **Limits:** Epidemics depend on human behaviour and policy decisions that the model cannot know in advance; accuracy falls quickly beyond 2-4 weeks, and AI methods have not been shown to be consistently better than classical ones.

## What it is and how it works

There are three main families of models for anticipating an epidemic:

| Type | How it works | Strengths | Weaknesses |
|---|---|---|---|
| **Mechanistic** (SIR, SEIR, agent-based models) | Represent how infection spreads: susceptible, infected, recovered, contacts | Allow "what if" simulations (vaccinating, closing schools); interpretable | Depend on assumptions (R, duration of immunity) that may be wrong |
| **Statistical** (time series, regression) | Extrapolate the recent trend and seasonality | Simple, good in the short term | Do not understand transmission; fail with sudden changes |
| **Machine learning** (decision trees, neural networks, time-series foundation models) | Learn complex patterns from many variables (climate, mobility, searches, wastewater) | Combine many sources; capture non-linear relationships | Need a lot of historical data; opaque; overfitting |

**Hybrid models** are increasingly common: a mechanistic model whose parameters (for example, the [effective reproduction number](../../conceptos-y-metodos/numero-reproductivo-basico-y-efectivo/)) are estimated with machine learning from mobility or climate data. Above all, there are **ensembles**: the forecasts of many teams are combined and, for example, the median is taken. An ensemble forecast is usually more stable than any individual model. The basis of SIR models is explained in [epidemiological models](../../conceptos-y-metodos/modelos-epidemiologicos/) and can be tried out in the [SIR simulator](../../calculadoras/simulador-sir-de-una-epidemia/).

### Forecast, projection and scenario

**Important**: these are not the same:

- **Forecast**: what is expected to happen in the next 1-4 weeks, with an interval. It can be checked afterwards.
- **Scenario**: what would happen **if** certain assumptions held (a new variant, a given vaccine coverage). It is not a prediction, and it does not "fail" if the assumption does not occur.

Many criticisms of "pandemic models" confused the two.

### How a forecast is evaluated (teaching example, invented data)

A model forecasts **1,200 influenza admissions** for next week, with a 95% prediction interval of 900 to 1,600. There are **1,450**. The value falls within the interval: the forecast is **well calibrated** this week, although the central value was off by 250 (a 17% error).

Two things are evaluated over many weeks:

1. **Coverage**: 95% intervals should contain the true value about 95% of the time. If they contain it only 70% of the time, the model is overconfident.
2. **Accuracy**: measured with scores such as the *weighted interval score* (WIS), which penalises both the distance from the true value and the width of the interval, and compared with a **naive baseline model** (for example, "next week will be the same as this week"). A sophisticated model that does not beat this naive baseline adds nothing.

## Real studies and applications

### FluSight: a decade of influenza forecasts

Since the 2013-14 season the CDC has run the **FluSight** challenge, in which dozens of teams submit weekly [influenza](../../enfermedades/gripe/) forecasts. In the evaluation of the 2021-22 and 2022-23 seasons (Mathis and colleagues, *Nature Communications*, 2024), with confirmed hospital admissions as the target, **only 6 of 23 models** beat the baseline in the first season and **12 of 18** in the second. The **ensemble** was among the best (2nd and 5th place), but accuracy and interval coverage worsened further ahead and during rapid changes in trend.

### COVID-19 hubs in the United States and Europe

During the [COVID-19 pandemic](../../brotes-y-pandemias/pandemia-de-covid-19/), the US **COVID-19 Forecast Hub** (Cramer and colleagues, *PNAS*, 2022) and the **European COVID-19 Forecast Hub** coordinated with ECDC (Sherratt and colleagues, *eLife*, 2023) collected thousands of forecasts. Their conclusions agreed: the **ensemble** was more reliable than almost all individual models, and case forecasts beyond 1-2 weeks were unreliable; death forecasts were somewhat better because deaths follow cases with a delay.

### RespiCast and RespiCompass (ECDC)

At the end of **2023** ECDC launched **RespiCast**, the European respiratory diseases forecasting hub, which collects weekly probabilistic 1-4-week forecasts of influenza-like illness, acute respiratory infection and COVID-19 in European countries and publishes an ensemble. It is complemented by **RespiCompass**, a **scenario** modelling hub for the respiratory season. Both illustrate the current trend: rather than one "intelligent" model, many models evaluated openly and combined.

### Dengue and climate

[Dengue](../../enfermedades/dengue/) depends on temperature, rainfall and the *Aedes* mosquito. In an open challenge run by the US government to forecast dengue in Peru and Puerto Rico (Johansson and colleagues, *PNAS*, 2019), ensembles were again among the best. With the spread of locally acquired dengue in Europe (see [dengue in Europe](../../novedades/dengue-en-europa/)) and [climate change](../../enfermedades/cambio-climatico-y-salud/), interest in these models is growing, and they also benefit from new AI-based weather forecasts.

## Advantages over classical methods

- **Integration of many sources**: clinical surveillance, [wastewater](../../vigilancia-y-control/vigilancia-de-aguas-residuales/), mobility, climate, internet searches.
- **Non-linear relationships**: the effect of heat or humidity on transmission is not a straight line.
- **Correction for reporting delays** (*nowcasting*): estimating this week's cases that have not yet been reported.
- **Automation**: weekly forecasts for many countries and diseases with little manual work.

## Limits, biases and common errors

- **Overfitting**: with few seasons of data (one a year for influenza), a complex model learns the noise; it predicts the past very well and the future badly.
- **Little data on the exceptional**: a pandemic or a new variant does not resemble anything in the training set.
- **Data drift**: case definitions, testing intensity or reporting practices change, and the model goes out of tune.
- **Self-defeating prophecies**: if an alarming forecast leads to [non-pharmaceutical interventions](../../vigilancia-y-control/medidas-no-farmacologicas/), the epidemic changes and the forecast appears to have "failed".
- **Data leakage**: evaluating a model with data that were not available at the time of the forecast (already corrected data) overestimates its performance; honest evaluations use the data "as known" each week.
- **Opacity**: a model that cannot explain why it predicts a peak is hard to defend to decision-makers.
- **Intervals that are too narrow**: a single figure or an optimistic interval conveys false certainty (see [risk communication](../../vigilancia-y-control/comunicacion-de-riesgos/)).

## How to read an AI epidemic forecasting study critically

1. Is it a **forecast** or a **scenario**?
2. Was it evaluated **prospectively** (forecasts registered before the outcome was known) or retrospectively?
3. Were the data used **as they were available** at each point in time?
4. Is it compared with a **naive baseline** and with classical models?
5. Are **prediction intervals** and their coverage reported, not just an average error?
6. How many seasons or regions were evaluated? Does it work outside where it was developed ([external validity](../../conceptos-y-metodos/validez-interna-y-externa/))?
7. Is performance broken down by **horizon** (1, 2, 3, 4 weeks)?
8. Are the code and data published?

## Situation in Spain, the UK and Europe

- **ECDC** coordinates RespiCast and RespiCompass, to which teams from several European countries contribute; their results are public and updated weekly during the season.
- In Spain, the acute respiratory infection surveillance system (**SiVIRA**) of the [National Centre of Epidemiology and RENAVE](../../guias-y-recursos/centro-nacional-de-epidemiologia-y-renave/) provides the underlying data; during COVID-19 many Spanish academic groups published models. As far as we know, there is no official national AI-based forecasting system that has been publicly evaluated. In the UK, UKHSA publishes modelling outputs for respiratory infections, drawing on academic groups.
- The **EU AI Act** mainly affects systems that make decisions about individuals; population forecasting models have fewer obligations, but good transparency practice is still expected. See [regulation and ethics of AI in health](../regulacion-y-etica-de-la-ia-en-salud/).
- The **WHO Pandemic Agreement** (2025) and [pandemic preparedness](../../vigilancia-y-control/preparacion-ante-pandemias/) stress the sharing of data and analytical capacity.

## What we still do not know

- Whether time-series foundation models and large language models **consistently improve** forecasts over classical ensembles.
- How to incorporate **human behaviour** and policy decisions into models.
- What value forecasts have for real **decision-making** (beds, vaccines, staff), beyond their accuracy.
- How to make these models useful in countries with weak surveillance, where they are most needed.

## Exam questions

**1. What is a well-calibrated forecast?**
One whose prediction intervals contain the true value as often as stated: 95% intervals are right about 95% of the time.

**2. A machine-learning model predicts the five influenza seasons it was trained on very well and the sixth badly. What problem is likely?**
Overfitting: the model learnt the peculiarities of the training data and does not generalise; it must be evaluated on out-of-sample data and prospectively.

**3. Why can it not be said that a scenario "failed" if the epidemic did not follow its curve?**
Because a scenario is not a prediction but a simulation conditional on assumptions; if the assumptions do not hold (for example, because measures were introduced), the curve is different.

## Sources

1. Mathis SM, et al. Evaluation of FluSight influenza forecasting in the 2021-22 and 2022-23 seasons with a new target laboratory-confirmed influenza hospitalizations. *Nat Commun*. 2024;15:6289.
2. European Centre for Disease Prevention and Control. [The European Respiratory Diseases Forecasting Hub (RespiCast)](https://respicast.ecdc.europa.eu/). Accessed 2026.
3. Cramer EY, Ray EL, Lopez VK, et al. Evaluation of individual and ensemble probabilistic forecasts of COVID-19 mortality in the United States. *Proc Natl Acad Sci USA*. 2022;119(15):e2113561119.
4. Sherratt K, Gruson H, Grah R, et al. Predictive performance of multi-model ensemble forecasts of COVID-19 across European nations. *eLife*. 2023;12:e81916.
5. Johansson MA, Apfeldorf KM, Dobson S, et al. An open challenge to advance probabilistic forecasting for dengue epidemics. *Proc Natl Acad Sci USA*. 2019;116(48):24268-24274.
6. Reich NG, Brooks LC, Fox SJ, et al. A collaborative multiyear, multimodel assessment of seasonal influenza forecasting in the United States. *Proc Natl Acad Sci USA*. 2019;116(8):3146-3154.
7. Bracher J, Ray EL, Gneiting T, Reich NG. Evaluating epidemic forecasts in an interval format. *PLoS Comput Biol*. 2021;17(2):e1008618.
8. European Centre for Disease Prevention and Control. [RespiCompass: European Respiratory Diseases Scenario Modelling Hub](https://respicompass.ecdc.europa.eu/). Accessed 2026.
9. Regulation (EU) 2024/1689 of the European Parliament and of the Council of 13 June 2024 laying down harmonised rules on artificial intelligence. *Official Journal of the European Union*. 2024.
