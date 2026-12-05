---
title: Inmunidad de grupo
desc: Cuando una proporción suficiente de la población es inmune, la cadena de transmisión se rompe y quedan protegidos también quienes no pueden vacunarse. Cómo se calcula el umbral (1 − 1/R0), por qué el sarampión exige un 95 % con dos dosis y qué errores se repiten.
img: concep-inmunidad-de-grupo
img_alt: Centro de vacunación masiva
img_pie: Cuantas más personas inmunes hay, menos caminos encuentra un agente infeccioso para propagarse.
health: si
grupo: Dinámica de las infecciones
rel: conceptos-y-metodos/numero-reproductivo-basico-y-efectivo, calculadoras/calculadora-de-inmunidad-de-grupo, vacunas/eficacia-y-efectividad-vacunal, vacunas/vacuna-triple-virica, vacunas/reticencia-vacunal, enfermedades/sarampion
---
**En resumen**

- **Qué mide:** La **inmunidad de grupo** (o colectiva, *herd immunity*) es la protección indirecta que reciben las personas susceptibles cuando a su alrededor hay suficientes inmunes como para que el agente no pueda seguir propagándose. El **umbral de inmunidad de grupo** es la proporción de inmunes a partir de la cual cada caso genera, de media, menos de un caso nuevo.
- **Cómo se calcula:** Umbral = **1 − 1/R0**. La cobertura vacunal necesaria es ese umbral dividido por la efectividad de la vacuna: **Vc = (1 − 1/R0) / E**.
- **Cómo se interpreta:** Cuanto más contagiosa es una infección, más alto es el umbral: en torno al 92-94 % de inmunes para el sarampión, frente a alrededor del 80-85 % para la difteria o la rubéola.
- **Errores frecuentes:** Creer que basta con la media nacional (las bolsas de no vacunados rompen la protección), suponer que toda vacuna genera inmunidad de grupo (la del tétanos no) y pensar que se puede alcanzar «dejando correr» la infección sin un coste enorme en vidas.

## Qué es la inmunidad de grupo

Una infección que se transmite de persona a persona necesita encontrar **huéspedes susceptibles**, el último eslabón de la [cadena de transmisión](../cadena-de-transmision/). Si gran parte de la población es inmune, por vacunación o por infección previa, un caso tiene pocas oportunidades de contagiar a alguien y la cadena se interrumpe antes de llegar a quienes siguen siendo susceptibles.

Esa protección indirecta beneficia sobre todo a quienes **no pueden vacunarse o responden mal a la vacuna**: lactantes demasiado pequeños para la [triple vírica](../../vacunas/vacuna-triple-virica/), personas con inmunodepresión grave, personas en tratamiento con quimioterapia o aquellas en las que la vacuna no funcionó. Por eso se dice que vacunarse es un acto individual con un beneficio colectivo, un buen ejemplo de la [paradoja de la prevención de Rose](../../prevencion-y-salud-publica/paradoja-de-la-prevencion-de-rose/): el beneficio es enorme para la población y casi invisible para cada persona.

El término *herd immunity* apareció en la medicina veterinaria a comienzos del siglo XX y lo popularizaron en epidemiología humana **Topley y Wilson** en 1923, a partir de experimentos con ratones. En 1933, **A. W. Hedrich** estudió las epidemias de sarampión en Baltimore entre 1900 y 1931 y observó que se detenían cuando la proporción de niños inmunes alcanzaba cierto nivel, aunque quedaran muchos niños susceptibles.

## La fórmula

### Del número reproductivo al umbral

El [número reproductivo básico (R0)](../numero-reproductivo-basico-y-efectivo/) es el número medio de casos secundarios que produce un caso en una población totalmente susceptible. Si una proporción **p** de la población es inmune, el número reproductivo efectivo es:

`R = R0 × (1 − p)`

La epidemia no puede crecer si R < 1. Despejando:

`Umbral de inmunidad de grupo (p*) = 1 − 1/R0`

### Del umbral a la cobertura vacunal

Ninguna vacuna protege al 100 %. Si su efectividad frente a la infección es **E**, la cobertura necesaria es:

`Vc = (1 − 1/R0) / E`

Si el resultado supera el 100 %, el objetivo es **inalcanzable** con esa vacuna y esa pauta: hacen falta dosis adicionales, vacunas mejores u otras medidas.

### Ejemplo resuelto paso a paso

**Ejemplo (inventado, con valores realistas).** Una infección como el sarampión, con R0 = 15. La efectividad de la [vacuna](../../vacunas/eficacia-y-efectividad-vacunal/) es del 93 % con una dosis y del 97 % con dos.

1. **Umbral:** p* = 1 − 1/15 = 1 − 0,067 = **0,933** → hace falta que el 93,3 % de la población sea inmune.
2. **Con una dosis:** Vc = 0,933 / 0,93 = **1,003** → más del 100 %. Con una sola dosis es imposible alcanzar el umbral, aunque se vacune a todo el mundo.
3. **Con dos dosis:** Vc = 0,933 / 0,97 = **0,962** → hace falta vacunar con dos dosis a algo más del 96 % de la población.
4. **Comprobación:** si se vacuna al 96 % con dos dosis, la proporción inmune es 0,96 × 0,97 = 0,931, y R = 15 × (1 − 0,931) ≈ **1,03**. Justo en el límite: cualquier bolsa de no vacunados permitirá brotes.

Este cálculo explica por qué la OMS fija para el sarampión el objetivo de **al menos un 95 % de cobertura con dos dosis** en todos los distritos, no solo en la media nacional. Puedes repetirlo con otros valores en la [calculadora de inmunidad de grupo](../../calculadoras/calculadora-de-inmunidad-de-grupo/).

**Segundo ejemplo (inventado): una bolsa de baja cobertura.** Un país tiene un 95 % de cobertura media, pero en un colegio concreto solo está vacunado con dos dosis el 70 % del alumnado. Para el sarampión (R0 = 15, E = 0,97): proporción inmune = 0,70 × 0,97 = 0,679; R local = 15 × (1 − 0,679) ≈ **4,8**. Aunque la media nacional sea buena, en ese colegio cada caso puede generar casi cinco más.

## Umbrales orientativos por enfermedad

Los valores de R0 dependen de la población (densidad, estructura de edades, patrones de contacto), así que la tabla es solo orientativa. Son los rangos citados habitualmente en la literatura clásica (Fine y cols., 2011, a partir de Anderson y May).

| Infección | Transmisión | R0 orientativo | Umbral (1 − 1/R0) |
|---|---|---|---|
| [Sarampión](../../enfermedades/sarampion/) | Aire | 12-18 | 92-94 % |
| Tos ferina | Gotas respiratorias | 12-17 | 92-94 % |
| Difteria | Gotas, contacto | 6-7 | ≈ 83-86 % |
| Rubéola | Gotas | 6-7 | ≈ 83-86 % |
| Viruela | Gotas, contacto | 5-7 | 80-86 % |
| Parotiditis | Gotas | 4-7 | 75-86 % |
| [Poliomielitis](../../enfermedades/poliomielitis/) | Fecal-oral | Muy variable (2-20) | 50-95 % |
| Gripe estacional | Gotas, aire | Habitualmente bajo (en torno a 1,2-2) | Bajo, pero la inmunidad se pierde y el virus cambia |

## Cómo se interpreta

| Situación | Qué significa |
|---|---|
| Proporción inmune por encima del umbral | Pueden aparecer casos importados y pequeños brotes, pero se extinguen solos |
| Proporción inmune algo por debajo del umbral | Brotes cada vez mayores a medida que se acumulan susceptibles (las cohortes de no vacunados se suman año a año) |
| Media alta con bolsas de baja cobertura | Brotes localizados en comunidades, colegios o barrios concretos |
| Vacuna que protege de la enfermedad pero poco de la infección | Protección individual buena, efecto de grupo pequeño |

## Para qué vacunas funciona (y para cuáles no)

**Importante**: la inmunidad de grupo solo existe cuando la vacuna **reduce la infección o la transmisión**, no solo la enfermedad, y cuando la infección se transmite **entre personas**.

- **Sí hay efecto de grupo claro:** sarampión, rubéola, parotiditis, varicela, *Haemophilus influenzae* tipo b, meningococo C y neumococo con vacunas conjugadas (que reducen la colonización nasofaríngea de los niños y, con ello, la enfermedad en personas mayores no vacunadas; véase [vacunas frente al neumococo](../../vacunas/vacunas-frente-al-neumococo/)) y el VPH (la vacunación de chicas redujo las verrugas genitales también en chicos heterosexuales no vacunados; véase [vacuna del VPH](../../vacunas/vacuna-del-vph/)).
- **Efecto de grupo limitado:** tos ferina con vacunas acelulares, que previenen bien la enfermedad grave pero menos la infección y la transmisión; por eso la estrategia clave para proteger a los recién nacidos es [vacunar en el embarazo](../../vacunas/vacunacion-en-el-embarazo/).
- **Sin efecto de grupo:** tétanos (la toxina se adquiere del ambiente, no de otras personas). Cada persona solo está protegida si se vacuna.
- **Matiz en la polio:** la vacuna oral (atenuada) genera inmunidad intestinal y frena mejor la transmisión fecal-oral; la inactivada protege muy bien de la parálisis, pero menos de la excreción del virus.

## Ejemplos reales

### La erradicación de la viruela

La viruela no se erradicó alcanzando una cobertura del 100 %, sino combinando altas coberturas con **vigilancia y contención**: búsqueda activa de casos y vacunación en anillo de sus contactos. La campaña, dirigida por [Donald A. Henderson](../../personajes/donald-a-henderson/), terminó con el último caso natural en 1977 (véase [erradicación de la viruela](../../brotes-y-pandemias/erradicacion-de-la-viruela/)).

### El regreso del sarampión

Según las estimaciones de la OMS y UNICEF publicadas en julio de 2025, en **2024** el **84 %** de los niños del mundo recibió la primera dosis de vacuna frente al sarampión y solo el **76 %** la segunda, muy lejos del 95 % necesario. La Región Europea de la OMS notificó en 2024 más de 127.000 casos, la cifra más alta en más de 25 años.

En **España**, la cobertura de 2024 fue del **97,3 %** con la primera dosis de triple vírica y del **93,8 %** con la segunda (datos provisionales del Ministerio de Sanidad). En **enero de 2026** la comisión regional de verificación de la OMS retiró a España, junto con el Reino Unido, Austria y otros tres países, el estatus de eliminación del sarampión, a partir de los datos de 2024. El Ministerio anunció un refuerzo de la estrategia para recuperarlo, para lo que hacen falta al menos 36 meses sin transmisión endémica. En Inglaterra, la cobertura de segunda dosis a los cinco años fue del 83,7 % en 2024-2025 (UKHSA). Lo explica también la pregunta frecuente [¿por qué vuelve el sarampión?](../../preguntas-frecuentes/por-que-vuelve-el-sarampion/).

### COVID-19: un umbral que se movió

Al principio de la pandemia se estimó un R0 de 2,5-3 y un umbral del 60-70 %. No se alcanzó una inmunidad de grupo estable porque **aparecieron variantes más transmisibles** (que subieron el R0), la protección frente a la infección **disminuía en meses** y las vacunas protegían mucho mejor de la enfermedad grave que del contagio. La [COVID-19](../../enfermedades/covid-19/) se hizo endémica, con oleadas recurrentes.

## Errores frecuentes de interpretación

**Cuidado con la interpretación**: el umbral 1 − 1/R0 sale de un modelo con **mezcla homogénea**, en el que cualquiera puede contagiar a cualquiera. En la realidad, los contactos se agrupan por edad, hogar, colegio y comunidad, y eso cambia el umbral real.

- **«Con la media nacional basta».** Las bolsas de no vacunados, por [reticencia vacunal](../../vacunas/reticencia-vacunal/) o por falta de acceso, sostienen brotes aunque la media sea alta.
- **«Lleguemos a la inmunidad de grupo dejando que se infecte la gente».** En 2020 la Declaración de Great Barrington propuso proteger solo a los vulnerables y dejar circular el virus; la mayoría de la comunidad científica lo rechazó (Memorando John Snow, *The Lancet*, 2020) por su coste en muertes, la imposibilidad de aislar a los vulnerables y la duración limitada de la inmunidad.
- **Ignorar el sobrepaso.** Una epidemia sin control no se detiene al alcanzar el umbral: sigue hasta infectar a muchas más personas (véase [modelos epidemiológicos](../modelos-epidemiologicos/)).
- **«Si los demás se vacunan, yo no lo necesito».** Si muchos razonan así, la cobertura cae por debajo del umbral y la protección desaparece para todos. Este y otros argumentos se tratan en [mitos sobre las vacunas](../../vacunas/mitos-sobre-las-vacunas/).

## Preguntas de examen típicas

**1. Si el R0 de una infección es 5, ¿cuál es el umbral de inmunidad de grupo?** 1 − 1/5 = 0,80 → 80 %.

**2. Con R0 = 5 y una vacuna con efectividad del 90 %, ¿qué cobertura hace falta?** 0,80 / 0,90 = 0,89 → 89 %.

**3. ¿Por qué la vacunación antitetánica no genera inmunidad de grupo?** Porque el tétanos no se transmite de persona a persona: las esporas están en el ambiente. Rodear a una persona de vacunados no la protege.

## Fuentes

1. Fine P, Eames K, Heymann DL. «Herd immunity»: a rough guide. *Clin Infect Dis*. 2011;52(7):911-916.
2. Anderson RM, May RM. *Infectious Diseases of Humans: Dynamics and Control*. Oxford: Oxford University Press; 1991.
3. Topley WWC, Wilson GS. The spread of bacterial infection. The problem of herd-immunity. *J Hyg (Lond)*. 1923;21(3):243-249.
4. World Health Organization, UNICEF. [Global childhood vaccination coverage holds steady, yet over 14 million infants remain unvaccinated](https://www.who.int/news/item/15-07-2025-global-childhood-vaccination-coverage-holds-steady-yet-over-14-million-infants-remain-unvaccinated-who-unicef). Nota de prensa, 15 de julio de 2025.
5. Ministerio de Sanidad. [Sanidad reforzará la estrategia nacional para recuperar la eliminación del sarampión](https://www.lamoncloa.gob.es/serviciosdeprensa/notasprensa/sanidad14/paginas/2026/270126-sanidad-eliminacion-sarampion.aspx). Nota de prensa, 27 de enero de 2026.
6. UK Health Security Agency. [Vaccination coverage statistics for children aged up to 5 years in England (COVER programme): April 2024 to March 2025](https://www.gov.uk/government/statistics/cover-of-vaccination-evaluated-rapidly-cover-programme-annual-reports/vaccination-coverage-statistics-for-children-aged-up-to-5-years-england-cover-programme-report-april-2024-to-march-2025). Londres: UKHSA; 2025.
7. Alwan NA, Burgess RA, Ashworth S, et al. Scientific consensus on the COVID-19 pandemic: we need to act now. *Lancet*. 2020;396(10260):e71-e72.
8. Celentano DD, Szklo M. *Gordis Epidemiology*. 7.ª ed. Filadelfia: Elsevier; 2024.
