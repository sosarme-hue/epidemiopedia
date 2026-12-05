---
title: Sesgos en epidemiología
desc: Un sesgo es un error sistemático que aleja el resultado de un estudio de la verdad, y no se arregla con más participantes. Sesgos de selección y de información, ejemplos numéricos, casos reales y cómo detectarlos al leer un estudio o una noticia.
img: concep-sesgos-en-epidemiologia
img_alt: Ilustración del sesgo de supervivencia con los impactos en un bombardero
img_pie: Un estudio sesgado puede ser muy preciso y, aun así, apuntar al sitio equivocado.
health: si
grupo: Errores y validez
rel: conceptos-y-metodos/confusion-y-modificacion-del-efecto, conceptos-y-metodos/validez-interna-y-externa, conceptos-y-metodos/estudios-de-casos-y-controles, conceptos-y-metodos/sobrediagnostico, guias-y-recursos/strobe
---
**En resumen**

- **Qué mide:** Un sesgo no se mide como una tasa: es un **error sistemático** en el diseño, la selección de participantes o la recogida de datos que desplaza la estimación (un [riesgo relativo](../riesgo-relativo/), una [odds ratio](../odds-ratio/)) en una dirección concreta.
- **Cómo se calcula:** Se estima comparando el resultado observado con el que se obtendría sin el error; el análisis de sensibilidad y el análisis cuantitativo de sesgos calculan cuánto podría cambiar la medida.
- **Cómo se interpreta:** Un sesgo puede crear una asociación que no existe, ocultar una que sí existe o exagerarla. A diferencia del azar, **no disminuye al aumentar el tamaño de la muestra**.
- **Errores frecuentes:** Creer que un estudio enorme o un valor p muy pequeño garantizan la verdad; confundir sesgo con confusión; llamar «sesgo» a cualquier limitación.

## Qué es un sesgo

En epidemiología, **sesgo** es cualquier error sistemático que hace que la estimación de un estudio se aparte del valor verdadero. La palabra clave es **sistemático**: el error empuja siempre en la misma dirección. El **error aleatorio** (el azar) se reduce aumentando el número de participantes y se expresa con los [intervalos de confianza](../intervalos-de-confianza-y-valor-p/); el sesgo, no. Un estudio con un millón de personas mal seleccionadas obtiene un intervalo de confianza estrechísimo alrededor de un valor equivocado.

La imagen clásica es la diana: la **precisión** es que los disparos estén agrupados; la **validez** es que estén agrupados en el centro. Los sesgos atacan la [validez interna](../validez-interna-y-externa/) de un estudio. El epidemiólogo David Sackett catalogó en 1979 más de treinta sesgos con nombre propio, y hoy los catálogos superan el centenar, pero casi todos caben en tres grandes familias:

| Familia | Qué falla | Pregunta para detectarlo |
|---|---|---|
| **Sesgo de selección** | Quién entra o quién se queda en el estudio | ¿Los participantes representan bien a la población de la que proceden, y por igual en los grupos que se comparan? |
| **Sesgo de información** (o de medición) | Cómo se miden la exposición o el efecto | ¿Se midió igual de bien en todos los grupos? |
| **Confusión** | Una tercera variable mezcla su efecto con el de la exposición | ¿Hay un factor asociado a la exposición que, por sí solo, cause el efecto? |

Algunos manuales tratan la confusión como un tipo de sesgo y otros como una categoría aparte; tiene su propia ficha. Aquí nos centramos en los dos primeros.

## Sesgo de selección

Aparece cuando la relación entre exposición y efecto **en los participantes** es distinta de la que existe **en la población diana**, por la forma de reclutarlos o de perderlos.

- **Sesgo de Berkson** (o de admisión hospitalaria): descrito por Joseph Berkson en 1946. Si casos y controles se reclutan en el hospital, las probabilidades de ingreso distintas pueden fabricar asociaciones entre enfermedades que en la población no existen.
- **Efecto del trabajador sano:** los trabajadores tienen menos mortalidad que la población general porque para trabajar hay que estar razonablemente sano. Comparar una cohorte laboral con la población general infravalora los riesgos de la exposición laboral (ver [salud laboral](../../prevencion-y-salud-publica/salud-laboral/)).
- **Pérdidas en el seguimiento:** en un [estudio de cohortes](../estudios-de-cohortes/), si abandonan más los expuestos que enferman, el riesgo de los expuestos parecerá menor.
- **Sesgo de no respuesta o de voluntario:** quienes aceptan participar en una encuesta o un cribado suelen ser más sanos, más instruidos y con mejores hábitos.
- **Sesgo de tiempo inmortal:** en cohortes con datos de registros, si se clasifica como «tratado» a quien recibió el fármaco meses después de entrar, ese tiempo previo (en el que por definición no pudo morir) se atribuye erróneamente al tratamiento.

### Ejemplo numérico de sesgo de selección (ejemplo inventado)

En la población, la verdadera odds ratio entre un hábito y una enfermedad es 1. Tenemos 200 casos (100 expuestos y 100 no expuestos) y una población de controles con el mismo 50 % de expuestos. Si los controles se eligen en un servicio donde la exposición está **infrarrepresentada** (por ejemplo, porque a sus pacientes se les ha aconsejado abandonarla) y solo el 30 % están expuestos:

| | Expuestos | No expuestos |
|---|---|---|
| Casos | 100 | 100 |
| Controles (hospital) | 60 | 140 |

OR = (a × d) / (b × c) = (100 × 140) / (100 × 60) = 14.000 / 6.000 = **2,33**.

Sin ninguna relación real, el estudio «encuentra» que la exposición multiplica por más de dos las odds de enfermar. Esto ocurrió de verdad: en 1981 un [estudio de casos y controles](../estudios-de-casos-y-controles/) publicado en *NEJM* asoció el café con el cáncer de páncreas; parte de los controles eran pacientes con enfermedades digestivas que habían reducido el café por consejo médico. Los estudios posteriores no confirmaron la asociación.

## Sesgo de información

Ocurre cuando la exposición, el efecto o ambos se **miden mal** y se clasifica erróneamente a las personas.

- **Clasificación errónea no diferencial:** el error es igual en los dos grupos (por ejemplo, un cuestionario de dieta impreciso para todos). Con una exposición binaria suele **acercar la medida a 1** (diluir el efecto), aunque no siempre, y con más de dos categorías puede ir en cualquier dirección.
- **Clasificación errónea diferencial:** el error es distinto en cada grupo y puede ir en cualquier dirección.
- **Sesgo de memoria (de recuerdo):** las madres de niños con malformaciones recuerdan con más detalle los fármacos tomados en el embarazo que las madres de niños sanos.
- **Sesgo del entrevistador o del observador:** quien conoce si la persona es caso o control pregunta con más insistencia. Se evita con el **enmascaramiento** (ciego).
- **Sesgo de detección o de vigilancia:** los expuestos se exploran más y por eso se les diagnostica más (por ejemplo, más pruebas a quien toma un fármaco vigilado).
- **Efecto Hawthorne:** saberse observado cambia la conducta.

### Ejemplo numérico de clasificación errónea no diferencial (ejemplo inventado)

En una cohorte hay 1.000 expuestos (100 enferman) y 1.000 no expuestos (50 enferman): **RR verdadero = 0,10 / 0,05 = 2,0**. Ahora el cuestionario clasifica mal al 20 % de las personas de cada grupo, por igual en enfermos y sanos: 200 expuestos (20 enfermos) pasan al grupo de no expuestos y 200 no expuestos (10 enfermos) pasan al de expuestos.

- «Expuestos» observados: 800 + 200 = 1.000 personas; enfermos 80 + 10 = 90 → riesgo 0,09.
- «No expuestos» observados: 800 + 200 = 1.000; enfermos 40 + 20 = 60 → riesgo 0,06.
- **RR observado = 0,09 / 0,06 = 1,5.** El efecto real se ha diluido.

## Sesgos propios del cribado

Los programas de [cribado](../criterios-de-un-buen-cribado/) tienen sesgos específicos que hacen que parezcan funcionar mejor de lo que funcionan:

| Sesgo | Qué ocurre | Cómo se evita |
|---|---|---|
| **De adelanto diagnóstico** (*lead time*) | Diagnosticar antes alarga la supervivencia desde el diagnóstico aunque la persona muera el mismo día | Medir **mortalidad** por la enfermedad, no supervivencia |
| **De duración** (*length time*) | El cribado detecta sobre todo tumores lentos, de mejor pronóstico | Ensayos aleatorizados |
| **[Sobrediagnóstico](../sobrediagnostico/)** | Detecta lesiones que nunca habrían dado síntomas; inflan la supervivencia | Comparar incidencia y mortalidad entre grupos aleatorizados |
| **De autoselección** | Quien acude al cribado es más sano | Analizar por intención de cribar |

Por eso los programas de [cribado de cáncer de mama](../../prevencion-y-salud-publica/cribado-de-cancer-de-mama/) o colorrectal se evalúan con [ensayos clínicos aleatorizados](../ensayos-clinicos-aleatorizados/) y mortalidad, no con supervivencia a cinco años.

## Sesgos de publicación y de interpretación

Más allá del estudio individual, la evidencia en conjunto también se sesga: los resultados positivos se publican más y antes (**sesgo de publicación**), los autores destacan los desenlaces favorables (**publicación selectiva de resultados**) y la prensa amplifica lo llamativo. Las [revisiones sistemáticas](../revisiones-sistematicas-y-metaanalisis/) lo buscan con gráficos en embudo y registros de ensayos, y el sistema [GRADE](../piramide-de-la-evidencia-y-grade/) baja la certeza de la evidencia cuando el riesgo de sesgo es alto.

## Cómo se previenen y se evalúan

La mayoría de los sesgos **se previenen en el diseño**; una vez recogidos los datos, poco se puede arreglar.

- **Selección:** definir bien la población de origen, elegir controles de la misma base poblacional que los casos, minimizar y documentar las pérdidas.
- **Información:** instrumentos validados, mismos métodos en todos los grupos, enmascaramiento de entrevistadores y evaluadores, datos de registros recogidos antes del desenlace.
- **Análisis:** análisis de sensibilidad, análisis cuantitativo de sesgos y, en revisiones, herramientas estructuradas: **RoB 2** para ensayos y **ROBINS-I** y **ROBINS-E** (2024) para estudios observacionales de intervenciones y de exposiciones.
- **Publicación:** la guía [STROBE](../../guias-y-recursos/strobe/) pide describir expresamente las fuentes potenciales de sesgo.

**Cuidado con la interpretación**: un estudio que «controla por todo» con técnicas estadísticas avanzadas no corrige un sesgo de selección ni una medición mala. Las técnicas estadísticas ajustan por confusión medida; no rescatan datos mal recogidos.

## Errores frecuentes, también en prensa

- «**Es un estudio con 500.000 personas, así que es fiable**»: el tamaño reduce el azar, no el sesgo.
- «**Los que toman X viven más**»: quizá quienes toman X son los que se cuidan (sesgo del usuario sano), una mezcla de selección y confusión.
- «**La supervivencia del cáncer ha mejorado gracias al cribado**»: puede ser adelanto diagnóstico y sobrediagnóstico; hay que mirar la mortalidad.
- Llamar «sesgo» a la falta de validez externa: que un estudio en hombres de 50 años no se pueda aplicar a niñas no es un sesgo, es un problema de generalización.

## Relación con otras medidas y conceptos

Los sesgos condicionan cualquier medida de asociación: riesgo relativo, odds ratio, [hazard ratio](../hazard-ratio-y-analisis-de-supervivencia/). También afectan a las medidas de rendimiento de pruebas: el sesgo de verificación (confirmar con la prueba de referencia solo a los positivos) infla la [sensibilidad](../sensibilidad-y-especificidad/). Por eso, antes de valorar la [causalidad con los criterios de Bradford Hill](../causalidad-y-criterios-de-bradford-hill/), hay que descartar azar, sesgo y confusión.

## Preguntas de examen típicas

**1. En un estudio de casos y controles sobre fármacos en el embarazo y malformaciones congénitas, ¿qué sesgo es más probable?** Respuesta: el **sesgo de memoria**, un sesgo de información diferencial; se reduce usando registros de prescripción recogidos antes del parto.

**2. Una cohorte de trabajadores de una fábrica tiene una mortalidad un 20 % menor que la población general. ¿Significa que la fábrica protege?** Respuesta: no; probablemente es el **efecto del trabajador sano**, un sesgo de selección. Hay que comparar con otros trabajadores.

**3. ¿Qué ocurre con el sesgo si se duplica el tamaño muestral?** Respuesta: **nada**; se estrecha el intervalo de confianza, pero el error sistemático permanece.

## Fuentes

1. Celentano DD, Szklo M, Farag YMK. *Gordis Epidemiology*. 7.ª ed. Filadelfia: Elsevier; 2024.
2. Higgins JPT, Morgan RL, Rooney AA, et al. A tool to assess risk of bias in non-randomized follow-up studies of exposure effects (ROBINS-E). *Environ Int*. 2024;186:108602.
3. Hernán MA, Robins JM. *Causal Inference: What If*. Boca Raton: Chapman & Hall/CRC; 2020 (revisión en línea de 2024).
4. Lash TL, VanderWeele TJ, Haneuse S, Rothman KJ. *Modern Epidemiology*. 4.ª ed. Filadelfia: Wolters Kluwer; 2021.
5. Sackett DL. Bias in analytic research. *J Chronic Dis*. 1979;32(1-2):51-63.
6. Berkson J. Limitations of the application of fourfold table analysis to hospital data. *Biometrics Bulletin*. 1946;2(3):47-53.
7. MacMahon B, Yen S, Trichopoulos D, Warren K, Nardi G. Coffee and cancer of the pancreas. *N Engl J Med*. 1981;304(11):630-633.
8. Sterne JAC, Savović J, Page MJ, et al. RoB 2: a revised tool for assessing risk of bias in randomised trials. *BMJ*. 2019;366:l4898.
9. Von Elm E, Altman DG, Egger M, et al. The Strengthening the Reporting of Observational Studies in Epidemiology (STROBE) statement. *Lancet*. 2007;370:1453-1457.
