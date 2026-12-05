---
title: Calculadora de intervalos de confianza
desc: Calcula el intervalo de confianza al 95 % de una media, una proporción, un riesgo relativo o una odds ratio. Fórmulas, ejemplos resueltos paso a paso y cómo interpretar (y cómo no) el resultado.
img: calcul-calculadora-de-intervalos-d
img_alt: Distribución normal con la regla 68-95-99,7
img_pie: Un intervalo de confianza muestra la precisión de una estimación, no solo si es «significativa».
health: si
grupo: Herramientas
rel: conceptos-y-metodos/intervalos-de-confianza-y-valor-p, calculadoras/calculadora-de-tabla-2-2, calculadoras/calculadora-de-tamano-muestral, conceptos-y-metodos/riesgo-relativo, conceptos-y-metodos/odds-ratio
---
**En resumen**

- **Para qué sirve:** Para expresar la **precisión** de una estimación (una prevalencia, una media, un riesgo relativo) con un rango de valores compatibles con los datos.
- **Qué datos necesitas:** Según el caso, el número de casos y el tamaño de la muestra, o la media y la desviación típica, o las cuatro casillas de una tabla 2×2.
- **Cómo leer el resultado:** Un intervalo estrecho indica una estimación precisa; uno ancho, mucha incertidumbre. Si el IC 95 % de un RR o una OR incluye el 1, los datos son compatibles con que no haya asociación.
- **Cuidado con:** El intervalo mide solo el **error aleatorio**. No corrige los [sesgos](../../conceptos-y-metodos/sesgos-en-epidemiologia/) ni la [confusión](../../conceptos-y-metodos/confusion-y-modificacion-del-efecto/).

## Para qué sirve

Cualquier cifra calculada en una muestra (el 15 % de prevalencia de una encuesta, el RR de 3 de un [estudio de cohortes](../../conceptos-y-metodos/estudios-de-cohortes/)) habría salido algo distinta con otra muestra. El **intervalo de confianza (IC)** recoge esa variabilidad. Las guías de publicación como [STROBE](../../guias-y-recursos/strobe/) y [CONSORT](../../guias-y-recursos/consort/) piden dar siempre la estimación con su IC, no solo un valor p. La teoría está en [intervalos de confianza y valor p](../../conceptos-y-metodos/intervalos-de-confianza-y-valor-p/); aquí, el cálculo.

## Fórmulas

Para un IC 95 %, z = 1,96 (para el 90 %, 1,645; para el 99 %, 2,576).

| Qué estimas | Error estándar (EE) | IC |
|---|---|---|
| Media | EE = s / √n | media ± t · EE (con n grande, t ≈ 1,96) |
| Proporción (Wald) | EE = √[p(1 − p) / n] | p ± 1,96 · EE |
| Proporción (Wilson) | — | [p + z²/2n ± z · √(p(1 − p)/n + z²/4n²)] / (1 + z²/n) |
| Riesgo relativo | EE(ln RR) = √[1/a − 1/(a+b) + 1/c − 1/(c+d)] | exp(ln RR ± 1,96 · EE) |
| Odds ratio | EE(ln OR) = √(1/a + 1/b + 1/c + 1/d) | exp(ln OR ± 1,96 · EE) |

En la tabla 2×2, a y b son expuestos con y sin el evento, y c y d, no expuestos con y sin el evento (como en la [calculadora de tabla 2×2](../calculadora-de-tabla-2-2/)). El RR y la OR se calculan en **escala logarítmica** porque su distribución es asimétrica; por eso su IC no es simétrico alrededor de la estimación.

## Datos que necesitas

- **Media:** media, desviación típica (s) y tamaño de la muestra (n).
- **Proporción:** número de casos (x) y tamaño de la muestra (n).
- **RR u OR:** las cuatro casillas a, b, c y d.

## Ejemplos resueltos

**Ejemplo 1: prevalencia** (datos inventados). En una encuesta, 30 de 200 personas tienen hipertensión no diagnosticada.

1. p = 30/200 = 0,15.
2. EE = √(0,15 · 0,85 / 200) = √0,000638 = 0,0252.
3. IC 95 % (Wald) = 0,15 ± 1,96 · 0,0252 = 0,15 ± 0,049 → **10,1 % a 19,9 %**.
4. Con el método de Wilson: **10,7 % a 20,6 %**.

**Ejemplo 2: proporción pequeña.** 2 casos en 40 personas (5 %). Wald da −1,8 % a 11,8 %: un límite inferior **negativo**, imposible. Wilson da **1,4 % a 16,5 %**. Por eso, con proporciones cercanas a 0 o a 1 o con muestras pequeñas, la calculadora usa Wilson o un método exacto (Clopper-Pearson).

**Ejemplo 3: riesgo relativo** (cohorte inventada). De 100 expuestos, 30 enferman (a = 30, b = 70); de 150 no expuestos, 15 enferman (c = 15, d = 135).

1. Riesgo en expuestos = 30/100 = 0,30; en no expuestos = 15/150 = 0,10. **RR = 3,0**.
2. ln RR = ln 3 = 1,099.
3. EE = √(1/30 − 1/100 + 1/15 − 1/150) = √0,0833 = 0,289.
4. ln RR ± 1,96 · 0,289 = 1,099 ± 0,566 → 0,533 a 1,665.
5. Exponenciando: **IC 95 % 1,70 a 5,28**. No incluye el 1, aunque es ancho.

Con los mismos datos, la [odds ratio](../../conceptos-y-metodos/odds-ratio/) es (30 · 135)/(70 · 15) = 3,86, con IC 95 % 1,95 a 7,64: más alejada del 1 que el RR porque el evento no es raro.

## Cómo leer el resultado

| Resultado | Interpretación |
|---|---|
| IC estrecho | Estimación precisa (muestra grande) |
| IC ancho | Estimación imprecisa: hacen falta más datos |
| IC del RR o la OR que no incluye el 1 | Asociación estadísticamente significativa al nivel elegido |
| IC del RR o la OR que incluye el 1 | Los datos son compatibles tanto con ausencia de efecto como con efectos de cierta magnitud |
| IC de una diferencia que incluye el 0 | Lo mismo para diferencias de medias o de riesgos |

Mira siempre **los dos extremos**. Un RR de 1,05 con IC 1,01 a 1,09 es «significativo» pero clínicamente pequeño; un RR de 2,0 con IC 0,9 a 4,5 no es significativo, pero no descarta un efecto importante. La [diferencia de riesgos y el NNT](../calculadora-de-nnt/) completan la lectura en escala absoluta.

**Cuidado con la interpretación**: un IC 95 % **no** significa que haya un 95 % de probabilidad de que el valor verdadero esté dentro de *este* intervalo concreto. Significa que, si se repitiera el estudio muchas veces, el 95 % de los intervalos calculados así contendría el valor verdadero. Y que dos intervalos se solapen no prueba que no haya diferencia entre los grupos.

## Limitaciones

- **Solo error aleatorio**: un estudio grande y sesgado da un intervalo estrecho alrededor de un valor equivocado. Ver [validez interna y externa](../../conceptos-y-metodos/validez-interna-y-externa/).
- **Aproximaciones**: las fórmulas normales fallan con muestras pequeñas o con casillas con cero; entonces se usan métodos exactos o se suma 0,5 a cada casilla, con cautela.
- **El tamaño muestral se decide antes**: si quieres un intervalo de una anchura concreta, usa la [calculadora de tamaño muestral](../calculadora-de-tamano-muestral/).

## Fuentes

1. Altman DG, Machin D, Bryant TN, Gardner MJ, eds. *Statistics with Confidence*. 2.ª ed. BMJ Books; 2000.
2. Newcombe RG. Two-sided confidence intervals for the single proportion: comparison of seven methods. *Stat Med*. 1998;17(8):857-872.
3. Brown LD, Cai TT, DasGupta A. Interval estimation for a binomial proportion. *Stat Sci*. 2001;16(2):101-133.
4. Greenland S, Senn SJ, Rothman KJ, et al. Statistical tests, P values, confidence intervals, and power: a guide to misinterpretations. *Eur J Epidemiol*. 2016;31(4):337-350.
5. Celentano DD, Szklo M. *Gordis Epidemiology*. 7.ª ed. Elsevier; 2024.
6. Higgins JPT, Thomas J, Chandler J, et al., eds. [*Cochrane Handbook for Systematic Reviews of Interventions*, versión 6.5](https://training.cochrane.org/handbook). Cochrane; 2024.
