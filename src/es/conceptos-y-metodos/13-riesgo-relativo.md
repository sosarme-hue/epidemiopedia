---
title: Riesgo relativo
desc: Cuántas veces más (o menos) frecuente es una enfermedad en los expuestos que en los no expuestos. Fórmula con la tabla 2×2, ejemplo resuelto con su intervalo de confianza, cómo se interpreta y por qué un riesgo relativo sin el riesgo absoluto no informa.
img: concep-riesgo-relativo
img_alt: Gráfico del consumo de tabaco y la mortalidad por cáncer de pulmón en EE. UU.
img_pie: El riesgo relativo compara la incidencia de la enfermedad en dos grupos.
health: si
grupo: Medir la asociación
rel: conceptos-y-metodos/odds-ratio, conceptos-y-metodos/riesgo-atribuible-y-fraccion-atribuible, conceptos-y-metodos/numero-necesario-a-tratar, conceptos-y-metodos/estudios-de-cohortes, calculadoras/calculadora-de-tabla-2-2, enfermedades/tabaquismo
---
**En resumen**

- **Qué mide:** La fuerza de la asociación entre una exposición (fumar, una vacuna, un fármaco) y un desenlace: cuántas veces es mayor (o menor) el riesgo de enfermar en los expuestos que en los no expuestos.
- **Cómo se calcula:** RR = incidencia en expuestos / incidencia en no expuestos = [a/(a+b)] / [c/(c+d)], a partir de una tabla 2×2 de un estudio de cohortes o un ensayo clínico.
- **Cómo se interpreta:** RR = 1, no hay asociación; RR > 1, la exposición se asocia a más riesgo; RR < 1, a menos riesgo (efecto protector). Siempre con su intervalo de confianza.
- **Errores frecuentes:** Darlo sin el riesgo absoluto, decir «un 300 % más» cuando el RR es 3 (es un 200 % más), calcularlo en un estudio de casos y controles o tomarlo como prueba de causalidad.

## Qué es el riesgo relativo

El **riesgo relativo (RR)**, también llamado **razón de riesgos** o *risk ratio*, es el cociente entre la **incidencia acumulada** (el riesgo) de un desenlace en el grupo expuesto y la del grupo no expuesto, durante el mismo periodo de seguimiento. Responde a la pregunta: **¿cuántas veces más probable es enfermar si se está expuesto?**

Es la medida natural de asociación de los [estudios de cohortes](../estudios-de-cohortes/) y de los [ensayos clínicos aleatorizados](../ensayos-clinicos-aleatorizados/), en los que se parte de personas sanas, se conoce quién está expuesto y se cuentan los casos nuevos (la [incidencia](../incidencia-y-prevalencia/)). Cuando se divide entre dos **tasas** de incidencia (casos por persona-tiempo) se habla, en sentido estricto, de **razón de tasas**; en la práctica, ambas se llaman a menudo riesgo relativo.

## Cómo se calcula

### La tabla 2×2

| | Enfermos | Sanos | Total |
|---|---|---|---|
| **Expuestos** | a | b | a + b |
| **No expuestos** | c | d | c + d |

- Riesgo en expuestos (Ie) = a / (a + b)
- Riesgo en no expuestos (Io) = c / (c + d)
- **RR = Ie / Io = [a/(a+b)] / [c/(c+d)]**
- **Diferencia de riesgos (riesgo atribuible)** = Ie − Io
- **Número necesario para dañar (o tratar)** = 1 / |Ie − Io|

### Ejemplo numérico (ejemplo inventado)

Una cohorte sigue durante 10 años a **1.000 trabajadores expuestos** a un disolvente y a **2.000 no expuestos**. Desarrollan la enfermedad 30 expuestos y 20 no expuestos.

| | Enfermos | Sanos | Total |
|---|---|---|---|
| **Expuestos** | 30 | 970 | 1.000 |
| **No expuestos** | 20 | 1.980 | 2.000 |

1. **Riesgo en expuestos** = 30 / 1.000 = 0,03 (**3 %**).
2. **Riesgo en no expuestos** = 20 / 2.000 = 0,01 (**1 %**).
3. **RR** = 0,03 / 0,01 = **3**. Los expuestos tienen **tres veces más riesgo**.
4. **Diferencia de riesgos** = 0,03 − 0,01 = 0,02: **20 casos más por cada 1.000 expuestos** en 10 años (ver [riesgo atribuible](../riesgo-atribuible-y-fraccion-atribuible/)).
5. **Número necesario para dañar** = 1 / 0,02 = **50**: por cada 50 personas expuestas durante 10 años, aparece un caso adicional.

### Intervalo de confianza del 95 %

Se calcula en escala logarítmica:

- EE[ln(RR)] = raíz cuadrada de [1/a − 1/(a+b) + 1/c − 1/(c+d)]
- IC 95 % = exp[ln(RR) ± 1,96 × EE]

Con los datos del ejemplo: 1/30 − 1/1.000 + 1/20 − 1/2.000 = 0,0333 − 0,0010 + 0,0500 − 0,0005 = 0,0818. La raíz cuadrada es 0,286 y 1,96 × 0,286 = 0,561. Como ln(3) = 1,099, el intervalo va de exp(0,538) = **1,71** a exp(1,659) = **5,26**.

**RR = 3 (IC 95 %: 1,71-5,26)**. Como el intervalo no incluye el 1, la asociación es estadísticamente significativa al nivel del 5 %. Más detalle en [intervalos de confianza y valor p](../intervalos-de-confianza-y-valor-p/); puedes hacer estos cálculos con la [calculadora de tabla 2×2](../../calculadoras/calculadora-de-tabla-2-2/).

## Cómo se interpreta

| Valor del RR | Interpretación | Ejemplo de lectura |
|---|---|---|
| RR = 1 | No hay asociación | El riesgo es igual en ambos grupos |
| RR > 1 | Asociación positiva (factor de riesgo) | RR = 1,5: un 50 % más de riesgo |
| RR = 2 | El riesgo se duplica | Un 100 % más de riesgo |
| RR < 1 | Asociación negativa (factor protector) | RR = 0,7: un 30 % menos de riesgo |
| IC 95 % que incluye el 1 | Compatible con ausencia de efecto | No se puede descartar el azar |

Cuando el RR es menor que 1, **1 − RR** es la **reducción relativa del riesgo**. En vacunas, esa misma fórmula da la [eficacia vacunal](../../vacunas/eficacia-y-efectividad-vacunal/): si el riesgo en vacunados es 0,1 % y en no vacunados 1 %, RR = 0,1 y la eficacia es 1 − 0,1 = **90 %**.

### Riesgo relativo y riesgo absoluto

**Importante**: un riesgo relativo, por sí solo, no dice cuánto cambia la probabilidad real de enfermar. Un RR de 2 puede significar pasar de 1 a 2 casos por millón (irrelevante para una persona) o del 10 % al 20 % (enorme). Para decidir hay que conocer también el **riesgo absoluto** y la diferencia de riesgos, o el [número necesario a tratar](../numero-necesario-a-tratar/).

## Ejemplos reales

### Tabaco y cáncer de pulmón

El estudio de los médicos británicos, iniciado en 1951 por [Richard Doll y Austin Bradford Hill](../../personajes/richard-doll-y-austin-bradford-hill/), siguió durante 50 años a unos 34.000 médicos varones. Mostró que la mortalidad por cáncer de pulmón crecía con el número de cigarrillos y era muchas veces mayor en fumadores que en no fumadores, y que los fumadores habituales morían, de media, unos **10 años antes** (Doll y cols., *BMJ*, 2004). Un RR tan alto, con gradiente dosis-respuesta, es uno de los argumentos de los [criterios de Bradford Hill](../causalidad-y-criterios-de-bradford-hill/) para pensar en causalidad. Ver también [tabaquismo](../../enfermedades/tabaquismo/) y cáncer.

### Terapia hormonal y cáncer de mama: el riesgo relativo en la prensa

En 2002, el ensayo Women's Health Initiative publicó que la terapia con estrógenos y progestágeno aumentaba un **26 %** el riesgo de cáncer de mama invasivo (hazard ratio 1,26, una medida emparentada con el RR). En términos absolutos, eran **38 casos frente a 30 por cada 10.000 mujeres y año**: 8 casos más por cada 10.000 mujeres tratadas durante un año. Ambos datos son ciertos, pero los titulares con el 26 % y los titulares con «8 de cada 10.000» transmiten impresiones muy distintas. Por eso la [comunicación de riesgos](../../vigilancia-y-control/comunicacion-de-riesgos/) recomienda dar siempre las dos cifras.

### Carne procesada

En 2015, la Agencia Internacional de Investigación sobre el Cáncer (IARC) estimó que cada 50 g diarios de carne procesada aumentan un **18 %** el riesgo de cáncer colorrectal (RR 1,18). Cálculo ilustrativo: si el riesgo de base a lo largo de la vida fuera del 5 %, pasaría a algo menos del 6 % (5 × 1,18 = 5,9 %). El mensaje relativo es correcto, pero el absoluto es el que permite valorar la decisión individual.

## Errores frecuentes de interpretación

1. **Dar el RR sin el riesgo basal.** Es el error más común en notas de prensa y anuncios. Pregunta siempre: «¿un 50 % más, sobre qué?». Ver [¿qué significa que un riesgo se duplique?](../../preguntas-frecuentes/que-significa-que-un-riesgo-se-duplique/).
2. **Confundir el RR con el porcentaje de aumento.** RR = 3 significa un **200 % más** de riesgo (tres veces el riesgo), no un 300 % más.
3. **Calcularlo en un estudio de casos y controles.** En ese diseño el investigador fija cuántos enfermos y sanos incluye, así que la incidencia no se puede calcular: la medida correcta es la [odds ratio](../odds-ratio/), que se aproxima al RR solo si la enfermedad es poco frecuente.
4. **Tomarlo como prueba de causalidad.** Una asociación fuerte puede deberse a [confusión](../confusion-y-modificacion-del-efecto/) o a [sesgos](../sesgos-en-epidemiologia/). [Correlación no es causalidad](../correlacion-no-es-causalidad/).
5. **Confundirlo con el hazard ratio.** El [hazard ratio](../hazard-ratio-y-analisis-de-supervivencia/) compara la velocidad instantánea a la que ocurren los eventos; se parece al RR cuando el desenlace es raro, pero no es lo mismo.
6. **Comparar RR de estudios con seguimientos distintos.** Un riesgo a 1 año y otro a 10 años no son comparables.

## Preguntas de examen típicas

**1. En un ensayo, la mortalidad es del 4 % con placebo y del 3 % con el fármaco. Calcula el RR, la reducción relativa del riesgo, la reducción absoluta y el NNT.**
RR = 3/4 = **0,75**; reducción relativa = 1 − 0,75 = **25 %**; reducción absoluta = 4 % − 3 % = **1 punto porcentual**; NNT = 1 / 0,01 = **100**.

**2. ¿Por qué no se puede calcular un riesgo relativo en un estudio de casos y controles?**
Porque el número de casos y de controles lo decide el investigador y no refleja la incidencia en la población; se calcula la odds ratio.

**3. Un estudio de cohortes da RR = 1,4 (IC 95 %: 0,9-2,2). ¿Qué concluyes?**
Que el resultado es compatible tanto con un aumento del riesgo como con la ausencia de efecto (el intervalo incluye el 1); no es estadísticamente significativo y hacen falta más datos.

## Fuentes

1. Celentano DD, Szklo M, Farag Y. *Gordis Epidemiology*. 7.ª ed. Filadelfia: Elsevier; 2024.
2. Hernán MA, Robins JM. *Causal Inference: What If*. Boca Raton: Chapman & Hall/CRC; 2020 (con versiones revisadas en línea).
3. Hopewell S, Chan AW, Collins GS, et al. CONSORT 2025 statement: updated guideline for reporting randomised trials. *BMJ*. 2025;389:e081123.
4. Rothman KJ, Greenland S, Lash TL, et al. *Modern Epidemiology*. 4.ª ed. Filadelfia: Wolters Kluwer; 2021.
5. Doll R, Peto R, Boreham J, Sutherland I. Mortality in relation to smoking: 50 years' observations on male British doctors. *BMJ*. 2004;328:1519.
6. Writing Group for the Women's Health Initiative Investigators. Risks and benefits of estrogen plus progestin in healthy postmenopausal women. *JAMA*. 2002;288:321-333.
7. Bouvard V, Loomis D, Guyton KZ, et al. Carcinogenicity of consumption of red and processed meat. *Lancet Oncol*. 2015;16:1599-1600.
8. Centers for Disease Control and Prevention. *Principles of Epidemiology in Public Health Practice*. 3.ª ed. Atlanta: CDC; 2012. Lección 3: medidas de riesgo.

*Fuentes revisadas y actualizadas en diciembre de 2026.*
