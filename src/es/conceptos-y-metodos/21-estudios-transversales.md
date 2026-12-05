---
title: Estudios transversales
desc: El estudio transversal toma una «foto» de una población en un momento dado y mide a la vez exposición y enfermedad. Es la base de las encuestas de salud y de la prevalencia, pero no sirve para saber qué fue antes. Fórmulas, ejemplo resuelto y errores típicos.
img: concep-estudios-transversales
img_alt: Unidad móvil de la encuesta nacional de salud y nutrición NHANES
img_pie: Un estudio transversal observa a todos los participantes en el mismo momento, como una fotografía.
health: si
grupo: Diseños de estudio
rel: conceptos-y-metodos/incidencia-y-prevalencia, conceptos-y-metodos/estudios-de-cohortes, conceptos-y-metodos/sesgos-en-epidemiologia, guias-y-recursos/strobe, prevencion-y-salud-publica/desigualdades-sociales-en-salud
---
**En resumen**

- **Qué mide:** La **prevalencia** de una enfermedad, un factor de riesgo o una conducta en una población en un momento concreto, y si esa prevalencia difiere entre grupos (expuestos y no expuestos, hombres y mujeres, rentas altas y bajas).
- **Cómo se calcula:** Prevalencia = casos existentes / población estudiada. Para comparar grupos: **razón de prevalencias (RP)** o **odds ratio de prevalencia (ORP)**.
- **Cómo se interpreta:** Describe «cuánto hay y dónde». Una asociación transversal genera hipótesis, pero **no demuestra que la exposición precediera a la enfermedad**.
- **Errores frecuentes:** Leer una asociación transversal como causa; olvidar el sesgo de supervivencia (los casos que se curan o mueren pronto no aparecen); tratar una ORP como si fuera una RP cuando la enfermedad es frecuente.

## Qué es un estudio transversal

Un **estudio transversal** (en inglés *cross-sectional*, también llamado «estudio de prevalencia») es un diseño **observacional** en el que se selecciona una muestra de la población y se mide, **en un único momento o periodo corto**, tanto la exposición (por ejemplo, fumar, tener baja renta o vivir en un barrio contaminado) como el resultado de salud (por ejemplo, tener [hipertensión arterial](../../enfermedades/hipertension-arterial/) o síntomas depresivos). No hay seguimiento: cada persona se observa una sola vez.

Por eso se compara con una **fotografía**, frente a la «película» de un [estudio de cohortes](../estudios-de-cohortes/). La foto dice **cuántas personas tienen** la enfermedad hoy, no **cuántas la empiezan a tener** con el tiempo. Mide [prevalencia, no incidencia](../incidencia-y-prevalencia/).

Hay dos grandes usos:

- **Descriptivo**: estimar la frecuencia de enfermedades, factores de riesgo, uso de servicios o coberturas de vacunación. Es la base de la planificación sanitaria.
- **Analítico**: comparar la prevalencia entre grupos y buscar asociaciones que después se confirmarán con diseños longitudinales.

## Para qué sirve en salud pública

Las grandes encuestas de salud son estudios transversales repetidos. En España, la **Encuesta de Salud de España 2023 (ESdE 2023)**, del Ministerio de Sanidad y el INE, entrevistó a **24.673 personas** entre agosto de 2023 y agosto de 2024 y se publicó en mayo de 2025. Según esa encuesta, el 74 % de la población valora su salud como buena o muy buena, la tensión alta declarada afecta al 20,2 % y la [obesidad](../../enfermedades/obesidad/) autodeclarada en adultos al 15,2 % (16,0 % en 2020). Otros ejemplos: la Encuesta Europea de Salud (EHIS), la NHANES estadounidense (que añade exploración física y análisis) o las encuestas de demografía y salud (DHS) en países de renta baja.

Un ejemplo de transversal con pruebas biológicas es el estudio **ENE-COVID** (Pollán y cols., *Lancet*, 2020): con más de 60.000 participantes en la primera ronda, estimó que hacia mayo de 2020 solo en torno al **5 %** de la población española tenía anticuerpos frente al SARS-CoV-2, muy lejos de la inmunidad de grupo. Fue una pieza clave para entender la [pandemia de COVID-19](../../brotes-y-pandemias/pandemia-de-covid-19/) en España.

Los transversales repetidos en el tiempo (series de encuestas) permiten ver **tendencias** y vigilar [desigualdades sociales en salud](../../prevencion-y-salud-publica/desigualdades-sociales-en-salud/): no siguen a las mismas personas, sino que toman fotos sucesivas de la población.

## Cómo se calcula

Los datos se ordenan en una [tabla 2×2](../../calculadoras/calculadora-de-tabla-2-2/):

| | Enfermedad sí | Enfermedad no | Total |
|---|---|---|---|
| **Expuestos** | a | b | a + b |
| **No expuestos** | c | d | c + d |

- Prevalencia en expuestos: `P1 = a / (a + b)`
- Prevalencia en no expuestos: `P0 = c / (c + d)`
- **Razón de prevalencias**: `RP = P1 / P0`
- **Odds ratio de prevalencia**: `ORP = (a × d) / (b × c)`
- **Diferencia de prevalencias**: `DP = P1 − P0`

La RP es el equivalente transversal del [riesgo relativo](../riesgo-relativo/); la ORP se calcula igual que la [odds ratio](../odds-ratio/) de un estudio de casos y controles. Cuando la enfermedad es rara (menos del 10 %), ambas son parecidas; cuando es frecuente, **la ORP exagera** la asociación.

### Ejemplo resuelto (ejemplo, datos inventados)

Una encuesta a 2.000 adultos de un municipio pregunta por el trabajo a turnos y mide la tensión arterial.

| | Hipertensión sí | Hipertensión no | Total |
|---|---|---|---|
| **Trabajo a turnos** | 150 | 350 | 500 |
| **Horario diurno** | 300 | 1.200 | 1.500 |

1. Prevalencia global: 450 / 2.000 = **22,5 %**.
2. P1 = 150 / 500 = 0,30 (30 %).
3. P0 = 300 / 1.500 = 0,20 (20 %).
4. RP = 0,30 / 0,20 = **1,5**: la prevalencia de hipertensión es un 50 % mayor entre quienes trabajan a turnos.
5. DP = 0,30 − 0,20 = **10 puntos porcentuales**.
6. ORP = (150 × 1.200) / (350 × 300) = 180.000 / 105.000 = **1,71**.

La ORP (1,71) es claramente mayor que la RP (1,5) porque la hipertensión es frecuente. Por eso, en transversales de enfermedades comunes se recomienda informar de la RP (por ejemplo, con regresión de Poisson con varianza robusta o regresión log-binomial) en lugar de la ORP de la regresión logística. Cada estimación debe ir con su intervalo de confianza.

Y aun así: ¿los turnos elevan la tensión, o las personas con ciertas características (edad, sexo, nivel educativo) se concentran en esos empleos? Hay que ajustar por [confusión](../confusion-y-modificacion-del-efecto/), y ni siquiera eso resuelve el problema temporal.

## Cómo se interpreta

| Resultado | Qué significa | Qué no significa |
|---|---|---|
| Prevalencia del 22,5 % | En el momento del estudio, casi 1 de cada 4 adultos tenía la condición | Que 1 de cada 4 la desarrolle cada año |
| RP = 1,5 | La condición es un 50 % más frecuente en expuestos en ese momento | Que la exposición cause un 50 % más de casos |
| RP = 1 | La prevalencia es igual en ambos grupos | Que no haya ninguna relación (puede haber confusión o sesgo que la oculten) |
| RP < 1 | La condición es menos frecuente en expuestos | Que la exposición proteja: quizá los enfermos abandonaron la exposición |

## Limitaciones y sesgos propios

**Cuidado con la interpretación**: el estudio transversal es el diseño analítico más débil para hablar de causas, porque no establece la **secuencia temporal**, el único criterio imprescindible entre los de [Bradford Hill](../causalidad-y-criterios-de-bradford-hill/).

- **Causalidad inversa.** Si en una encuesta las personas con bronquitis crónica fuman *menos* que otras, puede ser porque dejaron el tabaco al enfermar. La enfermedad modificó la exposición.
- **Sesgo de prevalencia-incidencia (sesgo de Neyman).** Un estudio de prevalencia sobrerrepresenta los casos de **larga duración**. Si una exposición acorta la enfermedad (por muerte rápida o curación), parecerá «protectora». Por ejemplo, en una foto de personas con infarto, faltan las que murieron en las primeras horas.
- **Sesgo de no respuesta.** Las tasas de respuesta de las encuestas llevan años bajando; si quienes no responden están más enfermos (o más sanos), la prevalencia se desvía. Se corrige en parte con ponderaciones.
- **Sesgo de información.** Mucho dato es autodeclarado: el peso se infradeclara y la talla se sobredeclara, por lo que la obesidad autodeclarada suele ser menor que la medida. La hipertensión declarada solo recoge la ya diagnosticada.
- **Enfermedades breves o raras.** Para enfermedades agudas y cortas, la prevalencia puntual es tan baja que el diseño no sirve; mejor una cohorte o un [estudio de casos y controles](../estudios-de-casos-y-controles/).

Repasa estos problemas en [sesgos en epidemiología](../sesgos-en-epidemiologia/).

## Ventajas

- **Rápido y relativamente barato**: no hay seguimiento.
- Permite estudiar **muchas exposiciones y muchos resultados** a la vez.
- Con muestreo probabilístico, sus resultados son **generalizables** a la población (buena validez externa).
- Es la **única forma directa de medir la prevalencia**, que es lo que necesita un gestor para dimensionar servicios.

## Relación con otros diseños

| Diseño | Unidad | Tiempo | Medida típica |
|---|---|---|---|
| Transversal | Individuo | Un momento | Prevalencia, RP, ORP |
| [Ecológico](../estudios-ecologicos/) | Grupo (país, provincia) | Variable | Correlación entre tasas |
| Casos y controles | Individuo | Hacia atrás | Odds ratio |
| Cohortes | Individuo | Hacia delante | Incidencia, RR, HR |
| [Ensayo clínico](../ensayos-clinicos-aleatorizados/) | Individuo | Hacia delante, con intervención asignada | RR, RAR, NNT |

Una encuesta con datos individuales es un transversal; si solo se publican medias por provincia y se correlacionan, se convierte en un estudio ecológico, con sus propios riesgos. Para comunicar un transversal se usa la guía [STROBE](../../guias-y-recursos/strobe/), y para calcular cuántas personas encuestar, la [calculadora de tamaño muestral](../../calculadoras/calculadora-de-tamano-muestral/).

## Errores frecuentes, también en prensa

- «**Los que hacen X tienen más Y, luego X causa Y**». Es el error clásico: [correlación no es causalidad](../correlacion-no-es-causalidad/). Un titular sobre una encuesta debería decir «se asocia con».
- **Confundir prevalencia con riesgo**. «El 20 % de los adultos tiene hipertensión» no es «el 20 % la tendrá este año».
- **Comparar encuestas con métodos distintos**: un cambio de entrevista presencial a online, o de autodeclaración a medición, puede crear una «tendencia» que es solo un artefacto.
- **Olvidar el denominador**: «3.000 personas con diabetes» no informa sin saber de cuántas personas encuestadas.

## Preguntas de examen típicas

**1. ¿Qué medida de frecuencia proporciona un estudio transversal?** La prevalencia (puntual o de periodo). No permite calcular incidencia porque no hay seguimiento.

**2. En un estudio transversal se encuentra que los pacientes con EPOC fuman menos que la población general. ¿Qué explicación es más probable?** Causalidad inversa: muchos dejaron de fumar tras el diagnóstico. El transversal no permite saber qué fue antes.

**3. En una encuesta, la prevalencia de una enfermedad es del 40 % en expuestos y del 20 % en no expuestos. ¿Cuánto valen la RP y la ORP?** RP = 0,40 / 0,20 = 2. ORP = (0,40/0,60) / (0,20/0,80) = 0,667 / 0,25 = 2,67. La ORP sobrestima la RP porque la enfermedad es frecuente.

## Fuentes

1. Celentano DD, Szklo M, Farag YMK. *Gordis Epidemiology*. 7.ª ed. Filadelfia: Elsevier; 2024.
2. Ministerio de Sanidad e Instituto Nacional de Estadística. [Encuesta de Salud de España 2023: nota de prensa de resultados](https://www.ine.es/dyngs/Prensa/ESdE2023.htm). Madrid: INE; 27 de mayo de 2025.
3. Ministerio de Sanidad. [Encuesta de Salud de España (ESdE 2023)](https://www.sanidad.gob.es/estadEstudios/estadisticas/encuestaSaludEspana/home.htm). 2025.
4. Pollán M, Pérez-Gómez B, Pastor-Barriuso R, et al. Prevalence of SARS-CoV-2 in Spain (ENE-COVID): a nationwide, population-based seroepidemiological study. *Lancet*. 2020;396(10250):535-544.
5. Rothman KJ, Greenland S, Lash TL, et al. *Modern Epidemiology*. 4.ª ed. Filadelfia: Wolters Kluwer; 2021.
6. von Elm E, Altman DG, Egger M, et al. The Strengthening the Reporting of Observational Studies in Epidemiology (STROBE) statement: guidelines for reporting observational studies. *Lancet*. 2007;370(9596):1453-1457.
7. Porta M, ed. *A Dictionary of Epidemiology*. 6.ª ed. Nueva York: Oxford University Press; 2014.
