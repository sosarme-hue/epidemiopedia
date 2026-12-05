---
title: STARD
desc: STARD es la guía para publicar estudios de precisión diagnóstica: sensibilidad, especificidad y valores predictivos. La edición vigente es STARD 2015 (30 ítems), con la extensión STARD-AI (2025) para pruebas con inteligencia artificial.
img: guias--stard
img_alt: Técnico procesando muestras en un laboratorio de análisis clínicos
img_pie: La tabla 2×2 de la prueba frente al estándar de referencia es el corazón de un estudio de precisión diagnóstica.
health: si
grupo: Guías de comunicación científica
rel: conceptos-y-metodos/sensibilidad-y-especificidad, conceptos-y-metodos/valores-predictivos-y-teorema-de-bayes, calculadoras/calculadora-de-sensibilidad-especificidad-y-valores-predictivos, conceptos-y-metodos/criterios-de-un-buen-cribado, guias-y-recursos/prisma
---
**En resumen**

- **Qué es:** La guía que indica qué debe contar un artículo que estudia la **precisión de una prueba diagnóstica** (su [sensibilidad y especificidad](../../conceptos-y-metodos/sensibilidad-y-especificidad/), sus valores predictivos, el área bajo la curva ROC).
- **Quién la publica:** El grupo STARD (*Standards for Reporting Diagnostic accuracy studies*), coordinado desde la Universidad de Ámsterdam (Patrick Bossuyt, Jérémie Cohen y colaboradores).
- **Edición vigente:** **STARD 2015**, con **30 ítems** y diagrama de flujo, más **STARD para resúmenes** (2017). Para pruebas basadas en inteligencia artificial existe **STARD-AI**, publicada en *Nature Medicine* en septiembre de 2025.
- **Por qué importa:** Una prueba que parece excelente en un estudio mal diseñado puede fallar en la práctica, y en una población de baja prevalencia **muchos positivos serán falsos positivos**.

## Qué es STARD

Un estudio de precisión diagnóstica compara los resultados de una **prueba índice** (la que se evalúa: una prueba rápida de antígeno, una mamografía, un algoritmo) con los de un **estándar de referencia** (la mejor forma disponible de saber quién tiene la enfermedad) en un grupo de personas. Con la tabla 2×2 resultante se calculan sensibilidad, especificidad, valores predictivos y cocientes de probabilidad.

Estos estudios son especialmente vulnerables a sesgos que **inflan** la precisión:

- **Sesgo de espectro**: incluir enfermos graves y sanos evidentes en lugar de personas con sospecha real (diseño de «casos y controles» diagnóstico).
- **Sesgo de verificación**: aplicar el estándar de referencia solo a los positivos de la prueba índice.
- **Falta de enmascaramiento**: interpretar una prueba conociendo el resultado de la otra.
- **Exclusión de resultados indeterminados**.

La primera declaración **STARD** se publicó en **2003** con 25 ítems. La actualización **STARD 2015** (*BMJ*, *Radiology*, *Clinical Chemistry* y otras) añadió ítems sobre el resumen estructurado, las hipótesis, el tamaño muestral, el registro y el acceso al protocolo.

## Qué contiene: los 30 ítems de STARD 2015

| Apartado | Ítems | Qué hay que contar |
|---|---|---|
| Título y resumen | 1-2 | Que es un estudio de precisión diagnóstica con al menos una medida de precisión; resumen estructurado |
| Introducción | 3-4 | Contexto científico y clínico, incluido el uso previsto y el papel clínico de la prueba; objetivos e hipótesis |
| Métodos: diseño y participantes | 5-9 | Si la recogida fue prospectiva o retrospectiva; criterios de elegibilidad; si el reclutamiento se basó en síntomas, en resultados de otras pruebas o en un diagnóstico previo; dónde y cuándo; si la muestra fue consecutiva, aleatoria o de conveniencia |
| Métodos: pruebas | 10-13 | Prueba índice y estándar de referencia con detalle para reproducirlos; justificación del estándar elegido; **puntos de corte** y si se fijaron de antemano; enmascaramiento de quienes interpretan cada prueba |
| Métodos: análisis | 14-18 | Cómo se calcularon las medidas de precisión; resultados indeterminados; datos faltantes; análisis de variabilidad; tamaño muestral previsto |
| Resultados | 19-25 | **Diagrama de flujo**; características basales; distribución de la gravedad en los enfermos y de otros diagnósticos en los no enfermos; intervalo de tiempo e intervenciones entre las dos pruebas; **tabla cruzada** de resultados; estimaciones de precisión con IC 95 %; efectos adversos de las pruebas |
| Discusión | 26-27 | Limitaciones (sesgo, imprecisión, generalizabilidad); implicaciones para la práctica según el uso previsto |
| Otra información | 28-30 | Registro; dónde consultar el protocolo; financiación |

El ítem 23 (la **tabla cruzada** con los resultados de la prueba índice frente al estándar) es el más importante: con ella cualquier lector puede recalcular todas las medidas, por ejemplo en la [calculadora de sensibilidad, especificidad y valores predictivos](../../calculadoras/calculadora-de-sensibilidad-especificidad-y-valores-predictivos/).

## Ejemplo: por qué la prevalencia importa

*Ejemplo inventado.* Un estudio publica una prueba de cribado con sensibilidad del 90 % y especificidad del 95 %. Si se aplica a 10.000 personas con una prevalencia del 1 %:

| | Enfermos (100) | No enfermos (9.900) | Total |
|---|---|---|---|
| Prueba positiva | 90 | 495 | 585 |
| Prueba negativa | 10 | 9.405 | 9.415 |

El **valor predictivo positivo** es 90 / 585 = **15 %**: de cada 100 positivos, unos 85 son falsos positivos. Si la prevalencia fuera del 20 %, el VPP subiría al 82 %. Por eso STARD pide describir **dónde y en quién** se hizo el estudio (ítems 5-9 y 20-21): la precisión no es una propiedad fija de la prueba, sino de la prueba en una población. Lo explica la ficha de [valores predictivos y teorema de Bayes](../../conceptos-y-metodos/valores-predictivos-y-teorema-de-bayes/) y la pregunta frecuente [¿un positivo en un cribado significa que tengo la enfermedad?](../../preguntas-frecuentes/un-positivo-en-un-cribado-significa-que-tengo-la-enfermedad/).

## Extensiones y guías vecinas

| Guía | Año | Para qué |
|---|---|---|
| STARD para resúmenes | 2017 | Resúmenes de artículos y congresos (11 ítems) |
| STARD-AI | 2025 | Estudios de precisión en los que la prueba índice es un sistema de **inteligencia artificial**; añade 18 ítems nuevos o modificados (conjuntos de datos, entrenamiento y validación, sesgo algorítmico y equidad) |
| TRIPOD+AI | 2024 | Modelos de **predicción** (diagnóstica o pronóstica), con o sin aprendizaje automático |
| PRISMA-DTA | 2018 | Revisiones sistemáticas de precisión diagnóstica (ver [PRISMA](../prisma/)) |
| QUADAS-2 | 2011 | No es una guía de publicación, sino una herramienta para valorar el **riesgo de sesgo** de estos estudios |

**STARD-AI** responde al aumento de algoritmos para leer radiografías, retinografías o electrocardiogramas. Pide, entre otras cosas, describir de dónde salen los datos de entrenamiento y de prueba, si la validación fue externa y si el rendimiento se analizó por subgrupos de población. Lo tratamos también en [inteligencia artificial en epidemiología](../../novedades/inteligencia-artificial-en-epidemiologia/).

## Cómo usarla

- **Al diseñar**: recluta personas con la **sospecha clínica real** a la que se aplicará la prueba, aplica el estándar de referencia a todos y fija los puntos de corte antes de ver los datos.
- **Al escribir**: rellena la lista y el diagrama de flujo, e incluye siempre la tabla 2×2.
- **Al leer**: pregunta en quién se estudió, si todos recibieron el estándar de referencia y si las pruebas se interpretaron a ciegas. Valora el riesgo de sesgo con QUADAS-2.
- **En cribados poblacionales**: la precisión es solo una parte; hay que valorar también los [criterios de un buen cribado](../../conceptos-y-metodos/criterios-de-un-buen-cribado/) y el riesgo de [sobrediagnóstico](../../conceptos-y-metodos/sobrediagnostico/).

## Errores frecuentes

- **Dar solo sensibilidad y especificidad** sin intervalos de confianza ni la tabla 2×2.
- **Elegir el punto de corte que mejor sale** después de ver los datos (sobreestima la precisión).
- **Presentar el VPP de un estudio** como si valiera para cualquier población.
- **Usar un estándar de referencia distinto** según el resultado de la prueba índice (verificación diferencial).
- **Excluir los resultados indeterminados** o no decir cuántos hubo.
- **Confundir precisión diagnóstica con utilidad clínica**: una prueba precisa no mejora la salud si su resultado no cambia las decisiones.

## Enlaces oficiales

- Red EQUATOR, con STARD 2015 y STARD-AI: [equator-network.org](https://www.equator-network.org/reporting-guidelines/stard/)

## Fuentes

1. Bossuyt PM, Reitsma JB, Bruns DE, et al. STARD 2015: an updated list of essential items for reporting diagnostic accuracy studies. *BMJ*. 2015;351:h5527.
2. Cohen JF, Korevaar DA, Altman DG, et al. STARD 2015 guidelines for reporting diagnostic accuracy studies: explanation and elaboration. *BMJ Open*. 2016;6:e012799.
3. Cohen JF, Korevaar DA, Gatsonis CA, et al. STARD for Abstracts: essential items for reporting diagnostic accuracy studies in journal or conference abstracts. *BMJ*. 2017;358:j3751.
4. Sounderajah V, et al.; STARD-AI Steering Committee. The STARD-AI reporting guideline for diagnostic accuracy studies using artificial intelligence. *Nat Med*. 2025;31:3283-9. [doi:10.1038/s41591-025-03953-8](https://doi.org/10.1038/s41591-025-03953-8).
5. Collins GS, Moons KGM, Dhiman P, et al. TRIPOD+AI statement: updated guidance for reporting clinical prediction models that use regression or machine learning methods. *BMJ*. 2024;385:e078378.
6. Whiting PF, Rutjes AWS, Westwood ME, et al. QUADAS-2: a revised tool for the quality assessment of diagnostic accuracy studies. *Ann Intern Med*. 2011;155:529-36.
7. EQUATOR Network. [STARD-AI](https://www.equator-network.org/reporting-guidelines/the-stard-ai-reporting-guideline-for-diagnostic-accuracy-studies-using-artificial-intelligence/). Consultado en noviembre de 2026.

*Fuentes revisadas y actualizadas en diciembre de 2026.*
