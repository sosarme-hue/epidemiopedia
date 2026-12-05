---
title: Periodo de incubación e intervalo serial
desc: Los relojes de una infección: periodo de incubación, periodo de latencia, tiempo de generación e intervalo serial. Qué son, cómo se calculan, valores en sarampión, gripe, COVID-19 o ébola y para qué sirven en cuarentenas e investigación de brotes.
img: concep-periodo-de-incubacion-e-int
img_alt: Termómetro clínico antiguo
img_pie: Conocer los tiempos de una infección permite saber cuándo se produjo el contagio y cuánto debe durar una cuarentena.
health: si
grupo: Dinámica de las infecciones
rel: conceptos-y-metodos/numero-reproductivo-basico-y-efectivo, conceptos-y-metodos/historia-natural-de-la-enfermedad, vigilancia-y-control/la-curva-epidemica, vigilancia-y-control/aislamiento-y-cuarentena, vigilancia-y-control/investigacion-de-un-brote-paso-a-paso, conceptos-y-metodos/cadena-de-transmision
---
**En resumen**

- **Qué mide:** El **periodo de incubación** es el tiempo entre la infección y la aparición de los síntomas en una persona. El **intervalo serial** es el tiempo entre el inicio de síntomas de un caso y el de la persona a la que contagia.
- **Cómo se calcula:** El periodo de incubación, con personas cuya fecha de exposición se conoce (brotes de fuente común, viajeros); el intervalo serial, con parejas de casos primario y secundario. Ambos se describen con una distribución: mediana, rango y percentiles.
- **Cómo se interpreta:** El percentil alto de la incubación fija la duración de la cuarentena; la mediana ayuda a datar la exposición en un brote; el intervalo serial, junto con R, marca la velocidad de la epidemia.
- **Errores frecuentes:** Confundir incubación con latencia, usar solo la media cuando la distribución es asimétrica y olvidar que en muchas infecciones se contagia antes de tener síntomas.

## Los relojes de una infección

Desde que una persona se infecta hasta que contagia a otra pasan varias cosas, y cada una tiene su propio reloj. Encajan con las etapas de la [historia natural de la enfermedad](../historia-natural-de-la-enfermedad/):

| Intervalo | Desde | Hasta | Se observa |
|---|---|---|---|
| **Periodo de incubación** | Infección | Inicio de síntomas | En una persona |
| **Periodo de latencia** | Infección | Inicio de la contagiosidad | En una persona (difícil de medir) |
| **Periodo infeccioso** | Inicio de la contagiosidad | Fin de la contagiosidad | En una persona |
| **Tiempo de generación** | Infección del caso primario | Infección del caso secundario | En una pareja (casi nunca observable) |
| **Intervalo serial** | Síntomas del caso primario | Síntomas del caso secundario | En una pareja (observable) |

La clave está en la relación entre **latencia e incubación**:

- Si la **latencia es más larga que la incubación**, la persona empieza a contagiar después de tener síntomas. Es lo que ocurría con el [SARS de 2003](../../brotes-y-pandemias/sars-2003/) o con el ébola: aislar a los casos sintomáticos basta en gran parte para controlar el brote.
- Si la **latencia es más corta que la incubación**, hay **transmisión presintomática**, como en la [gripe](../../enfermedades/gripe/) o la [COVID-19](../../enfermedades/covid-19/). Aislar solo a los sintomáticos llega tarde y hacen falta cuarentena de contactos y otras medidas.

Fraser y colaboradores (*PNAS*, 2004) mostraron que la controlabilidad de un brote depende de dos números: el [R0](../numero-reproductivo-basico-y-efectivo/) y la **proporción de transmisión que ocurre antes de los síntomas**.

## Cómo se describe el periodo de incubación

El periodo de incubación varía de una persona a otra según la dosis infectante, la vía de entrada y el estado inmunitario. Su distribución suele ser **asimétrica hacia la derecha**: la mayoría enferma pronto y unos pocos tardan mucho. Philip Sartwell (1950) observó que sigue a menudo una **distribución logarítmico-normal**, y desde entonces se resume con:

- **Mediana**: el tiempo en que ha enfermado la mitad de los infectados.
- **Rango o percentiles extremos** (por ejemplo, el percentil 95 o 99): el tiempo dentro del cual enferma casi todo el mundo.

Se estima con personas cuya **exposición tiene fecha conocida** (un banquete, un vuelo, un viaje corto), restando esa fecha a la de inicio de síntomas.

## Valores orientativos

| Infección | Periodo de incubación habitual (rango) | Intervalo serial aproximado |
|---|---|---|
| Intoxicación por toxina de *S. aureus* | 30 minutos-8 horas | — |
| Norovirus | 12-48 horas | — |
| [Salmonelosis](../../enfermedades/salmonelosis/) | 6-72 horas | — |
| Cólera | 12 horas-5 días | — |
| Gripe | 1-4 días (≈ 2) | ≈ 3 días |
| COVID-19, variante original | Mediana ≈ 5 días; 97,5 % antes de 11,5 días | ≈ 4 días |
| COVID-19, ómicron | Media ≈ 3,4 días | Más corto |
| [Sarampión](../../enfermedades/sarampion/) | ≈ 10-12 días hasta la fiebre; ≈ 14 hasta el exantema (7-21) | ≈ 11-12 días |
| Varicela | 14-16 días (10-21) | — |
| [Mpox](../../enfermedades/mpox/) | Suele ser menos de una semana (1-21 días) | — |
| [Enfermedad por el virus del Ébola](../../enfermedades/enfermedad-por-el-virus-del-ebola/) | 2-21 días | ≈ 15 días |
| Hepatitis A | ≈ 28 días (15-50) | — |
| Listeriosis invasiva | Días a semanas (hasta unos 70 días) | — |
| Rabia | Habitualmente 1-3 meses (de días a más de un año) | — |

Valores **orientativos**, redondeados, a partir de manuales de referencia y estudios citados en las fuentes (Lauer y cols., 2020, para la COVID-19 original; Wu y cols., 2022, para ómicron; Equipo de Respuesta al Ébola de la OMS, 2014; OMS y ECDC para mpox). Para decisiones de salud pública hay que usar siempre el protocolo vigente de la [RENAVE](../../guias-y-recursos/centro-nacional-de-epidemiologia-y-renave/) o del organismo correspondiente.

La incubación larga del sarampión tiene consecuencias prácticas ahora que el virus ha vuelto a Europa (el ECDC contabilizó **35.212 casos en la UE/EEE en 2024**): un contacto susceptible puede enfermar hasta unas tres semanas después de la exposición, y durante ese tiempo hay que vigilarlo.

## Para qué sirve el periodo de incubación

1. **Fijar la duración de la cuarentena** de los contactos: se usa el percentil alto (o el máximo) de la incubación. Por eso la cuarentena de los contactos de ébola es de **21 días** (ver [aislamiento y cuarentena](../../vigilancia-y-control/aislamiento-y-cuarentena/)).
2. **Declarar el fin de un brote**: la OMS da por terminado un brote de ébola tras **42 días** (dos periodos máximos de incubación) sin casos nuevos.
3. **Datar la exposición** en un brote de fuente común a partir de la [curva epidémica](../../vigilancia-y-control/la-curva-epidemica/).
4. **Orientar el agente causal**: una gastroenteritis que aparece a las 2-4 horas de comer sugiere una toxina preformada, no una infección.
5. **Definir caso** y ventana de exposición en las encuestas de la [investigación de un brote](../../vigilancia-y-control/investigacion-de-un-brote-paso-a-paso/) y del [estudio de contactos](../../vigilancia-y-control/estudio-de-contactos/).
6. **Clínica del viajero**: una fiebre semanas después de volver de una zona con malaria sigue siendo compatible con malaria.

### Ejemplo numérico resuelto: datar la exposición

**Ejemplo (datos inventados).** En una boda se produce un brote de gastroenteritis. Se sospecha un agente con incubación **mínima de 6 horas, mediana de 20 horas y máxima de 72 horas**. Los síntomas empiezan así:

- Primer caso: día 2 a las 10:00.
- Pico de casos: día 2 a las 22:00.
- Último caso: día 4 a las 20:00.

Ventana probable de exposición:

1. **Por el pico**: 22:00 del día 2 − 20 horas = **02:00 del día 2**.
2. **Por el primer caso**: 10:00 del día 2 − 6 horas = **04:00 del día 2** (la exposición fue antes).
3. **Por el último caso**: 20:00 del día 4 − 72 horas = **20:00 del día 1** (la exposición fue después).

La exposición se sitúa entre las 20:00 del día 1 y las 04:00 del día 2: encaja con la **cena de la boda, servida a las 21:00 del día 1**, y no con la comida del día anterior. Es la lógica temporal de toda investigación de brote desde que [John Snow](../../personajes/john-snow/) relacionó los casos del [cólera de Broad Street](../../brotes-y-pandemias/el-colera-de-broad-street-1854/) con una exposición común.

## El intervalo serial

El **tiempo de generación** (de infección a infección) es el que determina la velocidad de una epidemia, pero casi nunca se observa, porque no sabemos cuándo se infectó cada persona. Por eso se usa su aproximación observable: el **intervalo serial**, entre el inicio de síntomas de un caso y el de su caso secundario.

- Tienen la **misma media** si la incubación del primario y del secundario sigue la misma distribución, pero el intervalo serial es **más variable**.
- Puede ser **negativo**: si el caso secundario tiene una incubación más corta que el tiempo que tardó el primario en tener síntomas, enferma antes que quien le contagió. Es una señal de **transmisión presintomática**. En una serie de 468 parejas de COVID-19 en China (Du y cols., *Emerg Infect Dis*, 2020), el intervalo serial medio fue de unos 4 días y en el 12,6 % de las parejas fue negativo.

### Ejemplo numérico resuelto: intervalo serial

**Ejemplo (datos inventados).** En el estudio de contactos de una infección respiratoria se identifican 8 parejas de caso primario y secundario. Diferencias entre fechas de inicio de síntomas (días): 3, 5, 4, −1, 6, 2, 4, 5.

1. Suma: 3 + 5 + 4 − 1 + 6 + 2 + 4 + 5 = **28**.
2. Media: 28 / 8 = **3,5 días**.
3. Mediana (valores ordenados −1, 2, 3, 4, 4, 5, 5, 6): (4 + 4) / 2 = **4 días**.
4. Una pareja con intervalo negativo: **hay transmisión presintomática**.

Si en esa epidemia los casos crecen un 10 % al día (r = 0,095), con un intervalo serial de 3,5 días: R ≈ e^(0,095 × 3,5) ≈ **1,39**. Con un intervalo de 7 días, el mismo crecimiento implicaría R ≈ 1,95. Por eso **la elección del intervalo serial cambia la estimación de Rt** (ver número reproductivo) y por eso es un parámetro clave en los [modelos epidemiológicos](../modelos-epidemiologicos/).

## Errores frecuentes de interpretación

**Cuidado con la interpretación** de frases como «el periodo de incubación es de 14 días»: puede referirse a la mediana, a la media, al percentil 95 o al máximo observado, y no es lo mismo.

- **Incubación no es latencia.** Que una persona no tenga síntomas no significa que no contagie.
- **La media engaña en distribuciones asimétricas**: unos pocos casos tardíos la estiran. Mejor mediana y percentiles.
- **Los valores cambian**: con nuevas variantes (ómicron acortó la incubación de la COVID-19), con la dosis o con la vía de entrada.
- **El intervalo serial depende del contexto**: si los casos se aíslan pronto, se acorta porque se eliminan las transmisiones tardías.

## Relación con otras medidas

- Con el **número reproductivo**: R dice cuántos; el intervalo serial, cada cuánto. Con el mismo R = 2, una infección con intervalo serial de 3 días duplica sus casos mucho antes que otra con un intervalo de unos 15 días, como el ébola.
- Con la **curva epidémica**: su forma depende de la distribución de la incubación (brote de fuente común) o del intervalo serial (brote propagado).

## Preguntas de examen típicas

**1. ¿Qué intervalo se utiliza para fijar la duración de la cuarentena de los contactos?**
El **periodo de incubación máximo** (o un percentil alto, como el 95 o el 99).

**2. ¿Qué indica un intervalo serial negativo en una pareja de casos?**
Que el caso secundario empezó con síntomas antes que el primario: **transmisión presintomática**.

**3. En un brote de fuente común, el pico de casos se produce a las 20:00 y la mediana de incubación del agente es de 12 horas. ¿Cuándo fue la exposición más probable?**
Hacia las **08:00 del mismo día** (20:00 − 12 horas).

## Fuentes

1. Celentano DD, Szklo M. *Gordis Epidemiology*. 7.ª ed. Filadelfia: Elsevier; 2024.
2. European Centre for Disease Prevention and Control. [Measles. Annual Epidemiological Report for 2024](https://www.ecdc.europa.eu/en/publications-data/measles-annual-epidemiological-report-2024). Estocolmo: ECDC; 2025.
3. Organización Mundial de la Salud. [Mpox. Nota descriptiva](https://www.who.int/news-room/fact-sheets/detail/mpox). Consultada en diciembre de 2026.
4. Sartwell PE. The distribution of incubation periods of infectious disease. *Am J Hyg*. 1950;51(3):310-318.
5. Lauer SA, Grantz KH, Bi Q, et al. The incubation period of coronavirus disease 2019 (COVID-19) from publicly reported confirmed cases: estimation and application. *Ann Intern Med*. 2020;172(9):577-582.
6. Wu Y, Kang L, Guo Z, Liu J, Liu M, Liang W. Incubation period of COVID-19 caused by unique SARS-CoV-2 strains: a systematic review and meta-analysis. *JAMA Netw Open*. 2022;5(8):e2228008.
7. Du Z, Xu X, Wu Y, Wang L, Cowling BJ, Meyers LA. Serial interval of COVID-19 among publicly reported confirmed cases. *Emerg Infect Dis*. 2020;26(6):1341-1343.
8. Fraser C, Riley S, Anderson RM, Ferguson NM. Factors that make an infectious disease outbreak controllable. *Proc Natl Acad Sci USA*. 2004;101(16):6146-6151.
9. WHO Ebola Response Team. Ebola virus disease in West Africa: the first 9 months of the epidemic and forward projections. *N Engl J Med*. 2014;371(16):1481-1495.
10. Heymann DL, ed. *Control of Communicable Diseases Manual*. 21.ª ed. Washington: American Public Health Association; 2022.
