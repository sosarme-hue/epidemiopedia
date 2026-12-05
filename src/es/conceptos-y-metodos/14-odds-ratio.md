---
title: Odds ratio
desc: La medida de asociación de los estudios de casos y controles y de la regresión logística. Qué es una odds, cómo se calcula la odds ratio con la tabla 2×2, el ejemplo real de Doll y Hill de 1950, cuándo se parece al riesgo relativo y cuándo engaña.
img: concep-odds-ratio
img_alt: Esquema de cómo se calcula una odds ratio
img_pie: La odds ratio compara las odds de exposición entre casos y controles.
health: si
grupo: Medir la asociación
rel: conceptos-y-metodos/riesgo-relativo, conceptos-y-metodos/estudios-de-casos-y-controles, conceptos-y-metodos/confusion-y-modificacion-del-efecto, calculadoras/calculadora-de-tabla-2-2, personajes/richard-doll-y-austin-bradford-hill, vacunas/eficacia-y-efectividad-vacunal
---
**En resumen**

- **Qué mide:** La fuerza de la asociación entre una exposición y una enfermedad, comparando las *odds* (la razón entre la probabilidad de que algo ocurra y la de que no ocurra) en dos grupos.
- **Cómo se calcula:** OR = (a × d) / (b × c) en una tabla 2×2. Es la medida propia de los estudios de casos y controles y el resultado natural de la regresión logística.
- **Cómo se interpreta:** OR = 1, no hay asociación; OR > 1, la exposición es más frecuente en los casos (factor de riesgo); OR < 1, menos frecuente (factor protector). Si la enfermedad es rara, la OR se aproxima al riesgo relativo.
- **Errores frecuentes:** Leer una OR como si fuera un riesgo relativo cuando el desenlace es frecuente (exagera el efecto) y confundir *odds* con probabilidad.

## Qué es una odds

La **odds** (en castellano también «oportunidad», «ventaja» o, en América, «momio») es el cociente entre la **probabilidad de que un suceso ocurra** y la **probabilidad de que no ocurra**: odds = p / (1 − p). Es el lenguaje de las apuestas: si un caballo tiene una probabilidad de ganar del 20 %, su odds es 0,20 / 0,80 = 0,25, es decir, «1 a 4».

| Probabilidad (p) | Odds = p / (1 − p) |
|---|---|
| 1 % | 0,0101 |
| 10 % | 0,111 |
| 20 % | 0,25 |
| 50 % | 1 |
| 80 % | 4 |

Cuando la probabilidad es pequeña, **odds y probabilidad casi coinciden**; cuando es grande, se separan mucho. De ahí nace casi todo lo que hay que saber sobre la odds ratio.

## Qué es la odds ratio

La **odds ratio (OR)**, o razón de odds, es el cociente entre dos odds. En un [estudio de casos y controles](../estudios-de-casos-y-controles/) se comparan las **odds de exposición** entre los casos (enfermos) y los controles (sanos). Gracias a una propiedad matemática, esa OR es idéntica a la razón de las **odds de enfermedad** entre expuestos y no expuestos, que es lo que interesa. Por eso, aunque en los casos y controles no se puede calcular la incidencia ni el [riesgo relativo](../riesgo-relativo/), sí se puede estimar la OR.

### Fórmula

| | Casos | Controles |
|---|---|---|
| **Expuestos** | a | b |
| **No expuestos** | c | d |

- Odds de exposición en los casos = a / c
- Odds de exposición en los controles = b / d
- **OR = (a/c) / (b/d) = (a × d) / (b × c)** (el «producto cruzado»)

### Intervalo de confianza del 95 % (método de Woolf)

- EE[ln(OR)] = raíz cuadrada de (1/a + 1/b + 1/c + 1/d)
- IC 95 % = exp[ln(OR) ± 1,96 × EE]

## Ejemplo real resuelto: Doll y Hill, 1950

En 1950, [Richard Doll y Austin Bradford Hill](../../personajes/richard-doll-y-austin-bradford-hill/) publicaron en el *BMJ* un estudio de casos y controles en hospitales de Londres. Entre **649 hombres con cáncer de pulmón**, solo **2** no fumaban; entre **649 controles** varones con otras enfermedades, emparejados por edad, **27** no fumaban.

| | Casos (cáncer de pulmón) | Controles |
|---|---|---|
| **Fumadores** | 647 | 622 |
| **No fumadores** | 2 | 27 |

Paso a paso (cálculo propio con los datos publicados):

1. **Odds de fumar en los casos** = 647 / 2 = 323,5.
2. **Odds de fumar en los controles** = 622 / 27 = 23,0.
3. **OR** = 323,5 / 23,0 = (647 × 27) / (622 × 2) = 17.469 / 1.244 = **14,0**.
4. **IC 95 %**: 1/647 + 1/622 + 1/2 + 1/27 = 0,0015 + 0,0016 + 0,5000 + 0,0370 = 0,5402; raíz = 0,735; 1,96 × 0,735 = 1,44. Como ln(14,0) = 2,64, el intervalo va de exp(1,20) = **3,3** a exp(4,08) = **59**.

El intervalo es muy ancho porque **solo había 2 casos no fumadores**: la celda más pequeña domina la precisión. Aun así, el límite inferior (3,3) indica una asociación fuerte. El estudio de cohortes de médicos británicos que los mismos autores iniciaron en 1951 confirmó después el hallazgo. Más contexto en [tabaquismo](../../enfermedades/tabaquismo/).

## Cuándo se parece al riesgo relativo y cuándo no

### Ejemplo numérico (ejemplo inventado)

Dos cohortes imaginarias de 1.000 expuestos y 1.000 no expuestos:

| Situación | Casos en expuestos | Casos en no expuestos | RR | OR |
|---|---|---|---|---|
| Enfermedad rara | 20 (2 %) | 10 (1 %) | 2,0 | (20 × 990) / (980 × 10) = **2,02** |
| Enfermedad frecuente | 400 (40 %) | 200 (20 %) | 2,0 | (400 × 800) / (600 × 200) = **2,67** |

Con un desenlace raro (por debajo del 10 %, como regla práctica), OR ≈ RR. Con un desenlace frecuente, la OR **se aleja de 1 más que el RR** y exagera la impresión de efecto. Si se conoce el riesgo en los no expuestos (P0), puede aproximarse el RR con la fórmula de Zhang y Yu: **RR ≈ OR / (1 − P0 + P0 × OR)**. En el segundo ejemplo: 2,67 / (1 − 0,2 + 0,2 × 2,67) = 2,67 / 1,334 = **2,0**.

Además, si en un estudio de casos y controles los controles se seleccionan por **muestreo por densidad de incidencia** (entre las personas en riesgo en el momento en que aparece cada caso), la OR estima directamente la **razón de tasas**, aunque la enfermedad no sea rara.

## Cómo se interpreta

| Valor de la OR | Interpretación |
|---|---|
| OR = 1 | No hay asociación |
| OR > 1 | La exposición se asocia a mayor odds de enfermedad |
| OR < 1 | La exposición se asocia a menor odds (posible efecto protector) |
| IC 95 % que incluye el 1 | Compatible con ausencia de asociación |

## Dónde aparece la odds ratio

- **Estudios de casos y controles**, en especial en la [investigación de brotes](../../vigilancia-y-control/investigacion-de-un-brote-paso-a-paso/): se compara qué comieron los enfermos y los sanos de un banquete. Los estudios de casos y controles contribuyeron a relacionar el aceite de colza desnaturalizado con el [síndrome del aceite tóxico de 1981](../../brotes-y-pandemias/sindrome-del-aceite-toxico-1981/).
- **Regresión logística:** el exponente de cada coeficiente es una OR **ajustada** por las demás variables, la herramienta habitual para controlar la [confusión](../confusion-y-modificacion-del-efecto/).
- **Estudios de casos y controles emparejados:** la OR se calcula con los pares discordantes: OR = pares en los que solo el caso está expuesto / pares en los que solo el control está expuesto.
- **Diseño test-negativo para vacunas:** se comparan personas con síntomas y prueba positiva frente a las que dan negativo; la [efectividad vacunal](../../vacunas/eficacia-y-efectividad-vacunal/) es (1 − OR) × 100. Es el método que usan cada temporada las redes europeas para la gripe y la COVID-19.
- **Metaanálisis** de desenlaces binarios, donde la OR tiene propiedades matemáticas cómodas (ver [revisiones sistemáticas y metaanálisis](../revisiones-sistematicas-y-metaanalisis/)).

## Errores frecuentes de interpretación

1. **«OR = 3: el triple de riesgo».** Solo es aproximadamente cierto si la enfermedad es rara. Con desenlaces frecuentes, la OR sobrestima el RR.
2. **Confundir odds con probabilidad.** Una odds de 1 equivale a una probabilidad del 50 %, no del 100 %.
3. **Olvidar los sesgos propios de los casos y controles**: de selección de los controles y de memoria de los casos (ver [sesgos en epidemiología](../sesgos-en-epidemiologia/)). Una OR muy precisa puede estar sesgada.
4. **Comparar OR ajustadas por distintas variables** en distintos estudios, como si midieran lo mismo: la OR cambia al añadir variables al modelo aunque no haya confusión (no es «colapsable»).
5. **Ignorar el intervalo de confianza**, sobre todo cuando alguna celda tiene muy pocos casos, como en el ejemplo de 1950. La [calculadora de intervalos de confianza](../../calculadoras/calculadora-de-intervalos-de-confianza/) ayuda a verlo.

La guía [STROBE](../../guias-y-recursos/strobe/) recomienda presentar las estimaciones sin ajustar y ajustadas, indicar por qué variables se ajusta y dar, cuando sea relevante, también riesgos absolutos.

## Preguntas de examen típicas

**1. En un estudio de casos y controles, 40 de 100 casos y 20 de 100 controles estuvieron expuestos. Calcula la OR.**
OR = (40 × 80) / (60 × 20) = 3.200 / 1.200 = **2,67**.

**2. ¿Por qué en un estudio de casos y controles se calcula la OR y no el RR?**
Porque la proporción de casos la fija el investigador; no se conoce la incidencia, pero la OR de exposición es igual a la OR de enfermedad y, si la enfermedad es rara, aproxima el RR.

**3. Un ensayo con un desenlace del 30 % en el grupo control da OR = 0,5. ¿El fármaco reduce el riesgo a la mitad?**
No: con un desenlace frecuente la OR exagera el efecto. Con la fórmula de Zhang y Yu, RR ≈ 0,5 / (1 − 0,3 + 0,3 × 0,5) = 0,5 / 0,85 ≈ **0,59**, una reducción relativa de alrededor del 41 %.

## Fuentes

1. Celentano DD, Szklo M, Farag Y. *Gordis Epidemiology*. 7.ª ed. Filadelfia: Elsevier; 2024.
2. Hopewell S, Chan AW, Collins GS, et al. CONSORT 2025 statement: updated guideline for reporting randomised trials. *BMJ*. 2025;389:e081123.
3. Rothman KJ, Greenland S, Lash TL, et al. *Modern Epidemiology*. 4.ª ed. Filadelfia: Wolters Kluwer; 2021.
4. Doll R, Hill AB. Smoking and carcinoma of the lung: preliminary report. *BMJ*. 1950;2:739-748.
5. Zhang J, Yu KF. What's the relative risk? A method of correcting the odds ratio in cohort studies of common outcomes. *JAMA*. 1998;280:1690-1691.
6. Von Elm E, Altman DG, Egger M, et al. The Strengthening the Reporting of Observational Studies in Epidemiology (STROBE) statement: guidelines for reporting observational studies. *Lancet*. 2007;370:1453-1457.
7. European Centre for Disease Prevention and Control. *Field Epidemiology Manual* (FEM Wiki). Estocolmo: ECDC.

*Fuentes revisadas y actualizadas en diciembre de 2026.*
