---
title: Calculadora de inmunidad de grupo
desc: Calcula qué proporción de la población debe ser inmune para frenar la transmisión de una infección a partir de su R0, y qué cobertura de vacunación hace falta según la efectividad de la vacuna. Con fórmulas, ejemplos y límites.
img: calcul-calculadora-de-inmunidad-de
img_alt: Ilustración de la OMS sobre la inmunidad de grupo
img_pie: Cuando hay suficientes personas inmunes, las cadenas de transmisión se cortan antes de llegar a quien no puede vacunarse.
health: si
grupo: Herramientas
rel: conceptos-y-metodos/inmunidad-de-grupo, conceptos-y-metodos/numero-reproductivo-basico-y-efectivo, vacunas/eficacia-y-efectividad-vacunal, calculadoras/simulador-sir-de-una-epidemia, enfermedades/sarampion
---
**En resumen**

- **Para qué sirve:** Para estimar el **umbral de inmunidad de grupo** (la proporción de inmunes que hace que cada caso contagie, de media, a menos de una persona) y la **cobertura de vacunación crítica** necesaria para alcanzarlo.
- **Qué datos necesitas:** El [número reproductivo básico (R0)](../../conceptos-y-metodos/numero-reproductivo-basico-y-efectivo/) de la infección y, para la cobertura, la [efectividad de la vacuna](../../vacunas/eficacia-y-efectividad-vacunal/) frente a la infección.
- **Cómo leer el resultado:** Un porcentaje. Por encima de él, los brotes tienden a apagarse solos; por debajo, pueden crecer.
- **Cuidado con:** Es una media para una población que se mezcla al azar. Las bolsas de personas no vacunadas pueden tener brotes aunque la cobertura nacional supere el umbral.

## Para qué sirve

La [inmunidad de grupo](../../conceptos-y-metodos/inmunidad-de-grupo/) (o inmunidad colectiva) es la protección indirecta que reciben las personas susceptibles cuando a su alrededor hay suficientes inmunes. Protege a quien no puede vacunarse (lactantes pequeños, personas con inmunodepresión). Esta calculadora traduce la idea en un número que orienta objetivos como el 95 % con dos dosis que la OMS fija para el [sarampión](../../enfermedades/sarampion/).

## Fórmulas

Si cada caso genera R0 casos en una población totalmente susceptible, en una población con una proporción p de inmunes genera R = R0 · (1 − p). La transmisión deja de crecer cuando R < 1, es decir:

- **Umbral de inmunidad de grupo:** HIT = 1 − 1/R0
- **Cobertura de vacunación crítica:** Vc = (1 − 1/R0) / E, donde E es la efectividad de la vacuna frente a la infección (de 0 a 1).

Si Vc sale mayor que 1 (más del 100 %), **la vacuna sola no puede alcanzar el umbral**, por mucha cobertura que se logre.

## Datos que necesitas

| Infección | R0 orientativo | Umbral (1 − 1/R0) |
|---|---|---|
| Sarampión | 12-18 | 92-94 % |
| [Tos ferina](../../enfermedades/tos-ferina/) | 12-17 | 92-94 % |
| Difteria | 6-7 | 83-86 % |
| [Rubéola](../../enfermedades/rubeola/) | 6-7 | 83-86 % |
| [Poliomielitis](../../enfermedades/poliomielitis/) | 5-7 | 80-86 % |
| Viruela | 5-7 | 80-86 % |
| [Parotiditis](../../enfermedades/parotiditis/) | 4-7 | 75-86 % |
| [Gripe](../../enfermedades/gripe/) estacional | 1,2-1,5 | 17-33 % |

Valores clásicos recogidos por Fine y colaboradores (2011) y Anderson y May (1991). El R0 **no es una constante biológica**: depende de los contactos de cada población; una revisión sistemática del sarampión (Guerra y cols., 2017) halló estimaciones muy dispersas.

## Ejemplo resuelto

**Ejemplo 1** (sarampión): R0 = 15 y efectividad de dos dosis de triple vírica E = 0,97.

1. HIT = 1 − 1/15 = 1 − 0,067 = **0,933 (93,3 %)**.
2. Vc = 0,933 / 0,97 = **0,962**: hay que vacunar con dos dosis a más del **96 %**.

**Ejemplo 2** (inventado): una infección respiratoria con R0 = 3 y una vacuna con efectividad del 70 % frente a la infección.

1. HIT = 1 − 1/3 = 0,667.
2. Vc = 0,667 / 0,70 = **0,95**: haría falta vacunar al 95 % de toda la población.
3. Si la variante sube el R0 a 5: HIT = 0,80 y Vc = 0,80 / 0,70 = **1,14**. **Imposible** solo con esa vacuna: hay que combinarla con otras medidas y centrar el objetivo en evitar casos graves.

Es lo que ocurrió con la [COVID-19](../../enfermedades/covid-19/): con variantes más transmisibles y una protección frente a la infección que decae, el objetivo pasó a proteger a las personas de más riesgo.

## Cómo leer el resultado

| Situación | Qué esperar |
|---|---|
| Inmunes muy por encima del umbral | Casos importados aislados, brotes pequeños que se apagan |
| Inmunes cerca del umbral | Brotes de tamaño variable, sobre todo en grupos con menor cobertura |
| Inmunes por debajo del umbral | Transmisión sostenida y riesgo de que la infección vuelva a ser endémica |

El caso del sarampión en Europa lo ilustra. En 2024 la región europea de la OMS notificó **127 350 casos**, la cifra más alta desde 1997 (OMS Europa y UNICEF, marzo de 2025). España confirmó **227 casos** en 2024 (RENAVE) y, con los datos de ese año, la comisión regional de verificación de la OMS consideró en **enero de 2026** que se había restablecido la transmisión endémica en España, el Reino Unido, Austria y otros tres países, que perdieron su estatus de eliminación. Las bolsas de susceptibles bastan para sostener cadenas de transmisión aunque la cobertura media sea alta. Ver [por qué vuelve el sarampión](../../preguntas-frecuentes/por-que-vuelve-el-sarampion/) y la [vacuna triple vírica](../../vacunas/vacuna-triple-virica/).

## Limitaciones

- **Mezcla homogénea**: la fórmula supone que todos se relacionan con todos al azar. Si los no vacunados se agrupan (un colegio, un barrio, una comunidad religiosa), el umbral local real es más alto.
- **Efectividad frente a la infección, no frente a la enfermedad**: muchas vacunas protegen más contra la enfermedad grave que contra la infección y la transmisión; usar la eficacia clínica sobrestima la protección indirecta.
- **Inmunidad que decae**: si la protección se pierde con el tiempo (tos ferina, COVID-19), el porcentaje de inmunes reales es menor que la cobertura.
- **No es una estrategia para «dejar correr» una infección**: como muestra el [simulador SIR](../simulador-sir-de-una-epidemia/), una epidemia sin control sobrepasa el umbral y acaba infectando a muchas más personas.

**Cuidado con la interpretación**: alcanzar el umbral no significa riesgo cero. Los brotes siguen apareciendo, aunque tienden a extinguirse. La [erradicación de la viruela](../../brotes-y-pandemias/erradicacion-de-la-viruela/) se logró combinando vacunación con vigilancia y [estudio de contactos](../../vigilancia-y-control/estudio-de-contactos/), no solo con coberturas.

## Fuentes

1. Fine P, Eames K, Heymann DL. «Herd immunity»: a rough guide. *Clin Infect Dis*. 2011;52(7):911-916.
2. Anderson RM, May RM. *Infectious Diseases of Humans: Dynamics and Control*. Oxford University Press; 1991.
3. Guerra FM, Bolotin S, Lim G, et al. The basic reproduction number (R0) of measles: a systematic review. *Lancet Infect Dis*. 2017;17(12):e420-e428.
4. OMS Europa y UNICEF. [European Region reports highest number of measles cases in more than 25 years](https://www.who.int/europe/news/item/13-03-2025-european-region-reports-highest-number-of-measles-cases-in-more-than-25-years---unicef--who-europe). 13 de marzo de 2025.
5. Centro Nacional de Epidemiología (ISCIII). [Informe anual de vigilancia de sarampión y rubéola en España, 2024](https://cne.isciii.es/documents/d/cne/informe_sar-rub_2024_vf). RENAVE; 2025.
6. Ministerio de Sanidad. [Sanidad reforzará la estrategia nacional para recuperar la eliminación del sarampión](https://www.lamoncloa.gob.es/serviciosdeprensa/notasprensa/sanidad14/paginas/2026/270126-sanidad-eliminacion-sarampion.aspx). Nota de prensa, 27 de enero de 2026.
7. Celentano DD, Szklo M. *Gordis Epidemiology*. 7.ª ed. Elsevier; 2024.
