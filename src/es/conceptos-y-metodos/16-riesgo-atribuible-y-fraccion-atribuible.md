---
title: Riesgo atribuible y fracción atribuible
desc: Cuántos casos se deben de verdad a una exposición y cuántos se evitarían si desapareciera. Diferencia de riesgos, fracción atribuible en expuestos y poblacional (fórmula de Levin), con ejemplos resueltos y los errores de interpretación más comunes.
img: concep-riesgo-atribuible-y-fraccio
img_alt: Señal de prohibido fumar
img_pie: El riesgo atribuible separa los casos que se deben a la exposición de los que habrían aparecido igualmente.
health: si
grupo: Medir la asociación
rel: conceptos-y-metodos/riesgo-relativo, conceptos-y-metodos/numero-necesario-a-tratar, enfermedades/tabaquismo, guias-y-recursos/carga-mundial-de-enfermedad, prevencion-y-salud-publica/paradoja-de-la-prevencion-de-rose, calculadoras/calculadora-de-tabla-2-2
---
**En resumen**

- **Qué mide:** El exceso de enfermedad que se debe a una exposición (fumar, contaminación, hipertensión): en los expuestos y en toda la población. Responde a la pregunta de salud pública «¿cuántos casos evitaríamos?».
- **Cómo se calcula:** Riesgo atribuible = incidencia en expuestos − incidencia en no expuestos. Fracción atribuible en expuestos = (RR − 1) / RR. Fracción atribuible poblacional (Levin) = Pe(RR − 1) / [1 + Pe(RR − 1)].
- **Cómo se interpreta:** Un riesgo atribuible de 13 por 1.000 significa 13 casos de más por cada 1.000 expuestos. Una fracción atribuible poblacional del 30 % significa que, si la exposición desapareciera (y la relación fuera causal), se evitaría el 30 % de los casos.
- **Errores frecuentes:** Interpretarla sin causalidad demostrada, olvidar la confusión, sumar fracciones de varios factores esperando que den 100 % y confundir «atribuible» con «evitable a corto plazo».

## Qué es el riesgo atribuible

El [riesgo relativo](../riesgo-relativo/) dice **cuántas veces** más enferman los expuestos que los no expuestos. Es la medida preferida para valorar si una asociación puede ser causal, pero no dice **cuánta enfermedad** produce la exposición. Para eso existen las **medidas de impacto**, que trabajan con diferencias en lugar de cocientes:

| Medida | Otros nombres | Pregunta que responde |
|---|---|---|
| **Riesgo atribuible (RA)** | Diferencia de riesgos, exceso de riesgo, riesgo atribuible en expuestos | ¿Cuántos casos de más hay por cada 1.000 expuestos? |
| **Fracción atribuible en expuestos (FAe)** | Proporción atribuible, RA %, fracción etiológica | De los casos en expuestos, ¿qué proporción se debe a la exposición? |
| **Riesgo atribuible poblacional (RAP)** | Diferencia de riesgos poblacional | ¿Cuántos casos de más hay por cada 1.000 habitantes de la población general? |
| **Fracción atribuible poblacional (FAP)** | Proporción atribuible poblacional, PAF | De todos los casos de la población, ¿qué proporción se debe a la exposición? |

Son la herramienta básica de la planificación sanitaria: el estudio de [carga mundial de enfermedad](../../guias-y-recursos/carga-mundial-de-enfermedad/) las usa para repartir las muertes y los [AVAD](../anos-de-vida-ajustados-por-discapacidad/) entre los factores de riesgo. Todas se calculan a partir de la [incidencia](../incidencia-y-prevalencia/), así que exigen datos de un [estudio de cohortes](../estudios-de-cohortes/) o de un ensayo, o bien combinar un riesgo relativo con la prevalencia de la exposición.

## Las fórmulas

Con la tabla 2×2 clásica (a, b: expuestos enfermos y sanos; c, d: no expuestos enfermos y sanos):

- Incidencia en expuestos: **Ie = a / (a + b)**
- Incidencia en no expuestos: **Io = c / (c + d)**
- Incidencia en la población total: **It = (a + c) / N**
- **RA = Ie − Io**
- **FAe = (Ie − Io) / Ie = (RR − 1) / RR**
- **RAP = It − Io = RA × Pe** (Pe: proporción de la población expuesta)
- **FAP = (It − Io) / It**, que equivale a la **fórmula de Levin (1953): FAP = Pe(RR − 1) / [1 + Pe(RR − 1)]**
- **Fórmula de Miettinen (1974): FAP = pc × (RR − 1) / RR**, donde pc es la proporción de **casos** que estaban expuestos. Es la preferida cuando hay [confusión](../confusion-y-modificacion-del-efecto/), porque admite un RR ajustado; la de Levin con un RR ajustado da un resultado sesgado (Rockhill y cols., 1998).

Cuando la exposición protege (RR < 1), se habla de **fracción prevenida**: FP = 1 − RR en los expuestos.

## Ejemplo resuelto paso a paso

**Ejemplo (datos inventados).** Una cohorte sigue 10 años a 10.000 fumadores y 10.000 no fumadores. Aparecen 140 cánceres de pulmón en los fumadores y 10 en los no fumadores. En esa población fuma el 25 % de los adultos.

| | Cáncer de pulmón | Sin cáncer | Total | Incidencia a 10 años |
|---|---|---|---|---|
| Fumadores | 140 | 9.860 | 10.000 | 1,4 % (14 por 1.000) |
| No fumadores | 10 | 9.990 | 10.000 | 0,1 % (1 por 1.000) |

1. **Riesgo relativo:** RR = 14 / 1 = **14**.
2. **Riesgo atribuible:** RA = 14 − 1 = **13 casos por 1.000 fumadores en 10 años**.
3. **Fracción atribuible en expuestos:** FAe = (14 − 1) / 14 = **0,929 → 92,9 %**. De cada 100 cánceres de pulmón en fumadores, unos 93 no habrían ocurrido sin el tabaco.
4. **Incidencia en la población general** (25 % de fumadores): It = 0,25 × 14 + 0,75 × 1 = 3,5 + 0,75 = **4,25 por 1.000**.
5. **Riesgo atribuible poblacional:** RAP = 4,25 − 1 = **3,25 por 1.000** (también 13 × 0,25).
6. **Fracción atribuible poblacional:** FAP = 3,25 / 4,25 = **76,5 %**. Con Levin: 0,25 × 13 / (1 + 0,25 × 13) = 3,25 / 4,25 = **76,5 %**. Coinciden.

Conclusión del ejemplo: si nadie fumara, y suponiendo que la relación es causal y que no hay confusión, se evitarían tres de cada cuatro cánceres de pulmón de esa población. Puedes comprobar las cifras con la [calculadora de tabla 2×2](../../calculadoras/calculadora-de-tabla-2-2/).

## Cómo se interpreta

| Medida | Valor | Lectura correcta |
|---|---|---|
| RA | 0 | La exposición no añade casos |
| RA | 13 por 1.000 en 10 años | 13 casos de más por cada 1.000 expuestos en ese plazo |
| FAe | 93 % | El 93 % de los casos en expuestos se debe a la exposición |
| FAP | 76 % | El 76 % de los casos de la población se evitaría eliminando la exposición |
| FAP | 3 % | Factor con poco peso poblacional, aunque su RR sea alto (exposición rara) |

### Riesgo relativo alto no es lo mismo que mucho impacto

**Ejemplo (datos inventados).** Una exposición multiplica por 5 el riesgo de una enfermedad rara (de 1 a 5 por 100.000 al año): RA = 4 por 100.000. Otra solo lo multiplica por 1,5, pero la enfermedad es frecuente (de 1.000 a 1.500 por 100.000): RA = 500 por 100.000. La segunda produce **125 veces más casos**. Es lo que ocurre con el tabaco: su RR para el cáncer de pulmón es mucho mayor que para la cardiopatía isquémica, pero como la enfermedad cardiovascular es muy frecuente, el tabaco causa un número de muertes cardiovasculares del mismo orden o mayor (Doll y Peto, cohorte de médicos británicos).

### La fracción poblacional depende de cuánta gente está expuesta

Con el mismo RR = 14, si fumara el 5 % de la población, la FAP sería 0,05 × 13 / (1 + 0,65) = **39 %**; si fumara el 50 %, sería **87 %**. Por eso las políticas de control del [tabaquismo](../../enfermedades/tabaquismo/) que reducen la prevalencia reducen directamente la fracción atribuible.

**Cuidado con la interpretación**

La fracción atribuible solo tiene sentido si la relación es **causal** (ver [criterios de Bradford Hill](../causalidad-y-criterios-de-bradford-hill/)) y si el RR está libre de sesgo y confusión. Además, «atribuible» no significa «evitable mañana»: si se elimina una exposición acumulada durante décadas, el riesgo tarda años en bajar, y quitar un factor puede no ser posible del todo (no existe una contaminación cero) o puede desplazar a otro.

## Errores frecuentes (también en prensa)

1. **Sumar fracciones atribuibles esperando 100 %.** Una enfermedad tiene varias causas que actúan juntas. Si el tabaco y el amianto interactúan, un mismo caso de cáncer «se debe» a ambos y se puede evitar quitando cualquiera de los dos. Por eso las FAP de distintos factores **pueden sumar más del 100 %** (Rothman, Greenland y Lash). No es un error de cálculo.
2. **Usar la fórmula de Levin con un RR ajustado.** Si hay confusión, hay que usar la de Miettinen con la proporción de casos expuestos, o métodos de regresión.
3. **Confundir FAe con FAP.** Que el 93 % de los cánceres de pulmón en fumadores se deba al tabaco no significa que el 93 % de todos los cánceres de pulmón se deban al tabaco.
4. **Leer el RA sin plazo.** «13 por 1.000» sin decir en cuántos años no informa.
5. **Titulares de «X causa el 20 % de...»** a partir de estudios transversales o ecológicos, sin causalidad demostrada (ver [correlación no es causalidad](../correlacion-no-es-causalidad/)).
6. **Interpretarlo en el individuo.** La FAe es una proporción de casos en un grupo; no permite decir si el cáncer de una persona concreta se debió a su exposición (aunque se use, con cautela, en peritajes de enfermedad profesional).

## Relación con otras medidas

- El **[número necesario a tratar](../numero-necesario-a-tratar/)** es el inverso de la diferencia de riesgos cuando la exposición es un tratamiento: NNT = 1 / RA. Con RA = 13 por 1.000, el «número necesario a exponer para causar un caso» sería 1.000 / 13 ≈ 77.
- La **[odds ratio](../odds-ratio/)** de un estudio de casos y controles no permite calcular el RA (no hay incidencias), pero sí la FAP con la fórmula de Miettinen si la enfermedad es rara.
- La **[paradoja de la prevención de Rose](../../prevencion-y-salud-publica/paradoja-de-la-prevencion-de-rose/)** se explica con estas medidas: muchas personas con riesgo moderado generan más casos que pocas con riesgo alto, porque su RAP es mayor.

## Ejemplos reales

- **Carga mundial de enfermedad.** El análisis de factores de riesgo del GBD 2021 (*Lancet*, 2024) calcula fracciones atribuibles para 88 factores en 204 países. El primer factor en 2021 fue la contaminación por partículas, con un 8,0 % de los AVAD mundiales, seguido de la presión arterial sistólica elevada y el tabaco (ver [contaminación del aire](../../enfermedades/contaminacion-del-aire/) e [hipertensión arterial](../../enfermedades/hipertension-arterial/)).
- **Tabaco.** La OMS estima que el tabaco causa más de 7 millones de muertes al año en el mundo, de ellas en torno a 1,6 millones en personas no fumadoras expuestas al humo ajeno. Son, en esencia, muertes atribuibles calculadas con fracciones atribuibles.
- **La cohorte de médicos británicos.** Iniciada en 1951 por [Richard Doll y Austin Bradford Hill](../../personajes/richard-doll-y-austin-bradford-hill/), permitió calcular no solo el RR del tabaco para el cáncer de pulmón, sino el exceso absoluto de muertes; su seguimiento a 50 años (Doll y cols., *BMJ*, 2004) mostró que los fumadores habituales morían unos 10 años antes.
- **Enfermedad cardiovascular.** Gran parte de la carga de [enfermedad cardiovascular](../../enfermedades/enfermedad-cardiovascular/) se atribuye a un puñado de factores modificables (presión arterial, colesterol, tabaco, glucosa, obesidad), lo que orienta las estrategias de prevención.

## Preguntas de examen típicas

**1. En una cohorte, la incidencia de infarto es de 12 por 1.000 en hipertensos y de 4 por 1.000 en normotensos. ¿Cuál es la fracción atribuible en expuestos?**
RR = 3; FAe = (3 − 1) / 3 = **66,7 %**. Dos de cada tres infartos en hipertensos se deben a la hipertensión (si la relación es causal).

**2. Un factor tiene RR = 2 y lo presenta el 40 % de la población. ¿Cuál es la fracción atribuible poblacional?**
Levin: 0,4 × 1 / (1 + 0,4) = 0,4 / 1,4 = **28,6 %**.

**3. ¿Por qué las fracciones atribuibles de varios factores pueden sumar más del 100 %?**
Porque los factores actúan conjuntamente en un mismo caso (causalidad multifactorial): cada caso puede evitarse eliminando cualquiera de sus causas, de modo que se cuenta en la fracción de cada una.

## Fuentes

1. Levin ML. The occurrence of lung cancer in man. *Acta Unio Int Contra Cancrum*. 1953;9(3):531-541.
2. Miettinen OS. Proportion of disease caused or prevented by a given exposure, trait or intervention. *Am J Epidemiol*. 1974;99(5):325-332.
3. Rockhill B, Newman B, Weinberg C. Use and misuse of population attributable fractions. *Am J Public Health*. 1998;88(1):15-19.
4. Doll R, Peto R, Boreham J, Sutherland I. Mortality in relation to smoking: 50 years' observations on male British doctors. *BMJ*. 2004;328(7455):1519.
5. GBD 2021 Risk Factors Collaborators. Global burden and strength of evidence for 88 risk factors in 204 countries and 811 subnational locations, 1990–2021: a systematic analysis for the Global Burden of Disease Study 2021. *Lancet*. 2024;403(10440):2162-2203.
6. Organización Mundial de la Salud. [Tabaco: nota descriptiva](https://www.who.int/es/news-room/fact-sheets/detail/tobacco) (consultada en 2026).
7. Celentano DD, Szklo M, Farag YMK. *Gordis Epidemiology*. 7.ª ed. Filadelfia: Elsevier; 2024.
8. Rothman KJ, Greenland S, Lash TL, VanderWeele TJ, Haneuse S. *Modern Epidemiology*. 4.ª ed. Filadelfia: Wolters Kluwer; 2021.
9. Hernán MA, Robins JM. *Causal Inference: What If*. Boca Raton: Chapman & Hall/CRC; 2025 (versión en línea revisada, 2024).
