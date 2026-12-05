---
title: Calculadora de sensibilidad, especificidad y valores predictivos
desc: Calcula sensibilidad, especificidad, valores predictivos positivo y negativo, cocientes de probabilidad y exactitud de una prueba, y comprueba cómo cambia el valor predictivo con la prevalencia. Fórmulas, ejemplo resuelto y trampas.
img: calcul-calculadora-de-sensibilidad
img_alt: Prueba de diagnóstico rápido de malaria
img_pie: El mismo test puede ser muy útil en una consulta especializada y engañoso en un cribado poblacional.
health: si
grupo: Herramientas
rel: conceptos-y-metodos/sensibilidad-y-especificidad, conceptos-y-metodos/valores-predictivos-y-teorema-de-bayes, conceptos-y-metodos/criterios-de-un-buen-cribado, conceptos-y-metodos/sobrediagnostico, preguntas-frecuentes/un-positivo-en-un-cribado-significa-que-tengo-la-enfermedad
---
**En resumen**

- **Para qué sirve:** Mide lo bien que una prueba distingue a quien tiene una enfermedad de quien no, y calcula la probabilidad de estar enfermo tras un resultado positivo o negativo.
- **Qué datos necesitas:** Los cuatro recuentos de un estudio de validación (verdaderos y falsos positivos y negativos) o bien la sensibilidad, la especificidad y la prevalencia.
- **Cómo leer el resultado:** Sensibilidad y especificidad son propiedades de la prueba; los valores predictivos dependen además de la prevalencia en tu población.
- **Cuidado con:** **Una prueba positiva en una población de baja prevalencia es a menudo un falso positivo.**

## Para qué sirve

Antes de usar una prueba (un test rápido de antígenos, una mamografía, una prueba de sangre oculta en heces) hay que saber **cuánto acierta**. La calculadora resume un estudio de exactitud diagnóstica y, sobre todo, permite responder a la pregunta que importa a la persona: **«me ha salido positivo, ¿qué probabilidad tengo de estar enferma?»**. Es la base de los [criterios de un buen cribado](../../conceptos-y-metodos/criterios-de-un-buen-cribado/).

## Fórmulas

| | Enfermos | Sanos |
|---|---|---|
| **Prueba positiva** | VP (verdaderos positivos) | FP (falsos positivos) |
| **Prueba negativa** | FN (falsos negativos) | VN (verdaderos negativos) |

| Medida | Fórmula | Qué responde |
|---|---|---|
| [Sensibilidad](../../conceptos-y-metodos/sensibilidad-y-especificidad/) | VP / (VP + FN) | De los enfermos, ¿cuántos detecta? |
| Especificidad | VN / (VN + FP) | De los sanos, ¿cuántos descarta? |
| [Valor predictivo positivo](../../conceptos-y-metodos/valores-predictivos-y-teorema-de-bayes/) (VPP) | VP / (VP + FP) | Si sale positivo, ¿probabilidad de enfermedad? |
| Valor predictivo negativo (VPN) | VN / (VN + FN) | Si sale negativo, ¿probabilidad de estar sano? |
| Cociente de probabilidad positivo (CP+) | Sensibilidad / (1 − especificidad) | Cuánto aumenta un positivo las odds de enfermedad |
| Cociente de probabilidad negativo (CP−) | (1 − sensibilidad) / especificidad | Cuánto las reduce un negativo |
| Exactitud | (VP + VN) / total | Proporción de aciertos (engañosa) |
| Índice de Youden | Sensibilidad + especificidad − 1 | Resumen de 0 a 1 |

Si partes de sensibilidad (S), especificidad (E) y prevalencia (P):

- VPP = S × P / [S × P + (1 − E) × (1 − P)]
- VPN = E × (1 − P) / [E × (1 − P) + (1 − S) × P]

Es el **teorema de Bayes**. En forma de odds: odds posprueba = odds preprueba × CP.

## Qué datos necesitas

- O bien los **cuatro recuentos** de un estudio que comparó la prueba con un patrón de referencia en las mismas personas.
- O bien la **sensibilidad y la especificidad** publicadas (de ficha técnica, de una revisión Cochrane o de la OMS) y la **prevalencia** o probabilidad previa de tu población.

## Ejemplo resuelto

**Ejemplo (datos inventados).** Una prueba con sensibilidad del 90 % y especificidad del 95 % se aplica a 10.000 personas.

**Escenario A: cribado poblacional, prevalencia del 1 %.**

| | Enfermos (100) | Sanos (9.900) | Total |
|---|---|---|---|
| Positivo | 90 | 495 | 585 |
| Negativo | 10 | 9.405 | 9.415 |

1. VP = 0,90 × 100 = 90; FN = 10. VN = 0,95 × 9.900 = 9.405; FP = 495.
2. **VPP = 90 / 585 = 15,4 %**: de cada 100 positivos, solo unos 15 están enfermos.
3. **VPN = 9.405 / 9.415 = 99,9 %**.
4. CP+ = 0,90 / 0,05 = **18**; CP− = 0,10 / 0,95 = **0,11**.
5. Comprobación con odds: 1/99 × 18 = 0,18 → probabilidad 0,18 / 1,18 = 15,4 %.

**Escenario B: consulta con síntomas, prevalencia del 20 %.** Con la misma prueba: 1.800 VP, 400 FP, 200 FN y 7.600 VN. **VPP = 1.800 / 2.200 = 81,8 %**; VPN = 97,4 %.

La prueba no ha cambiado; ha cambiado la población.

## Cómo leer el resultado

| Cociente de probabilidad | Efecto sobre la probabilidad |
|---|---|
| CP+ > 10 o CP− < 0,1 | Grande: suele cambiar la decisión |
| CP+ 5-10 o CP− 0,1-0,2 | Moderado |
| CP+ 2-5 o CP− 0,2-0,5 | Pequeño |
| Cercano a 1 | La prueba apenas aporta |

- Una prueba **muy sensible**, si sale negativa, ayuda a descartar.
- Una prueba **muy específica**, si sale positiva, ayuda a confirmar.

**Cuidado con la interpretación.** Una exactitud del 95 % parece excelente, pero en el escenario A se consigue casi solo acertando con los sanos. Mira siempre el VPP en la prevalencia real. Es la razón por la que en los cribados un positivo exige confirmación, como se explica en [¿un positivo en un cribado significa que tengo la enfermedad?](../../preguntas-frecuentes/un-positivo-en-un-cribado-significa-que-tengo-la-enfermedad/), y por la que cribar poblaciones de muy bajo riesgo genera muchos falsos positivos y [sobrediagnóstico](../../conceptos-y-metodos/sobrediagnostico/).

## Limitaciones

- **Incertidumbre:** con 100 enfermos, una sensibilidad del 90 % tiene un IC 95 % aproximado de 83 % a 94 % (método de Wilson). Pide siempre los [intervalos de confianza](../../conceptos-y-metodos/intervalos-de-confianza-y-valor-p/).
- **Espectro:** una prueba validada en enfermos graves y sanos jóvenes rinde peor en la práctica real (sesgo de espectro); revisa la población del estudio con QUADAS-2 y STARD.
- **Patrón de referencia imperfecto:** si el patrón falla, todas las cifras se distorsionan (ver [sesgos en epidemiología](../../conceptos-y-metodos/sesgos-en-epidemiologia/)).
- **Umbral:** en pruebas cuantitativas, cambiar el punto de corte cambia sensibilidad y especificidad en direcciones opuestas.
- **Pruebas en serie:** aplicar dos pruebas seguidas no es independiente y la fórmula simple puede sobrestimar el VPP final.

En la práctica, el cribado del [cáncer de mama](../../prevencion-y-salud-publica/cribado-de-cancer-de-mama/) o del [cáncer colorrectal](../../prevencion-y-salud-publica/cribado-de-cancer-colorrectal/) ilustra bien estos números. Para el análisis de un estudio clásico de exposición y enfermedad, usa la [calculadora de tabla 2×2](../calculadora-de-tabla-2-2/).

## Fuentes

1. Celentano DD, Szklo M, Farag YMK. *Gordis Epidemiology*. 7.ª ed. Filadelfia: Elsevier; 2024.
2. US Preventive Services Task Force. Screening for breast cancer: US Preventive Services Task Force recommendation statement. *JAMA*. 2024;331(22):1918-1930.
3. World Health Organization. *WHO consolidated guidelines on tuberculosis. Module 3: diagnosis. Rapid diagnostics for tuberculosis detection*. 3.ª ed. Ginebra: OMS; 2024.
4. Deeks JJ, Bossuyt PM, Leeflang MM, Takwoingi Y (eds.). *Cochrane Handbook for Systematic Reviews of Diagnostic Test Accuracy*. Versión 2.0. Cochrane; 2023.
5. Bossuyt PM, Reitsma JB, Bruns DE, et al. STARD 2015: an updated list of essential items for reporting diagnostic accuracy studies. *BMJ*. 2015;351:h5527.
6. Whiting PF, Rutjes AWS, Westwood ME, et al. QUADAS-2: a revised tool for the quality assessment of diagnostic accuracy studies. *Ann Intern Med*. 2011;155(8):529-536.
7. Casscells W, Schoenberger A, Graboys TB. Interpretation by physicians of clinical laboratory results. *N Engl J Med*. 1978;299(18):999-1001.
