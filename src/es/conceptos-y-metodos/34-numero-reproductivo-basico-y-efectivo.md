---
title: Número reproductivo básico (R0) y efectivo
desc: Cuántas personas contagia, de media, cada caso: qué son el R0 y el número reproductivo efectivo (Rt), cómo se calculan, qué valores tienen el sarampión, la gripe o la COVID-19, su relación con la inmunidad de grupo y los errores al leerlos en prensa.
img: concep-numero-reproductivo-basico-
img_alt: Esquema de compartimentos de un modelo epidemiológico
img_pie: Si cada caso contagia de media a más de una persona, la epidemia crece; si a menos de una, se apaga.
health: si
grupo: Dinámica de las infecciones
rel: conceptos-y-metodos/inmunidad-de-grupo, conceptos-y-metodos/modelos-epidemiologicos, conceptos-y-metodos/periodo-de-incubacion-e-intervalo-serial, calculadoras/simulador-sir-de-una-epidemia, calculadoras/calculadora-de-inmunidad-de-grupo, vigilancia-y-control/medidas-no-farmacologicas
---
**En resumen**

- **Qué mide:** El **R0** es el número medio de casos secundarios que produce un caso típico en una población totalmente susceptible y sin medidas de control. El **número reproductivo efectivo (Re o Rt)** es ese mismo promedio en las condiciones reales de un momento dado, con inmunidad y medidas.
- **Cómo se calcula:** De forma simplificada, R0 = probabilidad de transmisión por contacto × contactos por unidad de tiempo × duración del periodo infeccioso. Rt se estima a partir de la curva de casos y del intervalo serial.
- **Cómo se interpreta:** Con R > 1 la epidemia crece; con R = 1 se mantiene estable; con R < 1 se apaga. El umbral de inmunidad de grupo es 1 − 1/R0.
- **Errores frecuentes:** Creer que R0 es una constante biológica del microorganismo, confundirlo con la gravedad y leer un Rt nacional como si valiera para cada barrio.

## Qué son R0 y Rt

El **número reproductivo básico (R0)**, que se lee «erre cero», responde a una pregunta sencilla: **si una persona infectada entra en una población en la que nadie es inmune y nadie hace nada para evitarlo, ¿a cuántas personas contagiará de media?** Es una medida del potencial de transmisión de una infección en una población concreta.

En cuanto la epidemia avanza, la situación cambia: parte de la población ya es inmune (por infección previa o por vacunación), la gente modifica su conducta y se aplican medidas de control. El **número reproductivo efectivo** (Re, o Rt cuando se estima día a día) es el número medio de casos secundarios por caso **en las condiciones de ese momento**.

| | R0 | Rt (o Re) |
|---|---|---|
| Población | Totalmente susceptible | Real, con inmunidad parcial |
| Medidas de control | Ninguna | Las que haya en ese momento |
| Cambia con el tiempo | No (en teoría) | Sí, continuamente |
| Para qué sirve | Potencial de la infección, umbral de inmunidad de grupo | Seguir la epidemia y evaluar medidas |

La idea de un umbral de transmisión aparece en los modelos de Ronald Ross para la malaria a principios del siglo XX y en el trabajo de Kermack y McKendrick (1927); George Macdonald la formalizó para la malaria en los años cincuenta, y Roy Anderson y Robert May la popularizaron en su libro *Infectious Diseases of Humans* (1991). Se apoya en los [modelos epidemiológicos tipo SIR](../modelos-epidemiologicos/).

## Fórmulas

**R0 = β × c × D**

- **β**: probabilidad de transmisión en cada contacto entre un infectado y un susceptible.
- **c**: número de contactos por unidad de tiempo.
- **D**: duración del periodo infeccioso.

Cada término indica una forma de control: reducir β (mascarillas, preservativos, ventilación, higiene de manos), reducir c ([medidas no farmacológicas](../../vigilancia-y-control/medidas-no-farmacologicas/), aislamiento y cuarentena) o reducir D (diagnóstico y tratamiento precoz, como en la tuberculosis).

**Rt ≈ R0 × s × (1 − efecto de las medidas)**, donde **s** es la proporción de población todavía susceptible.

**Umbral de inmunidad de grupo = 1 − 1/R0**. Es la proporción de población inmune por encima de la cual Rt < 1 sin otras medidas (ver [inmunidad de grupo](../inmunidad-de-grupo/)).

**Cobertura vacunal crítica = (1 − 1/R0) / E**, donde E es la efectividad de la vacuna (ver [eficacia y efectividad vacunal](../../vacunas/eficacia-y-efectividad-vacunal/)).

**Relación con la velocidad de crecimiento.** Si r es la tasa de crecimiento diario de la epidemia y Tg el tiempo de generación (aproximado por el [intervalo serial](../periodo-de-incubacion-e-intervalo-serial/)), una aproximación sencilla es **R ≈ e^(r × Tg)**. El tiempo de duplicación es ln 2 / r.

## Ejemplo numérico resuelto

**Ejemplo (datos inventados).** Una infección respiratoria tiene una probabilidad de transmisión por contacto de 0,05; cada persona tiene 10 contactos al día y es contagiosa durante 6 días.

1. **R0** = 0,05 × 10 × 6 = **3**.
2. **Umbral de inmunidad de grupo** = 1 − 1/3 = **0,67 (67 %)**.
3. Tras una primera ola, el 40 % de la población es inmune (s = 0,6). **Rt** = 3 × 0,6 = **1,8**: la epidemia sigue creciendo.
4. Se aplican medidas que reducen los contactos a la mitad. **Rt** = 1,8 × 0,5 = **0,9**: la epidemia empieza a decrecer.
5. Con una vacuna de efectividad del 90 %, la **cobertura crítica** sería 0,67 / 0,9 = **74 %**.

**Ejemplo (datos inventados) a partir del crecimiento.** Los casos se duplican cada 7 días: r = 0,693 / 7 = 0,099 por día. Con un tiempo de generación de 5 días: R ≈ e^(0,099 × 5) = e^0,495 ≈ **1,64**.

Puedes explorar cómo cambia la curva con distintos R0 en el [simulador SIR de una epidemia](../../calculadoras/simulador-sir-de-una-epidemia/) y calcular umbrales en la [calculadora de inmunidad de grupo](../../calculadoras/calculadora-de-inmunidad-de-grupo/).

## Valores orientativos de R0

| Infección | R0 orientativo | Umbral de inmunidad de grupo aproximado |
|---|---|---|
| [Sarampión](../../enfermedades/sarampion/) | 12-18 | 92-94 % |
| Tos ferina | 12-17 | 92-94 % |
| Poliomielitis | 5-7 | 80-86 % |
| Viruela | 3,5-6 | 71-83 % |
| [COVID-19](../../enfermedades/covid-19/) (variante original) | 2-3 | 50-67 % |
| [Gripe de 1918](../../brotes-y-pandemias/gripe-de-1918/) | ≈ 1,8 (mediana de estudios) | ≈ 45 % |
| Gripe estacional | ≈ 1,3 (mediana de estudios) | ≈ 23 % |
| [Ébola, África Occidental 2014](../../brotes-y-pandemias/ebola-en-africa-occidental-2014-2016/) | 1,7-2,0 | 41-50 % |

Son **valores orientativos de la literatura** (Anderson y May, 1991; Biggerstaff y cols., 2014; Equipo de Respuesta al Ébola de la OMS, 2014). Guerra y cols. (*Lancet Infect Dis*, 2017) revisaron los estudios de sarampión y encontraron estimaciones muy dispersas, lo que recuerda que **R0 depende de la población** (densidad, estructura de edades, hacinamiento, natalidad) y del método.

**Importante:** el sarampión, con un R0 de 12-18, exige más del 95 % de la población con dos dosis de [vacuna triple vírica](../../vacunas/vacuna-triple-virica/). Cuando la cobertura cae, el virus vuelve: el ECDC registró **35.212 casos en la UE/EEE en 2024**, unas diez veces más que en 2023, el 87 % en Rumanía (informe epidemiológico anual publicado en 2025).

## Cómo se estima Rt en la práctica

Durante una epidemia, Rt se estima a partir de la serie de casos con métodos estadísticos como el de **Wallinga y Teunis** (2004) o el de **Cori y colaboradores** (2013, paquete EpiEstim), que combinan la [curva epidémica](../../vigilancia-y-control/la-curva-epidemica/) con la distribución del intervalo serial. Durante la COVID-19, el Centro Nacional de Epidemiología publicó estimaciones diarias de Rt para España y sus comunidades.

Retos de la estimación:

- **Retrasos**: entre infección, síntomas, prueba y notificación pasan días; el Rt «de hoy» refleja contagios de hace una o dos semanas.
- **Cambios en las pruebas**: si se hacen más pruebas, suben los casos sin que cambie la transmisión.
- **Pocos casos**: con números pequeños, Rt oscila mucho y los intervalos de confianza son anchos.
- **Elección del intervalo serial**: un intervalo más largo da un Rt más alto para el mismo crecimiento.

## La media no lo es todo: la superpropagación

R es un promedio. Dos infecciones con el mismo R pueden comportarse de forma muy distinta según cómo se reparta la transmisión. El **parámetro de dispersión k** lo mide: cuanto más bajo, más concentrada está la transmisión en unos pocos casos. Lloyd-Smith y colaboradores (*Nature*, 2005) estimaron k ≈ 0,16 para el [SARS de 2003](../../brotes-y-pandemias/sars-2003/): la mayoría de los casos no contagiaban a nadie y unos pocos «superpropagadores» causaban grandes brotes. Para la COVID-19 se han publicado estimaciones de k igual o inferiores. Consecuencia práctica: en estas infecciones, **evitar eventos de superpropagación** (lugares cerrados, concurridos y mal ventilados) y el [estudio de contactos](../../vigilancia-y-control/estudio-de-contactos/) retrospectivo son especialmente eficaces.

## Errores frecuentes de interpretación

**Cuidado con la interpretación** de los titulares que hablan del «R0 de una variante» como si fuera un dato fijo:

- **R0 no es una constante del microorganismo.** Depende del patógeno, del huésped y del entorno (la tríada epidemiológica).
- **R no mide la gravedad.** El sarampión tiene un R0 muy alto; el ébola, bajo, pero una [letalidad](../tasas-de-mortalidad-y-letalidad/) mucho mayor.
- **Rt < 1 no significa cero casos.** La epidemia decrece, pero sigue habiendo transmisión durante semanas.
- **Un Rt nacional esconde focos locales** con Rt muy superior a 1.
- **Un Rt de 1,1 frente a 0,9 parece poco**, pero marca la diferencia entre crecer y decrecer de forma exponencial.
- **Alcanzar el umbral de inmunidad de grupo no detiene la epidemia en seco**: si se llega con muchos infectados activos, siguen produciéndose casos (el llamado «sobrepasamiento»).

## Relación con otras medidas

- Con el **periodo de incubación e intervalo serial**: R dice cuántos casos genera cada caso; el intervalo serial, cada cuánto. Juntos determinan la velocidad de la epidemia.
- Con la **[cadena de transmisión](../cadena-de-transmision/)**: cada eslabón que se rompe reduce β, c o D.
- Con la **inmunidad de grupo**: el umbral depende directamente de R0.

## Preguntas de examen típicas

**1. Una infección tiene un R0 de 5. ¿Qué proporción de la población debe ser inmune para interrumpir la transmisión?**
1 − 1/5 = **80 %**.

**2. Con la misma infección, la vacuna tiene una efectividad del 85 %. ¿Qué cobertura vacunal se necesita?**
0,80 / 0,85 = **94 %**.

**3. R0 = 4 y el 60 % de la población es inmune. ¿Cuál es Rt sin otras medidas? ¿Crece la epidemia?**
Rt = 4 × 0,4 = **1,6**. Sí, crece.

## Fuentes

1. Anderson RM, May RM. *Infectious Diseases of Humans: Dynamics and Control*. Oxford University Press; 1991.
2. Celentano DD, Szklo M. *Gordis Epidemiology*. 7.ª ed. Filadelfia: Elsevier; 2024.
3. European Centre for Disease Prevention and Control. [Measles. Annual Epidemiological Report for 2024](https://www.ecdc.europa.eu/en/publications-data/measles-annual-epidemiological-report-2024). Estocolmo: ECDC; 2025.
4. Guerra FM, Bolotin S, Lim G, et al. The basic reproduction number (R0) of measles: a systematic review. *Lancet Infect Dis*. 2017;17(12):e420-e428.
5. Biggerstaff M, Cauchemez S, Reed C, Gambhir M, Finelli L. Estimates of the reproduction number for seasonal, pandemic, and zoonotic influenza: a systematic review of the literature. *BMC Infect Dis*. 2014;14:480.
6. WHO Ebola Response Team. Ebola virus disease in West Africa: the first 9 months of the epidemic and forward projections. *N Engl J Med*. 2014;371(16):1481-1495.
7. Cori A, Ferguson NM, Fraser C, Cauchemez S. A new framework and software to estimate time-varying reproduction numbers during epidemics. *Am J Epidemiol*. 2013;178(9):1505-1512.
8. Lloyd-Smith JO, Schreiber SJ, Kopp PE, Getz WM. Superspreading and the effect of individual variation on disease emergence. *Nature*. 2005;438(7066):355-359.
9. Wallinga J, Teunis P. Different epidemic curves for severe acute respiratory syndrome reveal similar impacts of control measures. *Am J Epidemiol*. 2004;160(6):509-516.
