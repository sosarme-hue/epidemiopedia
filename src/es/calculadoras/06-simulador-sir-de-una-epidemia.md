---
title: Simulador SIR de una epidemia
desc: Simula cómo crece, alcanza su pico y se apaga una epidemia con el modelo SIR. Cambia el R0, la duración del periodo infeccioso o la proporción de inmunes y observa qué pasa con el pico y con el total de infectados.
img: calcul-simulador-sir-de-una-epidem
img_alt: Hoja de cálculo con un modelo epidémico SIR
img_pie: El modelo SIR reparte a la población en tres compartimentos y sigue su evolución día a día.
health: si
grupo: Herramientas
rel: conceptos-y-metodos/modelos-epidemiologicos, conceptos-y-metodos/numero-reproductivo-basico-y-efectivo, calculadoras/calculadora-de-inmunidad-de-grupo, vigilancia-y-control/la-curva-epidemica, vigilancia-y-control/medidas-no-farmacologicas
---
**En resumen**

- **Para qué sirve:** Para ver, con un modelo sencillo, cómo evoluciona una epidemia de una infección que deja inmunidad, y cómo cambian el pico y el tamaño final si cambia la transmisión.
- **Qué datos necesitas:** Tamaño de la población, número inicial de infectados, el [número reproductivo básico (R0)](../../conceptos-y-metodos/numero-reproductivo-basico-y-efectivo/), la duración media del periodo infeccioso y, si quieres, la proporción ya inmune al principio.
- **Cómo leer el resultado:** Tres curvas: susceptibles (S), infectados (I) y recuperados (R). Fíjate en la altura y la fecha del pico de I y en el porcentaje final de R.
- **Cuidado con:** Es un modelo didáctico, no una predicción. Supone una población homogénea que se mezcla al azar, sin cambios de conducta ni pérdida de inmunidad.

## Para qué sirve

El modelo **SIR** (susceptibles, infectados, recuperados) es el punto de partida de los [modelos epidemiológicos](../../conceptos-y-metodos/modelos-epidemiologicos/). Lo formularon Kermack y McKendrick en 1927 y explica tres ideas que la pandemia de [COVID-19](../../enfermedades/covid-19/) hizo populares: por qué una epidemia crece de forma exponencial al principio, por qué alcanza un pico aunque nadie haga nada y por qué **«aplanar la curva»** reduce mucho la presión sobre los hospitales.

## Fórmulas

La población (N) se reparte en tres compartimentos. Cada día:

- dS/dt = −β · S · I / N
- dI/dt = β · S · I / N − γ · I
- dR/dt = γ · I

| Parámetro | Qué significa | Cómo se obtiene |
|---|---|---|
| β (beta) | Tasa de contactos que transmiten la infección por persona y día | β = R0 · γ |
| γ (gamma) | Tasa de recuperación | γ = 1 / duración media del periodo infeccioso (días) |
| R0 | Casos secundarios por caso en una población totalmente susceptible | R0 = β / γ |
| Rt | Número reproductivo efectivo en el día t | Rt = R0 · S(t) / N |

Tres resultados del modelo que conviene saber:

- **La epidemia crece mientras Rt > 1.** El pico de infectados llega cuando la proporción de susceptibles cae a **1/R0**, que es exactamente el umbral de [inmunidad de grupo](../../conceptos-y-metodos/inmunidad-de-grupo/) (1 − 1/R0 de inmunes).
- **Proporción máxima de infectados a la vez** (con pocos casos iniciales): i_máx = 1 − (1 + ln R0) / R0.
- **Tamaño final** (proporción que acaba infectada, r): se obtiene resolviendo r = 1 − e^(−R0 · r). No tiene solución con lápiz y papel; el simulador la calcula.

## Datos que necesitas

| Dato | Ejemplo | Comentario |
|---|---|---|
| Población (N) | 100 000 | Una ciudad mediana |
| Infectados iniciales | 10 | Basta con unos pocos |
| R0 | 2,5 | Gripe pandémica o SARS-CoV-2 ancestral, de forma orientativa |
| Periodo infeccioso medio | 5 días | Ver [periodo de incubación e intervalo serial](../../conceptos-y-metodos/periodo-de-incubacion-e-intervalo-serial/) |
| Inmunes al inicio (%) | 0 | Por vacunación o infección previa |

## Ejemplo resuelto

**Ejemplo** (datos inventados): N = 100 000, 10 infectados iniciales, R0 = 2,5 y periodo infeccioso de 5 días.

1. γ = 1/5 = 0,2 por día.
2. β = R0 · γ = 2,5 · 0,2 = 0,5 por día.
3. El pico llega cuando S/N = 1/2,5 = 0,40, es decir, cuando el 60 % ya está infectado o recuperado.
4. i_máx = 1 − (1 + ln 2,5) / 2,5 = 1 − (1 + 0,916) / 2,5 = 1 − 0,766 = **0,234**: unas **23 400 personas infectadas a la vez**, hacia el **día 32**.
5. Tamaño final: resolviendo r = 1 − e^(−2,5 r) se obtiene **r ≈ 0,89**: casi el **89 %** de la población acaba infectada.

Ahora supongamos que [medidas no farmacológicas](../../vigilancia-y-control/medidas-no-farmacologicas/) reducen los contactos a la mitad desde el principio (R efectivo de 1,25):

| Escenario | Pico de infectados simultáneos | Día del pico | Infectados al final |
|---|---|---|---|
| R0 = 2,5 | ≈ 23 400 (23 %) | ≈ 32 | ≈ 89 % |
| R = 1,25 | ≈ 2 200 (2 %) | ≈ 137 | ≈ 37 % |

El pico es **diez veces más bajo** y llega cuatro meses más tarde: eso es aplanar la curva, y da tiempo a vacunar.

**Importante**: en el primer escenario la epidemia «sobrepasa» el umbral de inmunidad de grupo (60 %) y termina infectando al 89 %. Ese **exceso (overshoot)** se debe a los muchos infectados que siguen contagiando tras el pico. Por eso dejar correr una infección para «llegar a la inmunidad de grupo» cuesta muchas más infecciones de las que indica el umbral.

## Tamaño final según el R0

| R0 | Pico de infectados simultáneos | Proporción que acaba infectada |
|---|---|---|
| 1,3 | 3 % | 42 % |
| 1,5 | 6 % | 58 % |
| 2 | 15 % | 80 % |
| 3 | 30 % | 94 % |
| 4 | 40 % | 98 % |

Valores calculados con el modelo SIR básico sin inmunes iniciales.

## Cómo leer el resultado

- La **curva I** recuerda a la [curva epidémica](../../vigilancia-y-control/la-curva-epidemica/), pero cuenta infectados activos, no casos nuevos (ver [incidencia y prevalencia](../../conceptos-y-metodos/incidencia-y-prevalencia/)).
- Si subes el porcentaje de **inmunes iniciales** por encima de 1 − 1/R0, la epidemia no despega: es la lógica de la [calculadora de inmunidad de grupo](../calculadora-de-inmunidad-de-grupo/).
- Un R0 cercano a 1 produce epidemias lentas y largas; uno alto, epidemias explosivas como las del [sarampión](../../enfermedades/sarampion/) en poblaciones no vacunadas. Cuando las coberturas bajan, los susceptibles se acumulan: en 2024 la región europea de la OMS notificó 127 350 casos, el doble que en 2023 y la cifra más alta desde 1997 (OMS Europa y UNICEF, 2025).

## Limitaciones

- **Mezcla homogénea**: en la realidad hay edades, hogares, escuelas y redes que el SIR ignora.
- **Sin latencia**: no incluye el periodo de incubación no contagioso; el modelo SEIR añade el compartimento E (expuestos) y retrasa el pico.
- **Inmunidad permanente**: no sirve para infecciones que reinfectan con frecuencia (modelos SIRS o SIS).
- **Parámetros fijos**: en la realidad cambian la conducta, las vacunas y las variantes.

Los modelos que usan el ECDC o el Centro Nacional de Epidemiología son mucho más complejos y se presentan como escenarios, no como profecías. Ver también la [vigilancia epidemiológica](../../vigilancia-y-control/vigilancia-epidemiologica/) y la [preparación ante pandemias](../../vigilancia-y-control/preparacion-ante-pandemias/).

## Fuentes

1. Kermack WO, McKendrick AG. A contribution to the mathematical theory of epidemics. *Proc R Soc Lond A*. 1927;115(772):700-721.
2. Anderson RM, May RM. *Infectious Diseases of Humans: Dynamics and Control*. Oxford University Press; 1991.
3. Vynnycky E, White RG. *An Introduction to Infectious Disease Modelling*. Oxford University Press; 2010.
4. Celentano DD, Szklo M. *Gordis Epidemiology*. 7.ª ed. Elsevier; 2024.
5. OMS Europa y UNICEF. [European Region reports highest number of measles cases in more than 25 years](https://www.who.int/europe/news/item/13-03-2025-european-region-reports-highest-number-of-measles-cases-in-more-than-25-years---unicef--who-europe). 13 de marzo de 2025.
