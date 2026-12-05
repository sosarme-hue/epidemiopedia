---
title: Qué es la epidemiología
desc: La ciencia que estudia cuánto enferma una población, quién, dónde y cuándo, y por qué. Definición, preguntas clave, numerador y denominador, ejemplo resuelto, usos en salud pública, errores frecuentes y preguntas de examen.
img: concep-que-es-la-epidemiologia
img_alt: Diagrama de las causas de mortalidad en el ejército de Oriente, de Florence Nightingale
img_pie: La epidemiología cuenta casos, los relaciona con la población de la que salen y busca patrones.
health: si
grupo: Fundamentos
rel: conceptos-y-metodos/incidencia-y-prevalencia, conceptos-y-metodos/historia-natural-de-la-enfermedad, conceptos-y-metodos/causalidad-y-criterios-de-bradford-hill, vigilancia-y-control/vigilancia-epidemiologica, personajes/john-snow
---
**En resumen**

- **Qué mide:** La frecuencia y la distribución de la salud y la enfermedad en poblaciones (quién, dónde y cuándo) y sus determinantes (por qué), para poder prevenirlas y controlarlas.
- **Cómo se calcula:** Siempre con un **numerador** (casos o eventos), un **denominador** (la población de la que salen) y un **periodo de tiempo**: casos / población × tiempo.
- **Cómo se interpreta:** Comparando tasas entre grupos, lugares o momentos; una diferencia sugiere una pista causal que después se comprueba con estudios analíticos.
- **Errores frecuentes:** Comparar números absolutos sin denominador, confundir asociación con causa y aplicar a una persona concreta un dato que describe a una población.

## Definición

La **epidemiología** es el estudio de la **frecuencia y la distribución** de los estados y sucesos relacionados con la salud en poblaciones concretas, y de los **factores que los determinan**, con el fin de **aplicar** ese conocimiento al control de los problemas de salud. Es, en esencia, la definición del *Dictionary of Epidemiology* de la Asociación Internacional de Epidemiología (Porta, 6.ª ed., 2014), y tiene tres piezas:

1. **Frecuencia:** cuántos casos hay, medidos con [incidencia y prevalencia](../incidencia-y-prevalencia/) o con [tasas de mortalidad y letalidad](../tasas-de-mortalidad-y-letalidad/).
2. **Distribución:** cómo se reparten por **persona, lugar y tiempo**. Es la epidemiología **descriptiva**.
3. **Determinantes:** qué factores aumentan o reducen el riesgo. Es la epidemiología **analítica**, que compara grupos con estudios de cohortes, de casos y controles o ensayos clínicos.

La palabra viene del griego *epí* (sobre), *dêmos* (pueblo) y *lógos* (estudio): lo que cae «sobre el pueblo». La diferencia con la clínica es la unidad de estudio. El médico pregunta «¿qué tiene este paciente?»; el epidemiólogo pregunta «¿por qué enferma más este grupo que aquel, y qué podemos hacer?». Geoffrey Rose lo resumió en la pregunta sobre las **causas de los casos** frente a las **causas de la incidencia** (ver la [paradoja de la prevención de Rose](../../prevencion-y-salud-publica/paradoja-de-la-prevencion-de-rose/)).

## Las cinco preguntas del epidemiólogo

| Pregunta | Qué se busca | Ejemplo |
|---|---|---|
| ¿Qué? | Definición de caso clara | Fiebre + exantema + tos, coriza o conjuntivitis (sospecha de sarampión) |
| ¿Quién? | Edad, sexo, vacunación, ocupación, nivel socioeconómico | Niños no vacunados de 1 a 4 años |
| ¿Dónde? | Barrio, centro, país; mapas | Un colegio y su barrio |
| ¿Cuándo? | Fecha de inicio de síntomas; [curva epidémica](../../vigilancia-y-control/la-curva-epidemica/) | Casos agrupados en dos semanas |
| ¿Por qué / cómo? | Hipótesis sobre fuente, mecanismo y factores de riesgo | Un caso importado y baja cobertura vacunal |

Las cuatro primeras se contestan con datos descriptivos y generan **hipótesis**; la quinta se contrasta con un estudio analítico. Es el esquema de la [investigación de un brote paso a paso](../../vigilancia-y-control/investigacion-de-un-brote-paso-a-paso/).

## La fórmula básica: numerador, denominador y tiempo

Toda medida epidemiológica es una fracción:

`Tasa = (número de casos en un periodo / población en riesgo en ese periodo) × 10^n`

- El **numerador** son los casos que cumplen la definición.
- El **denominador** es la población de la que salen esos casos (y solo ella).
- El **tiempo** dice a qué periodo se refiere.
- El multiplicador 10^n (100, 1.000, 100.000) solo facilita la lectura.

### Ejemplo resuelto (ejemplo con datos inventados)

Un periódico titula: «La ciudad A, con 120 casos de legionelosis, triplica el problema de la ciudad B, que tuvo 40». Faltan los denominadores.

| | Casos en 2025 | Población | Tasa por 100.000 |
|---|---|---|---|
| Ciudad A | 120 | 800.000 | 120 / 800.000 × 100.000 = **15** |
| Ciudad B | 40 | 160.000 | 40 / 160.000 × 100.000 = **25** |

Paso a paso: 120 ÷ 800.000 = 0,00015; × 100.000 = 15. En B, 40 ÷ 160.000 = 0,00025; × 100.000 = 25. **El riesgo es mayor en B**, aunque tenga menos casos. Y si B tiene una población mucho más envejecida, habría que ajustar por edad antes de concluir nada (ver [estandarización de tasas](../estandarizacion-de-tasas/)).

**Cuidado con la interpretación:** un número absoluto de casos dice cuánto trabajo hay para los servicios sanitarios; solo la **tasa** dice cuánto riesgo tiene la población.

## Para qué sirve: los usos de la epidemiología

El epidemiólogo británico Jerry Morris enumeró en los años cincuenta los «usos de la epidemiología», y siguen vigentes:

| Uso | Qué hace | Ejemplo |
|---|---|---|
| Diagnóstico de la salud de la comunidad | Medir la carga de enfermedad y sus tendencias | Años de vida ajustados por discapacidad, esperanza de vida |
| Búsqueda de causas | Identificar factores de riesgo | Tabaco y cáncer de pulmón |
| Completar el cuadro clínico | Describir la [historia natural de la enfermedad](../historia-natural-de-la-enfermedad/) | Formas leves y asintomáticas de una infección |
| Evaluar intervenciones | Medir eficacia y efectividad | [Eficacia y efectividad vacunal](../../vacunas/eficacia-y-efectividad-vacunal/) |
| Vigilar y alertar | Detectar brotes y cambios | [Vigilancia epidemiológica](../../vigilancia-y-control/vigilancia-epidemiologica/) |
| Planificar servicios | Prever necesidades | Camas, vacunas, profesionales |
| Calcular riesgos individuales a partir de datos poblacionales | Estimar probabilidades | Tablas de riesgo cardiovascular |

### Las ramas

- **Descriptiva y analítica**, ya citadas.
- **Experimental**: el investigador asigna la exposición (ensayos).
- **De campo**: investigación rápida de brotes; es la que hace el ECDC con su programa EPIET.
- **Clínica**: aplica el método a decisiones diagnósticas y terapéuticas (sensibilidad y especificidad).
- **Social**, **ambiental**, **genética**, **nutricional**, **molecular** y **genómica**, según el tipo de determinante.

## Un poco de historia

- **1662**: John Graunt analiza los boletines de mortalidad de Londres y descubre regularidades: más varones al nacer, alta mortalidad infantil, estacionalidad.
- **1747**: James Lind compara seis tratamientos del escorbuto en marineros: un precursor del ensayo clínico.
- **1854**: [John Snow](../../personajes/john-snow/) relaciona el cólera con el agua de la bomba de Broad Street ([el cólera de Broad Street](../../brotes-y-pandemias/el-colera-de-broad-street-1854/)), tres décadas antes de que Koch aislara el vibrión colérico (1883-1884).
- **1950**: Doll y Hill publican su estudio de casos y controles sobre tabaco y cáncer de pulmón; después, la cohorte de médicos británicos ([Richard Doll y Austin Bradford Hill](../../personajes/richard-doll-y-austin-bradford-hill/)).
- **1980**: la OMS declara la erradicación de la viruela, logro de la vigilancia y la vacunación dirigida.

## La epidemiología hoy, en cifras

La epidemiología produce los números con los que se toman decisiones. Dos ejemplos recientes, con su fuente y su denominador:

- Según el **Informe mundial sobre la tuberculosis 2025** de la OMS, en 2024 enfermaron de [tuberculosis](../../enfermedades/tuberculosis/) unos **10,7 millones de personas** y murieron unos **1,23 millones**; la mortalidad había bajado en torno a un 29 % desde 2015, lejos del objetivo del 75 % de la Estrategia Fin de la Tuberculosis.
- Según el **INE** (nota de noviembre de 2025), la esperanza de vida al nacer en España fue de **84,01 años en 2024** (81,38 en hombres y 86,53 en mujeres), la más alta registrada.

Ambas cifras son **estimaciones con incertidumbre** y se revisan; por eso conviene citar siempre año y fuente.

## Cómo se interpreta un hallazgo epidemiológico

| Lo que se observa | Lo que puede significar | Lo que hay que comprobar |
|---|---|---|
| Una tasa mayor en un grupo | Más riesgo, o diferencias de edad, de diagnóstico o de registro | Estandarización, definición de caso, calidad de los datos |
| Una asociación entre exposición y enfermedad | Causa, azar, sesgo o confusión | Intervalos de confianza y valor p, sesgos, confusión |
| Un aumento brusco de casos | Brote, o cambio en la vigilancia o en la prueba diagnóstica | Curva epidémica, cambios de protocolo |
| Un riesgo relativo de 2 | El doble de riesgo relativo | El [riesgo absoluto](../riesgo-atribuible-y-fraccion-atribuible/) de partida |

## Errores frecuentes (también en prensa)

- **Cifras sin denominador**: «500 casos» no dice nada si no sabemos de cuántas personas.
- **Correlación no es causalidad**: que dos cosas suban a la vez no prueba que una cause la otra ([correlación no es causalidad](../correlacion-no-es-causalidad/)); para eso están los [criterios de Bradford Hill](../causalidad-y-criterios-de-bradford-hill/).
- **Falacia ecológica**: atribuir a individuos lo observado en promedios de países o regiones ([estudios ecológicos](../estudios-ecologicos/)).
- **Riesgo relativo sin riesgo absoluto**: «duplica el riesgo» puede ser pasar de 1 a 2 por 100.000.
- **Confundir más diagnósticos con más enfermedad**: más pruebas encuentran más casos.

**Importante:** la epidemiología describe poblaciones. Un dato poblacional ayuda a estimar probabilidades, pero no dice con certeza qué le ocurrirá a una persona concreta.

## Relación con otras disciplinas

La epidemiología se apoya en la **bioestadística** (para medir el azar), la **demografía** (para los denominadores y la estructura de edad), la **microbiología** y la **clínica** (para definir casos) y las **ciencias sociales** (para entender los [determinantes de la salud](../determinantes-de-la-salud/)). Es la ciencia básica de la **salud pública** y de la **medicina basada en la evidencia**.

## Preguntas de examen típicas

**1. ¿Cuál es la diferencia entre epidemiología descriptiva y analítica?** La descriptiva caracteriza la enfermedad por persona, lugar y tiempo y genera hipótesis; la analítica compara grupos (expuestos y no expuestos, o casos y controles) para contrastarlas.

**2. Un municipio de 50.000 habitantes registra 25 casos nuevos de una enfermedad en un año. ¿Cuál es la tasa de incidencia por 100.000?** 25 / 50.000 × 100.000 = **50 por 100.000 habitantes y año**.

**3. ¿Qué tres elementos necesita cualquier tasa?** Un numerador (casos), un denominador (población en riesgo de la que salen) y un periodo de tiempo.

## Fuentes

1. Porta M, ed. *A Dictionary of Epidemiology*. 6.ª ed. Oxford: Oxford University Press; 2014.
2. Celentano DD, Szklo M, Farag YMK. *Gordis Epidemiology*. 7.ª ed. Filadelfia: Elsevier; 2024.
3. Rothman KJ, Greenland S, Lash TL, et al. *Modern Epidemiology*. 4.ª ed. Filadelfia: Wolters Kluwer; 2021.
4. Centers for Disease Control and Prevention. *Principles of Epidemiology in Public Health Practice*. 3.ª ed. Atlanta: CDC; 2012.
5. Morris JN. Uses of epidemiology. *BMJ*. 1955;2(4936):395-401.
6. Doll R, Hill AB. Smoking and carcinoma of the lung: preliminary report. *BMJ*. 1950;2(4682):739-748.
7. Organización Mundial de la Salud. [Global tuberculosis report 2025](https://www.who.int/teams/global-tuberculosis-programme/tb-reports/global-tuberculosis-report-2025). Ginebra: OMS; 2025.
8. Instituto Nacional de Estadística. [Movimiento Natural de la Población. Indicadores demográficos básicos. Año 2024](https://www.ine.es/dyngs/Prensa/MNP2024.htm). Madrid: INE; noviembre de 2025.
