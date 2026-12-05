---
title: Modelos epidemiológicos (SIR)
desc: Cómo se usan las matemáticas para describir y prever una epidemia: el modelo SIR y sus variantes (SEIR, SIS, SIRS), sus ecuaciones en lenguaje llano, un ejemplo resuelto paso a paso, qué puede y qué no puede decirnos un modelo, y por qué las proyecciones no son profecías.
img: concep-modelos-epidemiologicos
img_alt: Curvas de susceptibles, infectados y recuperados de un modelo SIR
img_pie: En el modelo SIR, la curva de infectados sube, alcanza un pico y baja a medida que se agotan los susceptibles.
health: si
grupo: Dinámica de las infecciones
rel: conceptos-y-metodos/numero-reproductivo-basico-y-efectivo, conceptos-y-metodos/inmunidad-de-grupo, calculadoras/simulador-sir-de-una-epidemia, conceptos-y-metodos/cadena-de-transmision, vigilancia-y-control/medidas-no-farmacologicas, brotes-y-pandemias/pandemia-de-covid-19
---
**En resumen**

- **Qué mide:** Un modelo SIR divide a la población en **susceptibles (S)**, **infectados (I)** y **recuperados o retirados (R)** y describe cómo pasan de un grupo a otro. Sirve para entender la forma de una epidemia, estimar parámetros como el R0 y comparar escenarios de intervención.
- **Cómo se calcula:** Con dos parámetros: la tasa de transmisión **β** y la tasa de recuperación **γ** (1/duración de la infecciosidad). El cociente **R0 = β/γ** decide si hay epidemia (R0 > 1) o no.
- **Cómo se interpreta:** El pico llega cuando la proporción de susceptibles cae a **1/R0**; la epidemia se frena por agotamiento de susceptibles, pero sigue produciendo casos después del pico («sobrepaso»).
- **Errores frecuentes:** Tomar una proyección como una predicción, olvidar que los parámetros cambian con el comportamiento y las vacunas, e ignorar la incertidumbre (las bandas, no la línea central, son el mensaje).

## Qué es un modelo epidemiológico

Un **modelo** es una simplificación deliberada de la realidad que permite razonar con números. En epidemiología de las infecciones, los más usados son los **modelos compartimentales**, que agrupan a la población según su estado frente a la infección y describen, con ecuaciones, el paso entre estados. Son la traducción matemática de la [cadena de transmisión](../cadena-de-transmision/): un susceptible se infecta al contactar con un infectado, pasa un tiempo transmitiendo y después se recupera (o muere).

Los modelos tienen tres usos principales:

1. **Explicar**: por qué las epidemias suben, tienen un pico y bajan; por qué el [sarampión](../../enfermedades/sarampion/) volvía cada dos o tres años antes de la vacuna.
2. **Estimar**: obtener el [número reproductivo básico y efectivo](../numero-reproductivo-basico-y-efectivo/), el umbral de [inmunidad de grupo](../inmunidad-de-grupo/) o el efecto de una intervención a partir de los datos de vigilancia.
3. **Proyectar escenarios**: «si no hacemos nada», «si cerramos colegios», «si vacunamos al 70 %». No son predicciones de lo que va a ocurrir, sino respuestas a «¿qué pasaría si…?».

## Un poco de historia

| Año | Autor | Aportación |
|---|---|---|
| 1760 | Daniel Bernoulli | Primer modelo matemático de una enfermedad: estimó cuánto aumentaría la esperanza de vida la inoculación de la viruela |
| 1911 | Ronald Ross | Modelo de la malaria: mostró que no hace falta eliminar todos los mosquitos para interrumpir la transmisión |
| 1927 | Kermack y McKendrick | Formularon el modelo SIR y el teorema del umbral |
| 1991 | Anderson y May | *Infectious Diseases of Humans*, la obra de referencia moderna |
| 2020 | Múltiples grupos | Modelos de la [pandemia de COVID-19](../../brotes-y-pandemias/pandemia-de-covid-19/) que guiaron decisiones políticas en tiempo real |

## El modelo SIR

### Los compartimentos

- **S (susceptibles)**: personas que pueden infectarse.
- **I (infectados e infecciosos)**: personas que pueden transmitir.
- **R (recuperados o retirados)**: personas que ya no transmiten ni pueden reinfectarse (inmunes o fallecidas).

La población total es N = S + I + R, que se supone constante (sin nacimientos ni muertes por otras causas en el periodo estudiado).

### Las ecuaciones, en lenguaje llano

Cada día:

- **Nuevas infecciones** = β × S × I / N
- **Nuevas recuperaciones** = γ × I

Por tanto:

- Cambio en S = − β × S × I / N
- Cambio en I = + β × S × I / N − γ × I
- Cambio en R = + γ × I

**β** (beta) es la tasa de contactos efectivos: el número medio de contactos por día que transmitirían la infección si la otra persona fuera susceptible. **γ** (gamma) es la proporción de infectados que se recupera cada día; su inversa, **1/γ**, es la duración media del periodo infeccioso.

### Las tres reglas que se deducen

1. **Umbral epidémico.** Al principio casi todos son susceptibles (S ≈ N). Los infectados aumentan solo si β > γ, es decir, si **R0 = β/γ > 1**. Es el «teorema del umbral» de Kermack y McKendrick.
2. **Momento del pico.** Los infectados dejan de aumentar cuando la fracción de susceptibles cae por debajo de **1/R0**. En ese momento el número reproductivo efectivo vale Rt = R0 × S/N = 1.
3. **Tamaño final.** Sin intervenciones, la proporción de la población que acaba infectada (z) cumple la ecuación `z = 1 − e^(−R0 × z)`. Para R0 = 2, z ≈ 80 %; para R0 = 3, z ≈ 94 %. Este tamaño final **supera** el umbral de inmunidad de grupo (50 % y 67 %, respectivamente): la epidemia sigue generando casos después del pico. Es el fenómeno del **sobrepaso** (*overshoot*).

### Ejemplo resuelto paso a paso

**Ejemplo (inventado).** Una población cerrada de N = 10.000 personas recibe 10 casos importados de una infección con β = 0,3 contactos efectivos por día y un periodo infeccioso de 10 días (γ = 0,1).

**Paso 1. R0.** R0 = β/γ = 0,3 / 0,1 = **3**. Habrá epidemia.

**Paso 2. Primer día.**

| | Cálculo | Resultado |
|---|---|---|
| Nuevas infecciones | 0,3 × 9.990 × 10 / 10.000 | ≈ 3 |
| Recuperaciones | 0,1 × 10 | 1 |
| S al día 1 | 9.990 − 3 | 9.987 |
| I al día 1 | 10 + 3 − 1 | 12 |
| R al día 1 | 0 + 1 | 1 |

Repetir este cálculo día a día (lo que hace un ordenador, o el [simulador SIR de una epidemia](../../calculadoras/simulador-sir-de-una-epidemia/)) dibuja la curva completa.

**Paso 3. Crecimiento inicial.** Mientras S ≈ N, los infectados crecen a una tasa r = β − γ = 0,2 por día. El **tiempo de duplicación** es ln 2 / r = 0,693 / 0,2 ≈ **3,5 días**.

**Paso 4. Pico.** Llega cuando S/N = 1/3, es decir, cuando quedan unas 3.333 personas susceptibles. La prevalencia máxima de infectados se aproxima con `1 − 1/R0 − ln(R0)/R0` = 1 − 0,333 − 0,366 ≈ **30 %**: unas 3.000 personas infecciosas a la vez.

**Paso 5. Tamaño final.** z = 1 − e^(−3z) ≈ 0,94: unas **9.400 personas** infectadas al final, frente a las 6.667 que habrían bastado para alcanzar la inmunidad de grupo (umbral 1 − 1/3 = 67 %).

**Paso 6. Escenario con intervención.** Si las [medidas no farmacológicas](../../vigilancia-y-control/medidas-no-farmacologicas/) reducen β un 40 % (a 0,18), R pasa a 1,8: el pico es más bajo y más tardío («aplanar la curva») y el tamaño final baja a ≈ 73 %. Si además se vacuna antes al 50 % de la población con una vacuna que protege por completo, R efectivo = 1,8 × 0,5 = 0,9 < 1: no hay epidemia.

## Variantes del modelo

| Modelo | Compartimentos | Para qué infecciones | Qué añade |
|---|---|---|---|
| **SIR** | S → I → R | Sarampión, rubéola, varicela (inmunidad duradera) | El esqueleto básico |
| **SEIR** | S → E → I → R | COVID-19, gripe, ébola | Un periodo de latencia (E, expuestos) en el que la persona está infectada pero aún no transmite; retrasa la epidemia |
| **SIS** | S → I → S | Gonorrea, muchas infecciones bacterianas | Sin inmunidad tras la infección: la enfermedad puede hacerse endémica |
| **SIRS** | S → I → R → S | Gripe estacional, coronavirus estacionales, VRS | Inmunidad que se pierde con el tiempo: ondas recurrentes |
| **Vectoriales (Ross-Macdonald)** | Humanos y mosquitos | [Malaria](../../enfermedades/malaria/), [dengue](../../enfermedades/dengue/) | Dos poblaciones acopladas |

Además del tipo de compartimentos, los modelos se distinguen por su arquitectura:

- **Deterministas** (como el SIR clásico): con los mismos parámetros dan siempre el mismo resultado. Útiles para poblaciones grandes.
- **Estocásticos**: incorporan el azar; imprescindibles cuando hay pocos casos, porque un brote puede extinguirse por casualidad aunque R0 > 1.
- **Estructurados por edad o por contactos**: usan matrices de contacto (por ejemplo, las del estudio europeo POLYMOD de 2008) porque los niños se mezclan más entre ellos.
- **Basados en agentes**: simulan individuos uno a uno; detallados, pero con muchos supuestos.
- **De metapoblaciones y redes**: varias ciudades conectadas por viajes, o redes sexuales en el caso del [VIH](../../enfermedades/vih-y-sida/) o de la [mpox](../../enfermedades/mpox/).

## Cómo se interpreta un modelo

| Lo que dice el modelo | Cómo leerlo bien |
|---|---|
| «Si no se hace nada, habrá X muertes» | Es un escenario contrafactual. Si se actúa y no ocurre, el modelo **no** se ha equivocado: ha servido |
| Una curva central con bandas | Las bandas (intervalos de credibilidad) son tan importantes como la línea central |
| R0 = 3 | Es una propiedad del patógeno **en una población y un momento**, no una constante biológica |
| «El pico será dentro de tres semanas» | Muy sensible a cambios de β; más allá de 2-4 semanas, poco fiable |
| Varios modelos discrepan | Normal. Los **ensembles** (combinaciones de modelos) suelen predecir mejor que cada modelo por separado |

## Errores frecuentes de interpretación

**Cuidado con la interpretación**: un modelo es tan bueno como sus supuestos y sus datos. «Todos los modelos son erróneos, pero algunos son útiles», en la frase atribuida al estadístico George Box.

- **Confundir proyección con predicción.** El informe 9 del Imperial College de Londres (16 de marzo de 2020) estimó que, sin ninguna medida, la COVID-19 podría causar unas 510.000 muertes en el Reino Unido. Las medidas que se tomaron, en parte por ese informe, impidieron comprobarlo. Eso no lo convierte en una «predicción fallida».
- **Suponer mezcla homogénea.** El SIR básico supone que cualquiera puede contagiar a cualquiera. La realidad está estructurada en hogares, edades y redes; la heterogeneidad puede reducir el tamaño final y el umbral de inmunidad.
- **Olvidar el comportamiento.** Cuando la gente ve que suben los casos, cambia lo que hace; β no es fijo.
- **Ajustar a datos sesgados.** Los casos confirmados dependen de cuántas pruebas se hacen; por eso se prefieren hospitalizaciones, defunciones, [exceso de mortalidad](../exceso-de-mortalidad/) o la [vigilancia de aguas residuales](../../vigilancia-y-control/vigilancia-de-aguas-residuales/).

## Relación con otras medidas

- **[Periodo de incubación e intervalo serial](../periodo-de-incubacion-e-intervalo-serial/)**: necesarios para pasar de la tasa de crecimiento r a R (con un intervalo serial más largo, la misma r implica un R mayor).
- **[Curva epidémica](../../vigilancia-y-control/la-curva-epidemica/)**: los datos que el modelo intenta reproducir.

## Ejemplos reales

- **Malaria, 1911.** Ross demostró con su modelo que reducir los mosquitos por debajo de un umbral bastaba para interrumpir la transmisión, una idea que fundamenta el control vectorial.
- **COVID-19 en Europa, 2020.** Flaxman y colaboradores (*Nature*, 2020) usaron un modelo semimecanístico para estimar que las intervenciones no farmacológicas de la primavera de 2020 evitaron unos 3,1 millones de muertes en 11 países europeos hasta el 4 de mayo. La cifra depende del modelo y se ha debatido.
- **Previsiones en tiempo real.** El ECDC coordina desde noviembre de 2023 **RespiCast**, un centro europeo de previsión de enfermedades respiratorias que combina modelos de distintos equipos en un *ensemble* con horizontes de 1 a 4 semanas, y **RespiCompass**, para escenarios a más largo plazo, que en la temporada 2024-2025 modelizó la carga de COVID-19 y [gripe](../../enfermedades/gripe/) en mayores de 65 años. Su predecesor, el European COVID-19 Forecast Hub, mostró que el ensemble superaba a la mayoría de los modelos individuales (Sherratt y cols., *eLife*, 2023).

## Preguntas de examen típicas

**1. En un modelo SIR con β = 0,4/día y periodo infeccioso de 5 días, ¿cuál es el R0?** γ = 1/5 = 0,2; R0 = 0,4 / 0,2 = 2.

**2. ¿En qué momento alcanza el pico una epidemia SIR sin intervenciones?** Cuando la fracción de susceptibles es 1/R0 (Rt = 1). Para R0 = 2, cuando ha quedado susceptible la mitad de la población.

**3. ¿Qué modelo elegiría para una infección que no deja inmunidad, como la gonorrea?** Un modelo SIS, en el que los recuperados vuelven a ser susceptibles; tiende a un equilibrio endémico.

## Fuentes

1. Kermack WO, McKendrick AG. A contribution to the mathematical theory of epidemics. *Proc R Soc Lond A*. 1927;115(772):700-721.
2. Anderson RM, May RM. *Infectious Diseases of Humans: Dynamics and Control*. Oxford: Oxford University Press; 1991.
3. Vynnycky E, White RG. *An Introduction to Infectious Disease Modelling*. Oxford: Oxford University Press; 2010.
4. Celentano DD, Szklo M. *Gordis Epidemiology*. 7.ª ed. Filadelfia: Elsevier; 2024.
5. Ferguson NM, Laydon D, Nedjati-Gilani G, et al. Report 9: Impact of non-pharmaceutical interventions (NPIs) to reduce COVID-19 mortality and healthcare demand. Londres: Imperial College COVID-19 Response Team; 16 de marzo de 2020.
6. Flaxman S, Mishra S, Gandy A, et al. Estimating the effects of non-pharmaceutical interventions on COVID-19 in Europe. *Nature*. 2020;584:257-261.
7. Sherratt K, Gruson H, et al. [Predictive performance of multi-model ensemble forecasts of COVID-19 across European nations](https://www.ncbi.nlm.nih.gov/pmc/articles/PMC10238088/). *eLife*. 2023;12:e81916.
8. European Centre for Disease Prevention and Control. [The European Respiratory Diseases Forecasting Hub (RespiCast)](https://ecdc.europa.eu/en/publications-data/european-respiratory-diseases-forecasting-hub-respicast). Estocolmo: ECDC; lanzado en noviembre de 2023.
9. European Centre for Disease Prevention and Control. [RespiCompass: European Respiratory Diseases Scenario Modelling Hub, ronda de escenarios 2024-2025](https://respicompass.ecdc.europa.eu/background). Estocolmo: ECDC; 2024.
