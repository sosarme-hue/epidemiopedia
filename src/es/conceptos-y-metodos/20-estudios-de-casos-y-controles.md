---
title: Estudios de casos y controles
desc: El diseño que parte de personas con la enfermedad y las compara con personas sin ella para buscar exposiciones previas. Cómo se eligen los controles, cálculo de la odds ratio con ejemplo, sesgos de memoria y selección, variantes (anidado, test negativo) y estudios que cambiaron la salud pública.
img: concep-estudios-de-casos-y-control
img_alt: Personal sanitario archivando historias clínicas
img_pie: Un estudio de casos y controles parte de la enfermedad y mira hacia atrás en busca de exposiciones.
health: si
grupo: Diseños de estudio
rel: conceptos-y-metodos/odds-ratio, conceptos-y-metodos/estudios-de-cohortes, conceptos-y-metodos/sesgos-en-epidemiologia, brotes-y-pandemias/sindrome-del-aceite-toxico-1981, vacunas/eficacia-y-efectividad-vacunal, vigilancia-y-control/investigacion-de-un-brote-paso-a-paso
---
**En resumen**

- **Qué es:** Un estudio observacional que selecciona a personas **con** la enfermedad (casos) y a personas **sin** ella (controles) de la misma población de origen, y compara con qué frecuencia estuvieron **expuestas** antes a un posible factor de riesgo.
- **Cómo se calcula:** La medida de asociación es la **odds ratio (OR) de exposición**: OR = (a × d) / (b × c). No permite calcular incidencias ni riesgos absolutos, salvo con información externa.
- **Cómo se interpreta:** Una OR de 4,5 indica que la odds de haber estado expuesto es 4,5 veces mayor en los casos; si la enfermedad es rara (o los controles se muestrean de forma adecuada), se aproxima al riesgo relativo.
- **Errores frecuentes:** Controles que no representan a la población de la que salen los casos, sesgo de memoria, sobreemparejamiento e interpretar la OR como un riesgo relativo cuando la enfermedad es frecuente.

## Qué es

Si una enfermedad es rara o tarda décadas en aparecer, seguir a miles de personas sanas durante años (un [estudio de cohortes](../estudios-de-cohortes/)) es lento y caro. El estudio de casos y controles invierte el razonamiento: **parte de los enfermos** y busca hacia atrás qué los distingue de quienes no enfermaron. Con unos cientos de participantes y en pocos meses puede dar una respuesta.

La clave conceptual, que la epidemiología moderna ha dejado clara (Rothman, Greenland y Lash; Vandenbroucke y Pearce, 2012), es que un estudio de casos y controles **es una forma eficiente de estudiar una cohorte**: los casos son todos (o una muestra de) los que enferman en una población de origen, y los controles son una **muestra de esa misma población** que permite estimar cómo se distribuye la exposición en ella. Los controles no tienen que ser «sanos» en sentido estricto, sino **personas que habrían sido incluidas como casos si hubieran enfermado**.

## Cómo se hace, paso a paso

1. **Definir el caso** con criterios claros (diagnóstico confirmado, periodo, territorio). Preferir **casos incidentes** (nuevos) a prevalentes, para no confundir causas de enfermar con causas de sobrevivir.
2. **Identificar la población de origen** de los casos (residentes de un área, pacientes que acudirían a un hospital).
3. **Seleccionar controles** de esa población, independientemente de su exposición. Fuentes: población general (padrón, tarjeta sanitaria), vecinos, amigos, pacientes hospitalizados por otras causas no relacionadas con la exposición.
4. **Medir la exposición** igual en casos y controles (entrevista estandarizada con el entrevistador sin conocer quién es caso, historia clínica, registros, biomarcadores).
5. **Analizar**: OR cruda, OR ajustada por regresión logística (condicional si hay emparejamiento) y su [intervalo de confianza](../intervalos-de-confianza-y-valor-p/).

## La odds ratio, con ejemplo

| | Casos | Controles |
|---|---|---|
| Expuestos | a | b |
| No expuestos | c | d |

- Odds de exposición en casos: a / c; en controles: b / d.
- **[OR](../odds-ratio/) = (a / c) / (b / d) = (a × d) / (b × c)**
- **EE(ln OR) = √(1/a + 1/b + 1/c + 1/d)**; IC 95 % = exp(ln OR ± 1,96 × EE)

**Ejemplo (datos inventados).** Se estudian 200 personas con cáncer de vejiga y 400 controles de la misma área. Han trabajado con tintes industriales 120 casos y 100 controles.

| | Casos | Controles |
|---|---|---|
| Expuestos a tintes | 120 | 100 |
| No expuestos | 80 | 300 |
| Total | 200 | 400 |

1. **OR** = (120 × 300) / (100 × 80) = 36.000 / 8.000 = **4,5**.
2. **EE(ln OR)** = √(1/120 + 1/100 + 1/80 + 1/300) = √(0,00833 + 0,01 + 0,0125 + 0,00333) = √0,03417 = **0,185**.
3. ln 4,5 = 1,504; 1,96 × 0,185 = 0,362 → límites log 1,142 y 1,866.
4. **IC 95 %** = exp(1,142) a exp(1,866) = **3,13 a 6,46**.
5. Como el cáncer de vejiga es raro, la OR se aproxima al riesgo relativo: los expuestos tendrían unas 4,5 veces más riesgo.
6. Bonus: con la fórmula de Miettinen, la [fracción atribuible poblacional](../riesgo-atribuible-y-fraccion-atribuible/) sería 0,60 × (4,5 − 1) / 4,5 = **47 %** (el 60 % de los casos estaba expuesto).

Puedes reproducir la tabla en la [calculadora de tabla 2×2](../../calculadoras/calculadora-de-tabla-2-2/).

### ¿Cuándo la OR equivale al riesgo relativo?

- Si los controles se muestrean **al final del seguimiento** entre los que no enfermaron, la OR se parece al RR solo si la enfermedad es **rara** (menos del 10 % aproximadamente): es el «supuesto de enfermedad rara» de Cornfield (1951).
- Si los controles se muestrean **en el momento en que aparece cada caso** entre los que siguen en riesgo (muestreo por densidad de incidencia), la OR estima la **razón de tasas** sin necesidad de que la enfermedad sea rara.
- En el diseño **caso-cohorte**, en que los controles son una muestra de toda la cohorte al inicio, la OR estima el **riesgo relativo**.

## Variantes del diseño

| Variante | Cómo funciona | Uso típico |
|---|---|---|
| **Poblacional** | Controles de la población general del área | Estudios de cáncer, el estándar |
| **Hospitalario** | Controles ingresados por otras causas | Más barato; riesgo de sesgo de Berkson |
| **Anidado en una cohorte** | Casos y controles salen de una cohorte con muestras guardadas | Biomarcadores costosos |
| **Caso-cohorte** | Subcohorte aleatoria como grupo de comparación | Varios desenlaces con la misma subcohorte |
| **Test negativo** | Personas con síntomas que se hacen una prueba: positivos son casos, negativos son controles | Efectividad de la [vacuna de la gripe](../../vacunas/vacuna-de-la-gripe/) y de la COVID-19 |
| **Caso-cruzado** | Cada caso es su propio control en otro periodo | Desencadenantes agudos (contaminación, alcohol y lesiones) |

El diseño de **test negativo** es hoy la base de la estimación anual de la [efectividad vacunal](../../vacunas/eficacia-y-efectividad-vacunal/) frente a la gripe en Europa: los estudios multicéntricos VEBIS, coordinados por el ECDC, publican cada temporada en *Eurosurveillance* estimaciones provisionales con este método (por ejemplo, las de la temporada 2024/25, publicadas en febrero de 2025).

## Sesgos típicos

- **Sesgo de selección de controles:** si los controles no reflejan la exposición de la población de origen, la OR se distorsiona.
- **Sesgo de Berkson:** en controles hospitalarios, si la exposición también causa los ingresos de los controles (por ejemplo, tabaco y controles con bronquitis), la OR se infraestima.
- **Sesgo de memoria:** quien ha enfermado recuerda y busca más sus exposiciones previas (las madres de niños con malformaciones recuerdan mejor los fármacos del embarazo).
- **Sesgo del entrevistador:** si sabe quién es caso, puede preguntar con más insistencia.
- **Sobreemparejamiento:** emparejar por una variable ligada a la exposición pero que no es un factor de [confusión](../confusion-y-modificacion-del-efecto/) reduce la eficiencia o sesga hacia 1.
- **Casos prevalentes:** mezclan factores de supervivencia con factores de riesgo.

**Cuidado con la interpretación**

Cuando la enfermedad es **frecuente** y los controles se eligen entre los no enfermos al final, la OR **exagera** el riesgo relativo: con un riesgo del 40 % frente al 20 %, el RR es 2,0 pero la OR es 2,67. En prensa, una OR de 2,67 suele traducirse erróneamente como «casi el triple de riesgo». Y, como en cualquier diseño observacional, una OR elevada no demuestra causalidad (ver [sesgos en epidemiología](../sesgos-en-epidemiologia/)).

## Estudios que cambiaron la salud pública

- **Tabaco y cáncer de pulmón (1950).** Richard Doll y Austin Bradford Hill en el *BMJ*, y Ernst Wynder y Evarts Graham en *JAMA*, publicaron el mismo año estudios de casos y controles que mostraban una fuerte asociación entre fumar y el cáncer de pulmón. Fueron la base de la cohorte de médicos británicos (ver [Richard Doll y Austin Bradford Hill](../../personajes/richard-doll-y-austin-bradford-hill/) y [tabaquismo](../../enfermedades/tabaquismo/)).
- **Dietilestilbestrol (1971).** Herbst y cols. compararon 8 mujeres jóvenes con adenocarcinoma vaginal de células claras con 32 controles: 7 de las 8 madres de los casos habían tomado dietilestilbestrol en el embarazo, frente a ninguna de las de los controles. Con solo 40 personas se identificó un carcinógeno transplacentario.
- **Síndrome del aceite tóxico (1981).** La investigación epidemiológica en España recurrió a estudios de casos y controles para relacionar la enfermedad con el consumo de aceite de colza desnaturalizado vendido a granel, frente a hipótesis infecciosas iniciales (ver [síndrome del aceite tóxico](../../brotes-y-pandemias/sindrome-del-aceite-toxico-1981/)).
- **Investigación de brotes.** Cuando no se puede identificar a toda la cohorte expuesta (un brote comunitario de [listeriosis](../../enfermedades/listeriosis/) o [salmonelosis](../../enfermedades/salmonelosis/)), se compara lo que comieron los casos con lo que comieron controles de la comunidad (ver [investigación de un brote paso a paso](../../vigilancia-y-control/investigacion-de-un-brote-paso-a-paso/)).

## Ventajas y limitaciones

| Ventajas | Limitaciones |
|---|---|
| Rápido y barato | No mide incidencia ni riesgo absoluto |
| Ideal para **enfermedades raras** y de latencia larga | Poco eficiente para exposiciones raras |
| Estudia **muchas exposiciones** a la vez | Vulnerable a sesgos de selección y memoria |
| Útil en brotes, con resultados en días | La secuencia temporal puede ser dudosa |

Para publicarlos se usa la guía [STROBE](../../guias-y-recursos/strobe/), que exige describir cómo se eligieron casos y controles, la razón de controles por caso y los criterios de emparejamiento.

## Preguntas de examen típicas

**1. ¿Qué medida de asociación se calcula en un estudio de casos y controles y por qué no el riesgo relativo?**
La odds ratio, porque el número de casos y controles lo fija el investigador y no se conoce la incidencia en expuestos y no expuestos.

**2. En un estudio, 40 de 100 casos y 20 de 100 controles estaban expuestos. ¿Cuál es la OR?**
OR = (40 × 80) / (60 × 20) = 3.200 / 1.200 = **2,67**.

**3. ¿Qué es el sesgo de memoria y cómo se reduce?**
La diferencia en el recuerdo de la exposición entre casos y controles. Se reduce con datos registrados antes del diagnóstico, cuestionarios estructurados, entrevistadores ciegos y controles con otra enfermedad.

## Fuentes

1. Doll R, Hill AB. Smoking and carcinoma of the lung: preliminary report. *BMJ*. 1950;2(4682):739-748.
2. Wynder EL, Graham EA. Tobacco smoking as a possible etiologic factor in bronchiogenic carcinoma. *JAMA*. 1950;143(4):329-336.
3. Herbst AL, Ulfelder H, Poskanzer DC. Adenocarcinoma of the vagina: association of maternal stilbestrol therapy with tumor appearance in young women. *N Engl J Med*. 1971;284(15):878-881.
4. Cornfield J. A method of estimating comparative rates from clinical data. *J Natl Cancer Inst*. 1951;11(6):1269-1275.
5. Vandenbroucke JP, Pearce N. Case-control studies: basic concepts. *Int J Epidemiol*. 2012;41(5):1480-1489.
6. Jackson ML, Nelson JC. The test-negative design for estimating influenza vaccine effectiveness. *Vaccine*. 2013;31(17):2165-2168.
7. Interim 2024/25 influenza vaccine effectiveness: eight European studies, September 2024 to January 2025. *Euro Surveill*. 2025;30(7).
8. Celentano DD, Szklo M, Farag YMK. *Gordis Epidemiology*. 7.ª ed. Filadelfia: Elsevier; 2024.
9. Hernán MA, Robins JM. *Causal Inference: What If*. Boca Raton: Chapman & Hall/CRC; 2025 (versión en línea revisada, 2024).
10. Rothman KJ, Greenland S, Lash TL, VanderWeele TJ, Haneuse S. *Modern Epidemiology*. 4.ª ed. Filadelfia: Wolters Kluwer; 2021.
