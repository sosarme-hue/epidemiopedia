---
title: Calculadora de tasas estandarizadas
desc: Ajusta por edad la mortalidad o la incidencia de dos poblaciones para compararlas de forma justa. Método directo (tasa estandarizada) e indirecto (razón de mortalidad estandarizada, RME), con fórmulas, ejemplo resuelto e intervalo de confianza.
img: calcul-calculadora-de-tasas-estand
img_alt: Pirámide de población de Toronto, 2021
img_pie: Estandarizar permite comparar poblaciones como si tuvieran la misma estructura de edad.
health: si
grupo: Herramientas
rel: conceptos-y-metodos/estandarizacion-de-tasas, conceptos-y-metodos/tasas-de-mortalidad-y-letalidad, conceptos-y-metodos/confusion-y-modificacion-del-efecto, conceptos-y-metodos/transicion-epidemiologica-y-demografica, vigilancia-y-control/registros-de-cancer-y-de-mortalidad
---
**En resumen**

- **Para qué sirve:** Compara tasas de mortalidad o de incidencia entre poblaciones (países, comunidades, años) eliminando el efecto de que una esté más envejecida que otra.
- **Qué datos necesitas:** Método directo: casos y población por grupos de edad de cada población y una población estándar. Método indirecto: población por edad del grupo estudiado, casos totales observados y tasas de referencia por edad.
- **Cómo leer el resultado:** La tasa estandarizada es una cifra ficticia útil solo para comparar. Una RME de 1,20 indica un 20 % más de muertes de las esperadas por su edad.
- **Cuidado con:** Comparar solo tasas estandarizadas con la **misma** población estándar, y no comparar varias RME entre sí.

## Para qué sirve

La edad es el mayor determinante del riesgo de morir. Una comunidad envejecida tiene más muertes por habitante aunque a cada edad se viva igual o mejor. Comparar tasas brutas mezcla esa diferencia de edad con el efecto que nos interesa: es un problema de [confusión](../../conceptos-y-metodos/confusion-y-modificacion-del-efecto/). La teoría completa está en la ficha de [estandarización de tasas](../../conceptos-y-metodos/estandarizacion-de-tasas/); aquí se explica cómo hacer el cálculo.

## Fórmulas

**Método directo** (poblaciones grandes, tasas por edad estables):

- Tasa específica de la edad i = casos_i / población_i
- Casos esperados en el estándar = suma de (tasa_i × población estándar_i)
- Tasa estandarizada directa (TED) = casos esperados / población estándar total
- Razón de tasas estandarizadas = TED de A / TED de B

**Método indirecto** (poblaciones pequeñas o pocos casos por grupo):

- Casos esperados (E) = suma de (tasa de referencia_i × población estudiada_i)
- **Razón de mortalidad (o incidencia) estandarizada, RME = observados (O) / esperados (E)**
- IC 95 % aproximado de Byar: límite inferior = O × [1 − 1/(9O) − 1,96/(3√O)]³ / E; límite superior = (O+1) × [1 − 1/(9(O+1)) + 1,96/(3√(O+1))]³ / E

Poblaciones estándar habituales: la **europea de 2013** (Eurostat) y la **mundial de la OMS** (2001), frecuente en comparaciones internacionales; el GBD usa un estándar propio.

## Qué datos necesitas

| Dato | Directo | Indirecto |
|---|---|---|
| Población por grupo de edad de cada población estudiada | Sí | Sí |
| Casos o muertes por grupo de edad | Sí | No (basta el total) |
| Población estándar por edad | Sí | No |
| Tasas de referencia por edad | No | Sí |

Usa los mismos grupos de edad en todas las fuentes y en las mismas unidades.

## Ejemplo resuelto

**Ejemplo (datos inventados).** Dos regiones de 100.000 habitantes cada una. La región B está más envejecida.

| Edad | Población A | Muertes A | Tasa A (‰) | Población B | Muertes B | Tasa B (‰) | Estándar |
|---|---|---|---|---|---|---|---|
| 0-44 | 70.000 | 35 | 0,5 | 40.000 | 16 | 0,4 | 60.000 |
| 45-64 | 20.000 | 100 | 5 | 30.000 | 120 | 4 | 25.000 |
| 65 y más | 10.000 | 400 | 40 | 30.000 | 1.050 | 35 | 15.000 |
| Total | 100.000 | 535 | **5,35** | 100.000 | 1.186 | **11,86** | 100.000 |

1. Tasas brutas: B (11,86 ‰) parece más del doble de mala que A (5,35 ‰).
2. Muertes esperadas en el estándar con las tasas de A: 0,5 × 60 + 5 × 25 + 40 × 15 = 30 + 125 + 600 = 755 → **TED A = 7,55 ‰**.
3. Con las tasas de B: 0,4 × 60 + 4 × 25 + 35 × 15 = 24 + 100 + 525 = 649 → **TED B = 6,49 ‰**.
4. Razón de tasas estandarizadas B/A = 6,49 / 7,55 = **0,86**: a igualdad de edad, B tiene un 14 % menos de mortalidad. La diferencia bruta se debía a la edad.

**Método indirecto (ejemplo).** Un municipio C tiene 2.000 habitantes de 0-44 años, 1.000 de 45-64 y 1.000 de 65 y más, y 50 muertes. Con las tasas de A como referencia: E = 2 × 0,5 + 1 × 5 + 1 × 40 = 1 + 5 + 40 = 46. **RME = 50 / 46 = 1,09** (IC 95 % de Byar: 0,81 a 1,43). Hay un 9 % más de muertes de las esperadas, pero el intervalo es compatible con ningún exceso.

## Cómo leer el resultado

| Resultado | Lectura |
|---|---|
| TED de A mayor que TED de B | A tiene más mortalidad a igualdad de estructura de edad |
| Razón de tasas o RME = 1 | Igual a la referencia |
| RME > 1 | Más casos de los esperados por la edad |
| RME < 1 | Menos de los esperados |

**Cuidado con la interpretación.** El valor absoluto de una TED depende del estándar elegido: una tasa estandarizada a la población europea no puede compararse con otra estandarizada a la mundial. Y dos RME de municipios distintos no se comparan entre sí, porque cada una se pondera con su propia estructura de edad.

## Limitaciones

- La estandarización **resume**; si las razones de tasas por edad van en sentidos opuestos (modificación del efecto), el resumen oculta información y conviene mostrar las tasas específicas.
- Con pocos casos por grupo de edad las tasas directas son inestables: usa el método indirecto o agrupa edades.
- Ajusta solo por las variables incluidas (edad, sexo); no por nivel socioeconómico ni otras [desigualdades](../../prevencion-y-salud-publica/desigualdades-sociales-en-salud/).
- La calidad depende de los numeradores (certificados de defunción, [registros de cáncer y de mortalidad](../../vigilancia-y-control/registros-de-cancer-y-de-mortalidad/)) y de los padrones.

El INE publica cada año la estadística de defunciones según la causa de muerte (la de 2024, en 2025), con datos por edad que permiten estandarizar y comparar comunidades autónomas. Relacionado: [tasas de mortalidad y letalidad](../../conceptos-y-metodos/tasas-de-mortalidad-y-letalidad/), [transición demográfica](../../conceptos-y-metodos/transicion-epidemiologica-y-demografica/), [exceso de mortalidad](../../conceptos-y-metodos/exceso-de-mortalidad/) y [AVAD](../../conceptos-y-metodos/anos-de-vida-ajustados-por-discapacidad/). Para comparar dos grupos con una tabla simple, usa la [calculadora de tabla 2×2](../calculadora-de-tabla-2-2/).

## Fuentes

1. Celentano DD, Szklo M, Farag YMK. *Gordis Epidemiology*. 7.ª ed. Filadelfia: Elsevier; 2024.
2. Instituto Nacional de Estadística. [Estadística de defunciones según la causa de muerte. Año 2024](https://ine.es/dyngs/Prensa/pEDCM2024.htm). Madrid: INE; 2025.
3. GBD 2023 Disease and Injury and Risk Factor Collaborators. Burden of 375 diseases and injuries, risk-attributable burden of 88 risk factors, and healthy life expectancy in 204 countries and territories, 1990–2023. *Lancet*. 2025;406(10513).
4. Eurostat. *Revision of the European Standard Population. Report of Eurostat's task force*. Luxemburgo: Oficina de Publicaciones de la Unión Europea; 2013.
5. Ahmad OB, Boschi-Pinto C, Lopez AD, et al. *Age standardization of rates: a new WHO standard*. GPE Discussion Paper Series n.º 31. Ginebra: OMS; 2001.
6. Breslow NE, Day NE. *Statistical Methods in Cancer Research. Volume II: The Design and Analysis of Cohort Studies*. IARC Scientific Publications n.º 82. Lyon: IARC; 1987.
