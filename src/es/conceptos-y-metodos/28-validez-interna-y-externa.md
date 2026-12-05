---
title: Validez interna y externa
desc: La validez interna pregunta si el resultado de un estudio es cierto para sus participantes; la externa, si se puede aplicar a otras personas y lugares. Amenazas, ejemplo numérico de cómo cambia el NNT al trasladar un ensayo, y casos reales como la espironolactona y la terapia hormonal.
img: concep-validez-interna-y-externa
img_alt: Científica pipeteando en un laboratorio
img_pie: Un resultado puede ser cierto dentro del estudio y no trasladarse igual a toda la población.
health: si
grupo: Errores y validez
rel: conceptos-y-metodos/sesgos-en-epidemiologia, conceptos-y-metodos/confusion-y-modificacion-del-efecto, conceptos-y-metodos/ensayos-clinicos-aleatorizados, vacunas/eficacia-y-efectividad-vacunal, conceptos-y-metodos/numero-necesario-a-tratar, guias-y-recursos/consort
---
**En resumen**

- **Qué mide:** La **validez interna** es el grado en que el resultado de un estudio refleja la verdad **en la población estudiada**, sin sesgos ni confusión. La **validez externa** (generalización o transportabilidad) es el grado en que ese resultado se puede aplicar **a otras poblaciones, lugares y momentos**.
- **Cómo se calcula:** No hay una fórmula única. La interna se valora con herramientas de riesgo de sesgo (RoB 2, ROBINS-I, ROBINS-E); la externa, comparando las características de los participantes y del contexto con los de la población diana y, cuando se puede, recalculando el efecto absoluto con el riesgo basal local.
- **Cómo se interpreta:** Sin validez interna no hay nada que generalizar. Un estudio puede ser impecable por dentro y poco aplicable fuera, y al revés.
- **Errores frecuentes:** Pensar que un ensayo aleatorizado es aplicable a cualquier paciente; trasladar el riesgo relativo sin ajustar el absoluto; despreciar un estudio por «no ser representativo» cuando su objetivo era explicativo.

## Dos preguntas distintas

Ante cualquier estudio conviene hacerse dos preguntas, **por este orden**:

1. **¿Es verdad lo que encontró en sus participantes?** (validez interna)
2. **¿Es verdad también para las personas en las que lo quiero aplicar?** (validez externa)

Los términos los popularizó el psicólogo Donald Campbell en 1957 y hoy forman parte del vocabulario de la epidemiología, la medicina basada en la evidencia y la evaluación de políticas. Conviene no confundirlos con la **precisión**, que depende del azar y del tamaño muestral y se expresa con los [intervalos de confianza](../intervalos-de-confianza-y-valor-p/).

## Validez interna y sus amenazas

La validez interna se pierde por tres grandes causas, que tienen fichas propias:

| Amenaza | Ejemplo | Cómo se protege |
|---|---|---|
| **[Sesgo de selección](../sesgos-en-epidemiologia/)** | Controles hospitalarios con menos exposición que la población | Controles de la misma base poblacional; minimizar pérdidas |
| **Sesgo de información** | Sesgo de memoria en casos y controles | Registros previos, enmascaramiento, instrumentos validados |
| **[Confusión](../confusion-y-modificacion-del-efecto/)** | Café y cáncer de pulmón confundidos por el tabaco | Aleatorización, ajuste, restricción, emparejamiento |

En un [ensayo clínico aleatorizado](../ensayos-clinicos-aleatorizados/) bien hecho, la aleatorización con ocultación de la secuencia, el enmascaramiento y el análisis por intención de tratar protegen la validez interna mejor que ningún otro diseño. En los estudios observacionales ([cohortes](../estudios-de-cohortes/), [casos y controles](../estudios-de-casos-y-controles/)), la estrategia actual es la **emulación de un ensayo diana**: diseñar el análisis como si fuera un ensayo que no se puede hacer, para evitar errores como el sesgo de tiempo inmortal. En 2025 se publicó la guía **TARGET** para comunicar estos estudios.

## Validez externa: generalizar y transportar

La validez externa depende de lo **parecidos** que sean los participantes y el contexto del estudio a aquellos en los que se aplicará:

- **Las personas:** edad, sexo, gravedad, comorbilidades, fármacos concomitantes, nivel socioeconómico. Durante décadas los ensayos excluyeron a mayores, mujeres embarazadas y personas con varias enfermedades, justo las que más medicamentos reciben.
- **La intervención:** dosis, adherencia, experiencia de los profesionales, seguimiento estrecho del ensayo frente a la consulta real.
- **El contexto:** sistema sanitario, prevalencia de la enfermedad, cepas circulantes (crucial en vacunas), clima, cultura.
- **El tiempo:** un resultado de hace treinta años puede no valer con los tratamientos actuales.

Que una población sea distinta no invalida el resultado de forma automática. Lo importante es si existe una razón para pensar que el **efecto** cambia en ella, es decir, si hay [modificación del efecto](../confusion-y-modificacion-del-efecto/) por esas características. Los efectos relativos suelen trasladarse mejor que los absolutos.

### Ejemplo numérico: trasladar un ensayo (ejemplo inventado)

Un ensayo en personas de alto riesgo muestra que un fármaco reduce los infartos con un **RR de 0,75** (reducción relativa del 25 %). El riesgo a cinco años en el grupo control era del **10 %**.

- Reducción absoluta del riesgo (RAR) = 10 % × 0,25 = **2,5 %**.
- [Número necesario a tratar](../numero-necesario-a-tratar/) (NNT) = 1 / 0,025 = **40**.

Un centro de salud quiere aplicarlo a personas de bajo riesgo, con un riesgo basal a cinco años del **2 %**. Suponiendo que el RR se mantiene:

- RAR = 2 % × 0,25 = **0,5 %**.
- NNT = 1 / 0,005 = **200**.

El mismo efecto relativo implica tratar a cinco veces más personas para evitar un infarto, con los mismos efectos adversos por persona tratada. Si además los efectos adversos son más frecuentes en esa población (por ejemplo, más mayor), el balance puede invertirse. Por eso **un riesgo relativo sin el riesgo absoluto no informa**.

## Casos reales

**Espironolactona en la insuficiencia cardiaca.** El ensayo RALES (1999) demostró que la espironolactona reducía la mortalidad en la insuficiencia cardiaca grave, con participantes seleccionados y vigilancia estrecha del potasio y de la función renal. Tras su publicación, un estudio de Ontario (Juurlink y colaboradores, *NEJM*, 2004) observó un aumento marcado de los ingresos y muertes por hiperpotasemia en personas mayores: en la práctica se prescribía a pacientes distintos de los del ensayo y sin la misma monitorización. El ensayo tenía validez interna; el problema fue la extrapolación.

**Terapia hormonal en la menopausia.** Los estudios observacionales sugerían que protegía del infarto; el ensayo Women's Health Initiative (2002) encontró lo contrario. Parte de la discrepancia era confusión (las usuarias tenían mejor salud de partida), y parte, diferencias de población: las participantes del ensayo eran de media unos 63 años, muchas lejos de la menopausia, mientras que las de las cohortes solían empezar el tratamiento cerca de ella. La validez interna y la externa ayudan a entender por qué [un estudio dice una cosa y otro la contraria](../../preguntas-frecuentes/por-que-un-estudio-dice-una-cosa-y-otro-la-contraria/).

**Vacunas: eficacia frente a efectividad.** La eficacia en un ensayo (condiciones ideales) suele ser mayor que la **efectividad** en la población (cadena de frío, pautas incompletas, variantes nuevas, personas mayores o inmunodeprimidas). Ver [eficacia y efectividad vacunal](../../vacunas/eficacia-y-efectividad-vacunal/).

## El dilema: explicativo frente a pragmático

Ganar validez interna a menudo cuesta validez externa: criterios de inclusión estrictos, adherencia vigilada y centros expertos reducen el «ruido», pero alejan el estudio de la vida real.

| | Ensayo explicativo | Ensayo pragmático |
|---|---|---|
| Pregunta | ¿Puede funcionar en condiciones ideales? | ¿Funciona en la práctica habitual? |
| Participantes | Muy seleccionados | Los que se atenderán en la realidad |
| Intervención | Protocolo rígido, adherencia vigilada | Flexible, como en la consulta |
| Validez interna | Máxima | Alta, si se aleatoriza |
| Validez externa | Limitada | Mayor |

La herramienta **PRECIS-2** (Loudon y colaboradores, *BMJ*, 2015) ayuda a situar un ensayo en ese continuo en nueve dimensiones. La guía [CONSORT](../../guias-y-recursos/consort/) pide un apartado expreso sobre la generalización, y [STROBE](../../guias-y-recursos/strobe/) lo pide en los estudios observacionales.

## Cómo valorar la validez externa al leer un estudio

- ¿Quiénes fueron **excluidos** y cuántos de los cribados acabaron entrando?
- ¿La tabla 1 se parece a mis pacientes o a mi población?
- ¿Hay **subgrupos** relevantes (edad, sexo, gravedad) con resultados distintos, planificados de antemano?
- ¿La intervención es **reproducible** en mi entorno?
- ¿Cuál es el **riesgo basal** de mi población y cuál sería el efecto absoluto?
- ¿Lo confirman otros estudios en otros contextos? Las [revisiones sistemáticas](../revisiones-sistematicas-y-metaanalisis/) y el sistema [GRADE](../piramide-de-la-evidencia-y-grade/) (dominio de «evidencia indirecta») responden en parte a esta pregunta.

**Cuidado con la interpretación**: un estudio con muestra no representativa puede tener validez interna excelente. La representatividad estadística es imprescindible para estimar una prevalencia (por ejemplo, en un [estudio transversal](../estudios-transversales/)), pero no siempre para estimar un efecto causal.

## Errores frecuentes, también en prensa

- «**Un estudio en ratones demuestra…**»: validez externa casi nula para personas.
- «**El estudio es de otro país, no vale aquí**»: no necesariamente; hay que preguntarse si hay motivos para que el efecto cambie.
- Generalizar desde un subgrupo pequeño o desde un único hospital.
- Aplicar a nivel individual lo observado en un [estudio ecológico](../estudios-ecologicos/) (falacia ecológica).

## Preguntas de examen típicas

**1. Un ensayo con criterios de exclusión muy estrictos tiene resultados muy fiables, pero los clínicos dudan de aplicarlos. ¿Qué tipo de validez preocupa?** Respuesta: la **validez externa**.

**2. Un RR de 0,8 obtenido en población de riesgo basal del 20 % se aplica a otra con riesgo del 5 %. ¿Cuál es el NNT en cada una?** Respuesta: RAR del 4 % (NNT 25) frente a RAR del 1 % (NNT 100).

**3. ¿Qué es primero, la validez interna o la externa?** Respuesta: la **interna**; un resultado sesgado no merece generalizarse.

## Fuentes

1. Celentano DD, Szklo M, Farag YMK. *Gordis Epidemiology*. 7.ª ed. Filadelfia: Elsevier; 2024.
2. Cashin AG, Hansford HJ, Hernán MA, et al. Transparent reporting of observational studies emulating a target trial: the TARGET statement. *JAMA*. 2025;334(12):1084-1093.
3. Higgins JPT, Morgan RL, Rooney AA, et al. A tool to assess risk of bias in non-randomized follow-up studies of exposure effects (ROBINS-E). *Environ Int*. 2024;186:108602.
4. Hernán MA, Robins JM. *Causal Inference: What If*. Boca Raton: Chapman & Hall/CRC; 2020 (revisión en línea de 2024).
5. Loudon K, Treweek S, Sullivan F, et al. The PRECIS-2 tool: designing trials that are fit for purpose. *BMJ*. 2015;350:h2147.
6. Juurlink DN, Mamdani MM, Lee DS, et al. Rates of hyperkalemia after publication of the Randomized Aldactone Evaluation Study. *N Engl J Med*. 2004;351(6):543-551.
7. Writing Group for the Women's Health Initiative Investigators. Risks and benefits of estrogen plus progestin in healthy postmenopausal women. *JAMA*. 2002;288(3):321-333.
8. Rothwell PM. External validity of randomised controlled trials: «to whom do the results of this trial apply?». *Lancet*. 2005;365:82-93.
9. Lash TL, VanderWeele TJ, Haneuse S, Rothman KJ. *Modern Epidemiology*. 4.ª ed. Filadelfia: Wolters Kluwer; 2021.
