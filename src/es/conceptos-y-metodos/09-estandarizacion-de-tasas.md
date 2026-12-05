---
title: Estandarización de tasas
desc: Cómo comparar la mortalidad o la incidencia de poblaciones con distinta estructura de edad. Método directo y tasa estandarizada, método indirecto y razón de mortalidad estandarizada (RME), poblaciones estándar, un ejemplo resuelto paso a paso y sus trampas.
img: concep-estandarizacion-de-tasas
img_alt: Pirámide de población de Dinamarca por edad simple, 2020
img_pie: Estandarizar es comparar dos poblaciones como si tuvieran la misma estructura de edad.
health: si
grupo: Medir la enfermedad
rel: conceptos-y-metodos/tasas-de-mortalidad-y-letalidad, calculadoras/calculadora-de-tasas-estandarizadas, conceptos-y-metodos/confusion-y-modificacion-del-efecto, conceptos-y-metodos/incidencia-y-prevalencia, conceptos-y-metodos/transicion-epidemiologica-y-demografica
---
**En resumen**

- **Qué mide:** Una tasa estandarizada es la que tendría una población **si su estructura de edad (o de sexo) fuera la de una población de referencia**. Permite comparar poblaciones eliminando el efecto de la edad.
- **Cómo se calcula:** Método **directo**: se aplican las tasas por edad de cada población a una población estándar. Método **indirecto**: se aplican tasas de referencia a la población estudiada y se divide lo observado entre lo esperado (**RME**).
- **Cómo se interpreta:** Sirve para comparar, no para describir: la cifra estandarizada es ficticia y cambia según el estándar elegido.
- **Errores frecuentes:** Comparar tasas brutas de poblaciones envejecidas y jóvenes, comparar tasas estandarizadas con estándares distintos o comparar entre sí varias RME.

## Por qué hace falta estandarizar

La edad es el mayor determinante del riesgo de morir y de casi todas las enfermedades crónicas. Una población envejecida tendrá **más muertes por habitante** aunque a cada edad se viva mejor que en una población joven. Si se comparan tasas brutas, la diferencia de edad se cuela en la comparación: es un problema de [confusión](../confusion-y-modificacion-del-efecto/), con la edad como variable de confusión.

Ejemplos habituales:

- La tasa bruta de mortalidad de España (unos 9 por 1.000) es más alta que la de muchos países de renta baja con poblaciones muy jóvenes.
- Dentro de España, comunidades envejecidas como Asturias, Galicia o Castilla y León tienen tasas brutas de mortalidad y de [cáncer](../../enfermedades/cancer/) más altas que comunidades más jóvenes, sobre todo por edad.
- Una misma región, comparada con ella misma hace 30 años, tiene más muertes por [demencia](../../enfermedades/demencia/) o cáncer, en gran parte porque hay más personas mayores (la [transición demográfica](../transicion-epidemiologica-y-demografica/)).

La solución es comparar **tasa a tasa por grupos de edad** (lo más informativo, pero difícil de resumir) o **resumirlo en una sola cifra ajustada por edad**: eso es estandarizar.

## Método directo

Se toma una **población estándar** y se le aplican las **tasas específicas por edad** de cada población que se compara. El resultado es el número de muertes (o casos) que habría en la población estándar si tuviera las tasas de la población estudiada.

**Fórmula (texto plano):**

Tasa estandarizada directa = suma de (tasa específica de la edad i en la población estudiada × población estándar de la edad i) / población estándar total

**Cuándo usarlo:** cuando las poblaciones son **grandes** y se conocen tasas por edad estables (países, comunidades autónomas, series temporales).

## Método indirecto

Se toman las **tasas por edad de una población de referencia** (por ejemplo, España) y se aplican a la estructura de edad de la población estudiada (por ejemplo, un municipio). Así se obtienen las muertes **esperadas**. Se comparan con las **observadas**.

**Fórmulas (texto plano):**

Muertes esperadas = suma de (tasa de referencia de la edad i × población estudiada de la edad i)

**RME = muertes observadas / muertes esperadas** (a menudo × 100)

La **razón de mortalidad estandarizada (RME)**, en inglés *standardised mortality ratio* (SMR), vale 1 (o 100) si la población estudiada muere como la de referencia; 1,25 (o 125) significa un 25 % más de muertes de las esperadas por su edad. Para la incidencia se usa la razón de incidencia estandarizada (RIE).

**Cuándo usarlo:** cuando las poblaciones son **pequeñas** (municipios, cohortes de trabajadores) y sus tasas por edad son inestables, o cuando solo se conoce el número total de muertes y no su distribución por edad.

## Ejemplo resuelto paso a paso (ejemplo inventado)

Dos ciudades de 100.000 habitantes. La ciudad A es joven; la B, envejecida.

| Edad | Población A | Tasa A (por 1.000) | Muertes A | Población B | Tasa B (por 1.000) | Muertes B |
|---|---|---|---|---|---|---|
| 0-39 | 60.000 | 1,0 | 60 | 30.000 | 0,8 | 24 |
| 40-64 | 30.000 | 4,0 | 120 | 35.000 | 3,6 | 126 |
| 65 y más | 10.000 | 40,0 | 400 | 35.000 | 35,0 | 1.225 |
| **Total** | 100.000 | — | **580** | 100.000 | — | **1.375** |

**Tasas brutas:** A = 580 / 100.000 × 1.000 = **5,8 por 1.000**; B = 1.375 / 100.000 × 1.000 = **13,75 por 1.000**. A primera vista, en B se muere más del doble.

Pero **a cada edad la tasa de B es menor** que la de A. La diferencia bruta se debe solo a la edad.

**Paso 1. Método directo.** Población estándar (inventada): 40.000 de 0-39 años, 35.000 de 40-64 y 25.000 de 65 y más (total 100.000).

| Edad | Población estándar | Muertes esperadas con tasas de A | Muertes esperadas con tasas de B |
|---|---|---|---|
| 0-39 | 40.000 | 40.000 × 0,001 = 40 | 40.000 × 0,0008 = 32 |
| 40-64 | 35.000 | 35.000 × 0,004 = 140 | 35.000 × 0,0036 = 126 |
| 65 y más | 25.000 | 25.000 × 0,040 = 1.000 | 25.000 × 0,035 = 875 |
| **Total** | 100.000 | **1.180** | **1.033** |

Tasa estandarizada de A = 1.180 / 100.000 × 1.000 = **11,8 por 1.000**.
Tasa estandarizada de B = 1.033 / 100.000 × 1.000 = **10,3 por 1.000**.

La **razón de tasas estandarizadas** (*comparative mortality figure*) B/A = 10,33 / 11,8 = **0,88**: ajustando por edad, en B se muere un 12 % menos que en A. La comparación se ha invertido.

**Paso 2. Método indirecto.** Imaginemos que de la ciudad B solo conocemos el total de muertes (1.375) y su población por edad, y usamos como referencia las tasas de A.

Muertes esperadas en B = 30.000 × 0,001 + 35.000 × 0,004 + 35.000 × 0,040 = 30 + 140 + 1.400 = **1.570**.

RME de B = 1.375 / 1.570 = **0,88** (o 88): B tiene un 12 % menos de muertes de las que tendría con las tasas de A.

Este ejemplo es una forma de la **paradoja de Simpson**: una asociación que aparece en el total y se invierte dentro de cada estrato. Puedes repetir el cálculo con tus propios datos en la [calculadora de tasas estandarizadas](../../calculadoras/calculadora-de-tasas-estandarizadas/).

## Poblaciones estándar más usadas

| Estándar | Quién la usa | Comentario |
|---|---|---|
| **Población estándar europea 2013** (ESP 2013) | Eurostat y muchos organismos europeos | Sustituyó a la de 1976, más joven; refleja el envejecimiento europeo |
| **Población estándar mundial de la OMS** (2000-2025) | OMS | Basada en la media mundial; publicada por Ahmad y cols. en 2001 |
| **Población mundial de Segi** (1960) | Registros de cáncer, IARC | Muy joven; tradicional para comparar incidencia de cáncer |
| **Estándar propio de GBD** | Estudio de Carga Mundial de Enfermedad | El GBD 2023 informa de todas sus tasas «estandarizadas por edad» con su propia población |
| Población del país o de un año concreto | Estudios nacionales | Útil para series temporales internas |

**Cuidado con la interpretación:** la cifra estandarizada **depende del estándar**. Con una población estándar más envejecida, las tasas estandarizadas son más altas. Por eso **solo se pueden comparar tasas estandarizadas con el mismo estándar**, y el texto debe decir cuál se ha usado.

## Ejemplos reales

- El **GBD 2023** (*Lancet*, 2025) muestra la utilidad de estandarizar: los [AVAD](../anos-de-vida-ajustados-por-discapacidad/) totales del mundo **aumentaron** de 2.640 millones en 2010 a 2.800 millones en 2023 por el crecimiento y envejecimiento de la población, pero la **tasa estandarizada por edad bajó un 12,6 %**. Ambas cifras son ciertas: responden a preguntas distintas (cuánta carga hay y cuál es el riesgo a cada edad).
- La mortalidad cardiovascular en España lleva décadas bajando en tasas estandarizadas, aunque el número absoluto de muertes no baje tanto porque hay muchas más personas mayores; en 2024 y 2025 los tumores superaron a las enfermedades circulatorias como primera causa de muerte, según el INE.
- En [salud laboral](../../prevencion-y-salud-publica/salud-laboral/), las RME se usan para comparar la mortalidad de una cohorte de trabajadores con la de la población general. Suelen salir por debajo de 1 por el **efecto del trabajador sano**: quienes trabajan están, de entrada, más sanos que la población general, que incluye a personas enfermas o con discapacidad.
- Los atlas de mortalidad por municipios o secciones censales usan RME (a menudo suavizadas con métodos bayesianos) para mostrar [desigualdades sociales en salud](../../prevencion-y-salud-publica/desigualdades-sociales-en-salud/) dentro de una misma ciudad.

## Cómo se interpreta

| Resultado | Lectura |
|---|---|
| Tasa bruta mayor, tasa estandarizada igual | La diferencia se explica por la edad |
| Tasa estandarizada mayor | Más riesgo a igual edad (con el estándar usado) |
| RME = 1,00 | Mortalidad igual a la esperada por la edad |
| RME = 1,30 (IC 95 %: 1,10-1,52) | 30 % más de muertes de las esperadas; el intervalo excluye 1 |
| RME = 1,30 (IC 95 %: 0,85-1,90) | Compatible con no haber exceso; población pequeña |
| Tasas por edad que se cruzan | No resumas en una sola cifra: hay [modificación del efecto](../confusion-y-modificacion-del-efecto/) |

## Errores frecuentes de interpretación

- **Comparar tasas brutas** entre regiones o países con distinta pirámide de edad. Es el error más común en prensa («la provincia con más muertes de cáncer»).
- **Presentar la tasa estandarizada como «la real».** Es un número ficticio que solo sirve para comparar.
- **Comparar tasas estandarizadas con estándares distintos** (por ejemplo, una con la población europea de 1976 y otra con la de 2013).
- **Comparar varias RME entre sí.** Cada RME usa la estructura de edad de su propia población como ponderación; dos municipios con RME de 1,10 y 1,20 no se pueden ordenar con seguridad. La RME compara cada población con la de referencia, no entre ellas.
- **Olvidar el azar:** en poblaciones pequeñas, una RME alta puede deberse a pocas muertes. Hay que mirar el [intervalo de confianza](../intervalos-de-confianza-y-valor-p/).
- **Estandarizar cuando las tasas por edad se cruzan:** la cifra resumen oculta que en jóvenes ocurre una cosa y en mayores la contraria.

## Relación con otras medidas

La estandarización es una forma de controlar la confusión en el análisis, como la estratificación o la regresión. Se aplica a las [tasas de mortalidad](../tasas-de-mortalidad-y-letalidad/), de [incidencia y prevalencia](../incidencia-y-prevalencia/) y a los indicadores de carga. La [esperanza de vida](../esperanza-de-vida/) es, en sí misma, un indicador que no depende de la estructura de edad, porque se calcula con las tasas por edad. Las primeras comparaciones de mortalidad entre distritos ajustadas por edad se remontan a [William Farr](../../personajes/william-farr/) en el siglo XIX.

## Preguntas de examen típicas

**1. Quieres comparar la mortalidad de un pequeño pueblo con la de España. ¿Qué método usas?**
El indirecto (RME), porque las tasas por edad del pueblo serían muy inestables.

**2. La tasa bruta de cáncer de la provincia X es mayor que la de la provincia Y, pero la tasa estandarizada es igual. ¿Qué concluyes?**
Que la diferencia bruta se debe a la distinta estructura de edad (X está más envejecida).

**3. ¿Por qué no se pueden comparar directamente dos RME calculadas para dos municipios distintos?**
Porque cada una está ponderada por la estructura de edad de su propio municipio.

## Fuentes

1. Celentano DD, Szklo M. *Gordis Epidemiology*. 7.ª ed. Filadelfia: Elsevier; 2024.
2. Rothman KJ, Lash TL, VanderWeele TJ, Haneuse S. *Modern Epidemiology*. 4.ª ed. Filadelfia: Wolters Kluwer; 2021.
3. Eurostat. *Revision of the European Standard Population. Report of Eurostat's task force*. Luxemburgo: Oficina de Publicaciones de la Unión Europea; 2013.
4. Ahmad OB, Boschi-Pinto C, Lopez AD, et al. *Age standardization of rates: a new WHO standard*. GPE Discussion Paper Series n.º 31. Ginebra: OMS; 2001.
5. GBD 2023 Disease and Injury and Risk Factor Collaborators. Burden of 375 diseases and injuries, risk-attributable burden of 88 risk factors, and healthy life expectancy in 204 countries and territories, 1990–2023. *Lancet*. 2025;406(10513).
6. Instituto Nacional de Estadística. [Estadística de defunciones según la causa de muerte. Año 2024](https://ine.es/dyngs/Prensa/pEDCM2024.htm). Madrid: INE; 2025.
7. Instituto Nacional de Estadística. [Estadística de defunciones según la causa de muerte. Año 2025 (datos provisionales)](https://ine.es/dyngs/Prensa/pEDCM2025.htm). Madrid: INE; 2026.
8. Porta M, ed. *A Dictionary of Epidemiology*. 6.ª ed. Nueva York: Oxford University Press; 2014.
