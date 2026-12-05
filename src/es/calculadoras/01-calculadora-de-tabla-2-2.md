---
title: Calculadora de tabla 2×2
desc: Introduce los cuatro números de una tabla de contingencia y obtén riesgo relativo, odds ratio, diferencia de riesgos, NNT, fracción atribuible y chi cuadrado, con sus intervalos de confianza. Fórmulas, ejemplo resuelto y cuándo usar cada medida.
img: calcul-calculadora-de-tabla-2-2
img_alt: Calculadora científica
img_pie: La tabla 2×2 cruza la exposición con el desenlace y es la base de casi todas las medidas de asociación.
health: si
grupo: Herramientas
rel: conceptos-y-metodos/riesgo-relativo, conceptos-y-metodos/odds-ratio, conceptos-y-metodos/riesgo-atribuible-y-fraccion-atribuible, conceptos-y-metodos/intervalos-de-confianza-y-valor-p, calculadoras/calculadora-de-nnt, conceptos-y-metodos/estudios-de-cohortes
---
**En resumen**

- **Para qué sirve:** Calcula de una vez las medidas de asociación entre una exposición (fumar, una vacuna, un alimento) y un desenlace (enfermar, morir) a partir de una tabla de cuatro casillas.
- **Qué datos necesitas:** Los recuentos a, b, c y d: expuestos con y sin el desenlace, y no expuestos con y sin el desenlace.
- **Cómo leer el resultado:** RR u OR de 1 significa ausencia de asociación; por encima de 1, la exposición se asocia a más riesgo; por debajo, a menos. Mira siempre el **intervalo de confianza** y el **riesgo absoluto**.
- **Cuidado con:** En un estudio de casos y controles solo es válida la odds ratio; y una asociación no prueba causalidad.

## Para qué sirve

La tabla 2×2 es la herramienta más usada de la epidemiología. Con ella se analiza un [estudio de cohortes](../../conceptos-y-metodos/estudios-de-cohortes/), un [ensayo clínico](../../conceptos-y-metodos/ensayos-clinicos-aleatorizados/), un [estudio de casos y controles](../../conceptos-y-metodos/estudios-de-casos-y-controles/) o la encuesta de un brote alimentario en una boda (la tabla de tasas de ataque de la [investigación de un brote](../../vigilancia-y-control/investigacion-de-un-brote-paso-a-paso/)).

## Cómo se organiza la tabla

| | Con desenlace | Sin desenlace | Total |
|---|---|---|---|
| **Expuestos** | a | b | a + b |
| **No expuestos** | c | d | c + d |
| **Total** | a + c | b + d | N |

Convención: **exposición en filas, desenlace en columnas**, y los expuestos arriba. Si inviertes filas o columnas, el RR y la OR se invierten (salen 1/RR y 1/OR).

## Fórmulas

| Medida | Fórmula | Diseño en el que vale |
|---|---|---|
| Riesgo en expuestos (Re) | a / (a + b) | Cohortes, ensayos, brotes |
| Riesgo en no expuestos (Rne) | c / (c + d) | Cohortes, ensayos, brotes |
| [Riesgo relativo](../../conceptos-y-metodos/riesgo-relativo/) (RR) | Re / Rne | Cohortes, ensayos |
| Diferencia de riesgos (DR) | Re − Rne | Cohortes, ensayos |
| [NNT o NNH](../calculadora-de-nnt/) | 1 / \|DR\| | Cohortes, ensayos |
| [Odds ratio](../../conceptos-y-metodos/odds-ratio/) (OR) | (a × d) / (b × c) | Todos, también casos y controles |
| [Fracción atribuible](../../conceptos-y-metodos/riesgo-atribuible-y-fraccion-atribuible/) en expuestos | (RR − 1) / RR | Si la asociación es causal |
| Chi cuadrado | N × (ad − bc)² / [(a+b)(c+d)(a+c)(b+d)] | Contraste de independencia |

Los intervalos de confianza al 95 % se calculan en escala logarítmica:

- Error estándar de ln(RR) = raíz de [1/a − 1/(a+b) + 1/c − 1/(c+d)]
- Error estándar de ln(OR) = raíz de (1/a + 1/b + 1/c + 1/d)
- IC 95 % = exp[ln(medida) ± 1,96 × error estándar]

Si una casilla vale 0, muchas calculadoras suman 0,5 a cada casilla (corrección de Haldane); conviene decirlo al informar.

## Qué datos necesitas

Solo cuatro **recuentos de personas** (no porcentajes ni tasas). Si el seguimiento fue distinto en cada persona y tienes personas-año, lo adecuado es una razón de tasas de [incidencia](../../conceptos-y-metodos/incidencia-y-prevalencia/), no esta tabla.

## Ejemplo resuelto

**Ejemplo (datos inventados).** Una cohorte de 2.000 trabajadores: 1.000 expuestos a un disolvente y 1.000 no expuestos. En cinco años desarrollan una enfermedad hepática 30 expuestos y 10 no expuestos.

| | Enferman | No enferman | Total |
|---|---|---|---|
| Expuestos | 30 | 970 | 1.000 |
| No expuestos | 10 | 990 | 1.000 |

1. Re = 30 / 1.000 = 0,030 (3 %). Rne = 10 / 1.000 = 0,010 (1 %).
2. **RR = 0,030 / 0,010 = 3,0.** Error estándar de ln(RR) = raíz de (1/30 − 1/1.000 + 1/10 − 1/1.000) = 0,362. IC 95 %: exp(1,099 ± 0,710) = **1,47 a 6,10**.
3. **DR = 0,030 − 0,010 = 0,020** (2 puntos porcentuales en cinco años). **NNH = 1 / 0,020 = 50**: por cada 50 trabajadores expuestos durante cinco años aparece un caso más.
4. **OR = (30 × 990) / (970 × 10) = 3,06** (IC 95 % 1,49 a 6,30). Se parece al RR porque la enfermedad es poco frecuente.
5. Fracción atribuible en expuestos = (3 − 1) / 3 = **67 %**: si la relación es causal, dos de cada tres casos entre los expuestos se deben al disolvente.
6. Chi cuadrado = 10,2 (1 grado de libertad), p ≈ 0,001.

## Cómo leer el resultado

| Resultado | Lectura |
|---|---|
| RR u OR = 1 | No hay asociación |
| RR u OR > 1 | La exposición se asocia a más desenlace (factor de riesgo) |
| RR u OR < 1 | Se asocia a menos desenlace (factor protector) |
| [IC 95 %](../../conceptos-y-metodos/intervalos-de-confianza-y-valor-p/) que incluye el 1 | Los datos son compatibles con no tener efecto |
| IC 95 % ancho | Hay mucha imprecisión: pocos eventos |

**Cuidado con la interpretación.** Un RR de 3 con un riesgo basal del 0,01 % supone 2 casos extra por cada 10.000 personas; con un riesgo basal del 10 %, son 2.000. Por eso la web insiste: **un riesgo relativo sin el riesgo absoluto no informa**. Informa siempre las dos cosas, como pide la guía CONSORT 2025 para los ensayos.

## Limitaciones

- **Diseño:** en un estudio de casos y controles el investigador fija cuántos casos y controles entran, así que los «riesgos» de las filas no existen y solo la OR es válida.
- **OR frente a RR:** cuando el desenlace es frecuente (más del 10 %), la OR exagera el RR y no deben confundirse.
- **Confusión:** la tabla cruda no ajusta por edad, sexo ni otros factores; una tercera variable puede crear o borrar la asociación (ver [confusión y modificación del efecto](../../conceptos-y-metodos/confusion-y-modificacion-del-efecto/)). Para ajustar: Mantel-Haenszel o regresión.
- **Sesgos:** ninguna fórmula corrige un sesgo de selección o de información ([sesgos en epidemiología](../../conceptos-y-metodos/sesgos-en-epidemiologia/)).
- **Causalidad:** que el IC no incluya el 1 no prueba que la exposición cause el desenlace: [correlación no es causalidad](../../conceptos-y-metodos/correlacion-no-es-causalidad/), y para juzgarlo se usan los [criterios de Bradford Hill](../../conceptos-y-metodos/causalidad-y-criterios-de-bradford-hill/).
- **Muestras pequeñas:** con casillas esperadas menores de 5, usa la prueba exacta de Fisher en lugar del chi cuadrado.

## Fuentes

1. Celentano DD, Szklo M, Farag YMK. *Gordis Epidemiology*. 7.ª ed. Filadelfia: Elsevier; 2024.
2. Hopewell S, Chan AW, Collins GS, et al. CONSORT 2025 statement: updated guideline for reporting randomised trials. *BMJ*. 2025;389:e081123.
3. Hernán MA, Robins JM. *Causal Inference: What If*. Boca Raton: Chapman & Hall/CRC; 2020 (revisión en línea de 2024).
4. Rothman KJ, Greenland S, Lash TL, VanderWeele TJ, Haneuse S. *Modern Epidemiology*. 4.ª ed. Filadelfia: Wolters Kluwer; 2021.
5. Centers for Disease Control and Prevention. *Principles of Epidemiology in Public Health Practice*. 3.ª ed. Atlanta: CDC; 2012. Lección 3: medidas de riesgo.
