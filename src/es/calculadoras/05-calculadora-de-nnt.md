---
title: Calculadora de NNT
desc: Calcula el número necesario a tratar (NNT) y el número necesario para dañar (NNH) a partir de los riesgos de dos grupos, con la reducción absoluta y relativa del riesgo y su intervalo de confianza. Fórmulas, ejemplo resuelto y trampas.
img: calcul-calculadora-de-nnt
img_alt: Pastillas de placebo y de medicamento en un plato
img_pie: El NNT traduce el efecto de un tratamiento o una vacuna a personas concretas.
health: si
grupo: Herramientas
rel: conceptos-y-metodos/numero-necesario-a-tratar, conceptos-y-metodos/riesgo-relativo, conceptos-y-metodos/ensayos-clinicos-aleatorizados, calculadoras/calculadora-de-tabla-2-2, preguntas-frecuentes/que-significa-que-un-riesgo-se-duplique
---
**En resumen**

- **Para qué sirve:** Traduce el resultado de un ensayo o de un programa preventivo a una cifra intuitiva: cuántas personas hay que tratar, vacunar o cribar durante un tiempo para evitar **un** evento.
- **Qué datos necesitas:** El riesgo del desenlace en el grupo de control y en el grupo tratado (o los recuentos de cada grupo) y el tiempo de seguimiento.
- **Cómo leer el resultado:** Cuanto más bajo el NNT, mayor beneficio absoluto. Siempre va unido a un **periodo**, una **población** y un **desenlace**.
- **Cuidado con:** Comparar NNT de estudios con riesgos basales o seguimientos distintos; y olvidar el NNH de los efectos adversos.

## Para qué sirve

Decir que un fármaco «reduce el riesgo un 25 %» suena igual de bien en una persona con riesgo alto que en una con riesgo bajísimo. El [número necesario a tratar](../../conceptos-y-metodos/numero-necesario-a-tratar/) obliga a mirar el **beneficio absoluto**, que es lo que de verdad cambia la vida de la gente. Es la aplicación directa de una idea central de esta web: **un riesgo relativo sin el riesgo absoluto no informa**. Sirve para tratamientos, para vacunas (número necesario a vacunar) y para cribados (número necesario a cribar).

## Fórmulas

| Medida | Fórmula |
|---|---|
| Riesgo en el grupo control (RC) | eventos control / total control |
| Riesgo en el grupo tratado (RT) | eventos tratados / total tratados |
| Reducción absoluta del riesgo (RAR) | RC − RT |
| [Riesgo relativo](../../conceptos-y-metodos/riesgo-relativo/) (RR) | RT / RC |
| Reducción relativa del riesgo (RRR) | (RC − RT) / RC = 1 − RR |
| **NNT** | 1 / RAR (redondeado hacia arriba) |
| Aumento absoluto del riesgo de un efecto adverso (AAR) | RT adverso − RC adverso |
| **NNH** (número necesario para dañar) | 1 / AAR |
| NNT a partir del RR y del riesgo basal | 1 / [RC × (1 − RR)] |

IC 95 % de la RAR = RAR ± 1,96 × raíz de [RC(1 − RC)/nC + RT(1 − RT)/nT]. El IC del NNT se obtiene invirtiendo los dos límites de la RAR (método de Altman).

## Qué datos necesitas

- El **número de eventos y de participantes** de cada grupo, o directamente sus riesgos.
- El **tiempo de seguimiento** en el que se midieron (un NNT a 1 año no equivale a uno a 5 años).
- Si quieres aplicar un ensayo a tu población, el **riesgo basal** de esa población: el RR suele ser bastante estable, pero el NNT cambia con el riesgo basal.

## Ejemplo resuelto

**Ejemplo (datos inventados).** Un ensayo aleatoriza a 4.000 personas: 2.000 reciben un fármaco preventivo y 2.000 placebo durante 5 años. Sufren un ictus 200 personas en el grupo placebo (10 %) y 150 en el grupo tratado (7,5 %).

1. RC = 200 / 2.000 = 0,100. RT = 150 / 2.000 = 0,075.
2. RR = 0,075 / 0,100 = 0,75 → **RRR = 25 %**.
3. **RAR = 0,100 − 0,075 = 0,025** (2,5 puntos porcentuales).
4. **NNT = 1 / 0,025 = 40**: hay que tratar a 40 personas durante 5 años para evitar un ictus.
5. Error estándar de la RAR = raíz de (0,1 × 0,9 / 2.000 + 0,075 × 0,925 / 2.000) = 0,0089. IC 95 % de la RAR: 0,025 ± 0,0175 = 0,0075 a 0,0425. **IC 95 % del NNT: 24 a 134.**
6. El fármaco causa una hemorragia digestiva en el 3 % de los tratados frente al 1 % con placebo: AAR = 0,02 → **NNH = 50**.

Por cada 50 personas tratadas 5 años se evitan unos 1,25 ictus y se provoca 1 hemorragia: la decisión depende de la gravedad de cada desenlace y de las preferencias de cada persona.

**El mismo fármaco en otra población (ejemplo).** Si el riesgo basal a 5 años es del 1 % y el RR sigue siendo 0,75: RAR = 0,01 × 0,25 = 0,0025 → **NNT = 400**. Con el mismo NNH de 50, en esa población el daño supera al beneficio.

## Cómo leer el resultado

| NNT | Lectura orientativa |
|---|---|
| 1 | Todos los tratados se benefician (casi nunca ocurre) |
| 2-10 | Beneficio absoluto grande (p. ej., tratamientos de infecciones agudas) |
| 10-100 | Habitual en prevención secundaria |
| Cientos o miles | Habitual en prevención primaria y vacunas de enfermedades poco frecuentes |

Un NNT alto no significa que una intervención sea inútil: en prevención poblacional, un pequeño beneficio individual aplicado a millones de personas evita muchos casos. Es la [paradoja de la prevención de Rose](../../prevencion-y-salud-publica/paradoja-de-la-prevencion-de-rose/).

**Cuidado con la interpretación.** Si el IC de la RAR incluye el 0, el IC del NNT va de un NNT de beneficio a un NNH pasando por el infinito; muchas publicaciones lo ocultan informando solo la cifra puntual. Y el NNT de un ensayo corto no se puede extrapolar sin más a otro plazo.

## Limitaciones

- Depende del **riesgo basal**, del **tiempo** y del **desenlace**: no es una propiedad fija del fármaco.
- Debe salir de un [ensayo clínico aleatorizado](../../conceptos-y-metodos/ensayos-clinicos-aleatorizados/) o de un [metaanálisis](../../conceptos-y-metodos/revisiones-sistematicas-y-metaanalisis/) de calidad; con datos observacionales la [confusión](../../conceptos-y-metodos/confusion-y-modificacion-del-efecto/) puede inventar un beneficio.
- Combinar NNT de varios estudios directamente es incorrecto; se combinan las diferencias de riesgos o los RR y luego se calcula el NNT.
- Para datos de supervivencia con seguimientos variables hacen falta métodos específicos ([hazard ratio](../../conceptos-y-metodos/hazard-ratio-y-analisis-de-supervivencia/)).

Si tienes los cuatro recuentos, la [calculadora de tabla 2×2](../calculadora-de-tabla-2-2/) da a la vez RR, OR y NNT. La traducción de riesgos relativos que se leen en prensa se explica en [¿qué significa que un riesgo se duplique?](../../preguntas-frecuentes/que-significa-que-un-riesgo-se-duplique/), y la eficacia de las vacunas en [eficacia y efectividad vacunal](../../vacunas/eficacia-y-efectividad-vacunal/).

## Fuentes

1. Laupacis A, Sackett DL, Roberts RS. An assessment of clinically useful measures of the consequences of treatment. *N Engl J Med*. 1988;318(26):1728-1733.
2. Cook RJ, Sackett DL. The number needed to treat: a clinically useful measure of treatment effect. *BMJ*. 1995;310(6977):452-454.
3. Altman DG. Confidence intervals for the number needed to treat. *BMJ*. 1998;317(7168):1309-1312.
4. Higgins JPT, Thomas J, Chandler J, et al. (eds.). *Cochrane Handbook for Systematic Reviews of Interventions*. Versión 6.5. Cochrane; 2024. Capítulo 15.
5. Hopewell S, Chan AW, Collins GS, et al. CONSORT 2025 statement: updated guideline for reporting randomised trials. *BMJ*. 2025;389:e081123.
6. Celentano DD, Szklo M, Farag YMK. *Gordis Epidemiology*. 7.ª ed. Filadelfia: Elsevier; 2024.
