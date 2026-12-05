---
title: Intervalos de confianza y valor p
desc: Qué dicen de verdad un intervalo de confianza del 95 % y un valor p, cómo se calculan para una proporción y un riesgo relativo, por qué «no significativo» no es «sin efecto» y los malentendidos más extendidos en artículos y titulares.
img: concep-intervalos-de-confianza-y-v
img_alt: Ilustración de intervalos de confianza del 95 % en muestreos repetidos
img_pie: Cada intervalo de confianza muestra el rango de valores compatibles con los datos alrededor de una estimación.
health: si
grupo: Medir la asociación
rel: calculadoras/calculadora-de-intervalos-de-confianza, conceptos-y-metodos/riesgo-relativo, conceptos-y-metodos/sesgos-en-epidemiologia, calculadoras/calculadora-de-tamano-muestral, preguntas-frecuentes/por-que-un-estudio-dice-una-cosa-y-otro-la-contraria, conceptos-y-metodos/revisiones-sistematicas-y-metaanalisis
---
**En resumen**

- **Qué mide:** El **intervalo de confianza (IC)** expresa la **precisión** de una estimación (una prevalencia, un riesgo relativo): el rango de valores compatibles con los datos. El **valor p** mide cuán incompatibles son los datos con una hipótesis concreta, casi siempre la de «ningún efecto».
- **Cómo se calcula:** Para una proporción, IC 95 % = p ± 1,96 × √[p(1 − p)/n]. Para un riesgo relativo, se calcula en escala logarítmica: exp[ln RR ± 1,96 × EE]. El valor p sale del estadístico de contraste (por ejemplo, z = estimación / error estándar).
- **Cómo se interpreta:** Un RR de 2,0 (IC 95 %: 1,1 a 3,7) indica un riesgo probablemente aumentado, con una magnitud incierta, entre poco más del 10 % y casi el cuádruple. Un p = 0,03 indica que datos tan extremos serían poco frecuentes si no hubiera efecto (y todo lo demás fuera correcto).
- **Errores frecuentes:** Creer que p es la probabilidad de que la hipótesis nula sea cierta, que «no significativo» demuestra ausencia de efecto, que significación estadística equivale a importancia clínica y que el IC protege frente a sesgos.

## Por qué hacen falta

Todo estudio epidemiológico trabaja con una **muestra** y no con la población entera. Si repitiéramos el estudio con otra muestra, obtendríamos un resultado algo distinto solo por azar: es el **error aleatorio**. El intervalo de confianza y el valor p cuantifican ese error aleatorio, y **solo ese**. No dicen nada de los errores sistemáticos ([sesgos](../sesgos-en-epidemiologia/)) ni de la [confusión](../confusion-y-modificacion-del-efecto/), que con frecuencia pesan más.

## El intervalo de confianza

### Definición correcta

Un IC del 95 % es un intervalo calculado con un método que, si se repitiera el estudio muchas veces en las mismas condiciones, **contendría el valor verdadero en el 95 % de las repeticiones**. En la práctica se lee como el **rango de valores razonablemente compatibles con los datos**, dado el modelo. Lo que no es: la probabilidad del 95 % de que el valor verdadero esté en *este* intervalo concreto (esa lectura corresponde a los intervalos de credibilidad bayesianos).

### Fórmulas

| Estimación | Error estándar (EE) | IC 95 % |
|---|---|---|
| Proporción p (n sujetos) | √[p(1 − p)/n] | p ± 1,96 × EE |
| Media (desviación típica s) | s / √n | media ± 1,96 × EE |
| Diferencia de riesgos | √[p1(1 − p1)/n1 + p2(1 − p2)/n2] | RA ± 1,96 × EE |
| Riesgo relativo (tabla 2×2) | EE(ln RR) = √[1/a − 1/(a+b) + 1/c − 1/(c+d)] | exp(ln RR ± 1,96 × EE) |
| [Odds ratio](../odds-ratio/) | EE(ln OR) = √(1/a + 1/b + 1/c + 1/d) | exp(ln OR ± 1,96 × EE) |

El 1,96 corresponde al 95 %; para un 90 % se usa 1,645 y para un 99 %, 2,576. Con muestras pequeñas o proporciones extremas se usan métodos exactos o el de Wilson. La [calculadora de intervalos de confianza](../../calculadoras/calculadora-de-intervalos-de-confianza/) aplica estas fórmulas.

### Ejemplo resuelto 1: una prevalencia

**Ejemplo (datos inventados).** En una encuesta, 120 de 400 adultos tienen sobrepeso.

1. p = 120 / 400 = **0,30** (30 %).
2. EE = √(0,30 × 0,70 / 400) = √0,000525 = **0,0229**.
3. 1,96 × 0,0229 = **0,045**.
4. IC 95 % = 0,30 ± 0,045 → **25,5 % a 34,5 %**.

Con 1.600 personas y la misma proporción, el EE se reduce a la mitad (0,0115) y el IC sería 27,8 % a 32,2 %: **cuadruplicar la muestra estrecha el intervalo a la mitad**. Por eso el [tamaño muestral](../../calculadoras/calculadora-de-tamano-muestral/) se calcula antes de empezar.

### Ejemplo resuelto 2: un riesgo relativo

**Ejemplo (datos inventados).** En una cohorte, enferman 30 de 1.000 expuestos y 15 de 1.000 no expuestos.

1. [RR](../riesgo-relativo/) = (30/1.000) / (15/1.000) = **2,0**; ln 2,0 = 0,693.
2. EE(ln RR) = √(1/30 − 1/1.000 + 1/15 − 1/1.000) = √(0,0333 − 0,001 + 0,0667 − 0,001) = √0,098 = **0,313**.
3. 1,96 × 0,313 = 0,614 → límites en escala log: 0,693 − 0,614 = 0,080 y 0,693 + 0,614 = 1,307.
4. Volviendo a la escala original: exp(0,080) = **1,08** y exp(1,307) = **3,69**.
5. Resultado: **RR = 2,0 (IC 95 %: 1,08 a 3,69)**. El intervalo no es simétrico alrededor de 2: es normal en medidas de razón.

## El valor p

### Definición correcta

El valor p es la **probabilidad de obtener un resultado al menos tan extremo como el observado si la hipótesis nula fuera cierta** (por ejemplo, RR = 1) **y todos los supuestos del modelo se cumplieran** (sin sesgos, sin selección de análisis, modelo correcto).

En el ejemplo anterior: z = ln RR / EE = 0,693 / 0,313 = 2,21, que corresponde a un **p bilateral ≈ 0,027**. Si el factor no tuviera ningún efecto, veríamos una asociación así de fuerte o más en un 2,7 % de los estudios similares.

### Del umbral de 0,05 a hoy

Ronald Fisher popularizó en los años veinte el 0,05 como referencia orientativa; Jerzy Neyman y Egon Pearson formalizaron después el contraste de hipótesis con errores de tipo I (α, falso positivo) y tipo II (β, falso negativo; la potencia es 1 − β). La mezcla de ambos enfoques produjo la costumbre de dividir los resultados en «significativos» y «no significativos». La American Statistical Association (2016) advirtió de que el valor p no mide el tamaño del efecto ni la importancia de un resultado, y que las conclusiones no deben basarse solo en si cruza un umbral. En 2019, más de 800 investigadores firmaron en *Nature* un llamamiento a abandonar la dicotomía de la «significación estadística». Otros propusieron bajar el umbral a 0,005 para afirmar descubrimientos nuevos (Benjamin y cols., 2018). En epidemiología, la recomendación general es **dar la estimación con su intervalo de confianza** y usar el valor p, si se usa, como dato continuo.

## Cómo se interpretan juntos

| Resultado | Lectura |
|---|---|
| RR 2,0 (IC 95 %: 1,08-3,69); p = 0,03 | Asociación compatible con un efecto pequeño o grande; datos poco compatibles con RR = 1 |
| RR 1,05 (IC 95 %: 1,01-1,09); p = 0,01 | Estadísticamente significativo, pero efecto pequeño: ¿importa clínicamente? (típico de muestras enormes) |
| RR 1,8 (IC 95 %: 0,9-3,6); p = 0,10 | **No concluyente**: compatible con ningún efecto y con casi el cuádruple de riesgo; falta precisión |
| RR 1,0 (IC 95 %: 0,95-1,05) | Evidencia de que no hay un efecto relevante: el intervalo es estrecho alrededor de 1 |

Relación entre ambos: si el IC 95 % de una razón **no incluye el 1** (o el de una diferencia no incluye el 0), el p bilateral es menor de 0,05, y viceversa.

**Cuidado con la interpretación**

«No significativo» **no significa** «no hay efecto». Como resumieron Altman y Bland en el *BMJ* (1995), la ausencia de evidencia no es evidencia de ausencia. Un estudio pequeño con RR 1,8 y p = 0,10 no demuestra que la exposición sea inocua: solo indica que no tiene precisión suficiente. Al revés, un p muy pequeño en una muestra de millones puede acompañar a un efecto trivial o a un sesgo.

## Errores frecuentes (también en prensa)

Greenland y cols. (2016) recopilaron 25 malentendidos frecuentes. Los más habituales:

1. **«p = 0,03 significa que hay un 3 % de probabilidad de que el resultado sea por azar»** o de que la hipótesis nula sea cierta. Falso: p se calcula suponiendo que la nula es cierta.
2. **«p = 0,05 significa un 95 % de probabilidad de que el efecto sea real».** Falso.
3. **Comparar significaciones:** que un estudio dé p = 0,04 y otro p = 0,20 no significa que se contradigan; sus intervalos pueden solaparse casi por completo (ver [por qué un estudio dice una cosa y otro la contraria](../../preguntas-frecuentes/por-que-un-estudio-dice-una-cosa-y-otro-la-contraria/)).
4. **Comparaciones múltiples y *p-hacking*:** con 20 análisis independientes sin efecto real, se espera de media un p < 0,05 por azar. Hay que preespecificar el análisis principal.
5. **Creer que el IC refleja toda la incertidumbre:** no incluye el sesgo de selección, el de información ni la confusión (ver [validez interna y externa](../validez-interna-y-externa/)).
6. **Confundir significación con causalidad:** un p pequeño en un estudio observacional no convierte la [correlación en causalidad](../correlacion-no-es-causalidad/).

## Relación con otras medidas y diseños

- En los [metaanálisis](../revisiones-sistematicas-y-metaanalisis/), el diagrama de bosque (*forest plot*) muestra cada estudio con su IC; la combinación produce un intervalo más estrecho.
- El sistema [GRADE](../piramide-de-la-evidencia-y-grade/) baja la certeza de la evidencia por **imprecisión** cuando el IC es amplio o incluye a la vez beneficio y daño importantes.
- El intervalo del [NNT](../numero-necesario-a-tratar/) se obtiene invirtiendo el de la diferencia de riesgos.
- La declaración **CONSORT 2025** pide dar, para cada desenlace, el tamaño del efecto estimado y su precisión (por ejemplo, el IC 95 %) en los [ensayos clínicos](../ensayos-clinicos-aleatorizados/).

## Preguntas de examen típicas

**1. Un estudio obtiene OR = 1,6 (IC 95 %: 0,8 a 3,2). ¿Es significativo con α = 0,05?**
No: el intervalo incluye el 1. El resultado no es concluyente; no demuestra ausencia de asociación.

**2. ¿Qué ocurre con la amplitud del IC si se multiplica por 4 el tamaño muestral?**
Se reduce aproximadamente a la mitad, porque el error estándar es proporcional a 1/√n.

**3. ¿Qué es el error de tipo II?**
No rechazar la hipótesis nula cuando es falsa (falso negativo). Su probabilidad es β; la potencia (1 − β) suele fijarse en el 80 % o el 90 % al calcular el tamaño muestral.

## Fuentes

1. Greenland S, Senn SJ, Rothman KJ, et al. Statistical tests, P values, confidence intervals, and power: a guide to misinterpretations. *Eur J Epidemiol*. 2016;31(4):337-350.
2. Wasserstein RL, Lazar NA. The ASA statement on p-values: context, process, and purpose. *Am Stat*. 2016;70(2):129-133.
3. Amrhein V, Greenland S, McShane B. Scientists rise up against statistical significance. *Nature*. 2019;567(7748):305-307.
4. Benjamin DJ, Berger JO, Johannesson M, et al. Redefine statistical significance. *Nat Hum Behav*. 2018;2(1):6-10.
5. Altman DG, Bland JM. Absence of evidence is not evidence of absence. *BMJ*. 1995;311(7003):485.
6. Hopewell S, Chan AW, Collins GS, et al. CONSORT 2025 statement: updated guideline for reporting randomised trials. *BMJ*. 2025;389:e081123.
7. Celentano DD, Szklo M, Farag YMK. *Gordis Epidemiology*. 7.ª ed. Filadelfia: Elsevier; 2024.
8. Hernán MA, Robins JM. *Causal Inference: What If*. Boca Raton: Chapman & Hall/CRC; 2025 (versión en línea revisada, 2024).
9. Rothman KJ, Greenland S, Lash TL, VanderWeele TJ, Haneuse S. *Modern Epidemiology*. 4.ª ed. Filadelfia: Wolters Kluwer; 2021.
