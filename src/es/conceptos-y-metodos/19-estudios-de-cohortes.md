---
title: Estudios de cohortes
desc: El diseño que sigue en el tiempo a personas expuestas y no expuestas para ver quién enferma. Tipos (prospectivas, históricas, abiertas), cálculo de incidencias y persona-tiempo, ventajas, sesgos típicos y las grandes cohortes, de Framingham a UK Biobank.
img: concep-estudios-de-cohortes
img_alt: Médicos del estudio de Framingham sobre el corazón
img_pie: Un estudio de cohortes parte de la exposición y sigue a las personas en el tiempo hasta que aparece la enfermedad.
health: si
grupo: Diseños de estudio
rel: conceptos-y-metodos/estudios-de-casos-y-controles, conceptos-y-metodos/riesgo-relativo, conceptos-y-metodos/incidencia-y-prevalencia, conceptos-y-metodos/sesgos-en-epidemiologia, personajes/richard-doll-y-austin-bradford-hill, guias-y-recursos/strobe
---
**En resumen**

- **Qué es:** Un estudio observacional que identifica a un grupo de personas **sin la enfermedad**, mide su **exposición** (tabaco, dieta, ocupación, vacunación) y lo **sigue en el tiempo** para comparar cuántos enferman entre expuestos y no expuestos.
- **Cómo se calcula:** Permite medir directamente la incidencia: incidencia acumulada (casos / personas en riesgo) o tasa de incidencia (casos / persona-tiempo), y de ahí el riesgo relativo, la razón de tasas, el hazard ratio y el riesgo atribuible.
- **Cómo se interpreta:** Es el diseño observacional más sólido para estudiar causas, porque asegura que la exposición precede a la enfermedad; aun así, la asociación puede deberse a confusión.
- **Errores frecuentes:** Ignorar las pérdidas de seguimiento, el efecto del trabajador sano, el sesgo de tiempo inmortal y la causalidad inversa; tratar sus resultados como si fueran los de un ensayo aleatorizado.

## Qué es un estudio de cohortes

La palabra viene de la *cohors* romana, la unidad de soldados que marchaba junta. En epidemiología, una **cohorte** es un grupo de personas que comparten una característica de partida y se observan a lo largo del tiempo. La lógica es la del experimento, pero sin asignar la exposición: el investigador **no decide** quién fuma o quién trabaja con amianto, solo lo registra.

El esquema es siempre el mismo:

1. **Definir la población** de partida, libre del desenlace (por ejemplo, adultos sin cardiopatía).
2. **Medir la exposición** al inicio (y, si es posible, repetidamente).
3. **Seguir** a todos durante un tiempo definido.
4. **Registrar los desenlaces** de forma idéntica en expuestos y no expuestos.
5. **Comparar la [incidencia](../incidencia-y-prevalencia/)** entre grupos.

A diferencia del [estudio de casos y controles](../estudios-de-casos-y-controles/), que parte de la enfermedad y mira hacia atrás, la cohorte va de la causa al efecto.

## Tipos de cohortes

| Tipo | Cómo funciona | Ejemplo |
|---|---|---|
| **Prospectiva (concurrente)** | Se mide la exposición ahora y se sigue hacia el futuro | Framingham, desde 1948 |
| **Retrospectiva (histórica)** | Exposición y desenlace ya ocurrieron; se reconstruyen con registros | Trabajadores de una fábrica según sus fichas laborales de los años 70 |
| **Ambispectiva** | Mezcla datos históricos y seguimiento futuro | Cohorte ocupacional que sigue activa |
| **Cerrada (fija)** | Nadie entra después del inicio | Asistentes a un banquete en un brote |
| **Abierta (dinámica)** | Las personas entran y salen; se usa persona-tiempo | Residentes de una región en un registro poblacional |
| **De nacimiento** | Personas nacidas en un periodo concreto | Cohortes británicas de 1946, 1958 y 1970 |

Una variante muy usada en la [investigación de un brote](../../vigilancia-y-control/investigacion-de-un-brote-paso-a-paso/) es la **cohorte retrospectiva de un evento**: se entrevista a todos los asistentes a una comida y se calcula la tasa de ataque según el plato consumido.

## Medidas y fórmulas

Con la tabla 2×2 (a: expuestos enfermos; b: expuestos sanos; c: no expuestos enfermos; d: no expuestos sanos):

- Incidencia acumulada en expuestos: **IAe = a / (a + b)**; en no expuestos: **IAo = c / (c + d)**
- **[Riesgo relativo](../riesgo-relativo/): RR = IAe / IAo**
- **[Riesgo atribuible](../riesgo-atribuible-y-fraccion-atribuible/): RA = IAe − IAo**
- Con seguimientos desiguales: **tasa de incidencia = casos / persona-tiempo** y **razón de tasas = tasa en expuestos / tasa en no expuestos**
- Con tiempo hasta el evento: curvas de Kaplan-Meier y modelo de Cox, que da el **[hazard ratio](../hazard-ratio-y-analisis-de-supervivencia/)**

### Ejemplo resuelto: persona-tiempo

**Ejemplo (datos inventados).** Una cohorte abierta sigue a trabajadores expuestos y no expuestos a un disolvente. Cada persona contribuye con los años que permanece en el estudio sin enfermar.

| Grupo | Personas | Persona-años | Casos | Tasa por 1.000 persona-años |
|---|---|---|---|---|
| Expuestos | 800 | 5.000 | 40 | 40 / 5.000 × 1.000 = **8,0** |
| No expuestos | 1.200 | 10.000 | 20 | 20 / 10.000 × 1.000 = **2,0** |

1. **Razón de tasas** = 8,0 / 2,0 = **4,0**.
2. **Diferencia de tasas** = 8,0 − 2,0 = **6 casos por 1.000 persona-años** atribuibles a la exposición.
3. Si una persona entra en el estudio y se pierde a los 2 años, aporta 2 persona-años: no se «tira» su información, pero tampoco se supone que siguió sana.

Las tablas de una cohorte cerrada pueden comprobarse con la [calculadora de tabla 2×2](../../calculadoras/calculadora-de-tabla-2-2/).

## Ventajas y limitaciones

| Ventajas | Limitaciones |
|---|---|
| Asegura la **secuencia temporal** (exposición antes del desenlace) | Cara y lenta para enfermedades de latencia larga |
| Mide la **incidencia** directamente y permite calcular RR y RA | Ineficiente para **enfermedades raras** (harían falta cohortes enormes) |
| Estudia **varios desenlaces** de una misma exposición | **Pérdidas de seguimiento** que pueden sesgar |
| Útil para **exposiciones raras** si se elige una cohorte expuesta (ocupacional) | La exposición puede cambiar con el tiempo |
| Menos sesgo de memoria: la exposición se mide antes del desenlace | Sigue expuesta a **confusión**, porque la exposición no se asigna al azar |

## Sesgos típicos

- **Pérdidas de seguimiento diferenciales:** si los expuestos que enferman abandonan más el estudio, el RR se infraestima.
- **Efecto del trabajador sano:** los trabajadores tienen menor mortalidad que la población general porque para trabajar hay que estar razonablemente sano; comparar una cohorte laboral con la población general infraestima el riesgo.
- **Sesgo de información en el desenlace:** si se vigila más a los expuestos, se les diagnostica más.
- **Sesgo de tiempo inmortal:** clasificar como «expuesto» a quien recibió un fármaco a los 6 meses, contando como expuestos esos 6 meses en los que no podía morir (porque, si no, no habría llegado a recibirlo), crea un falso efecto protector.
- **Causalidad inversa:** la enfermedad preclínica cambia la exposición (perder peso antes del diagnóstico de un cáncer hace parecer que la delgadez es de riesgo).
- **Confusión:** el ejemplo clásico es el de los bebedores de café y el cáncer de pulmón, confundido por el tabaco (ver [confusión y modificación del efecto](../confusion-y-modificacion-del-efecto/) y [sesgos en epidemiología](../sesgos-en-epidemiologia/)).

**Cuidado con la interpretación**

Una cohorte enorme da intervalos de confianza estrechísimos, pero **la precisión no elimina el sesgo**. Las cohortes observacionales sugirieron durante años que la terapia hormonal de la menopausia protegía del infarto; el ensayo Women's Health Initiative (2002) no lo confirmó. Parte de la explicación fue que las mujeres que tomaban hormonas tenían mejor nivel socioeconómico y hábitos más sanos, y el momento de inicio del tratamiento. Por eso hoy se diseñan los análisis de cohortes **emulando un ensayo diana** (*target trial emulation*), con una declaración específica para publicarlos, TARGET (2025).

## Grandes cohortes de la historia

- **Médicos británicos (1951).** [Richard Doll y Austin Bradford Hill](../../personajes/richard-doll-y-austin-bradford-hill/) enviaron un cuestionario sobre tabaco a los médicos del Reino Unido y siguieron su mortalidad. El primer informe (*BMJ*, 1954) confirmó la relación del tabaco con el cáncer de pulmón; el seguimiento a 50 años (*BMJ*, 2004) mostró que los fumadores habituales morían unos 10 años antes y que dejarlo a los 30 años evitaba casi todo el exceso de riesgo (ver [tabaquismo](../../enfermedades/tabaquismo/)).
- **Framingham (1948).** Siguió a 5.209 adultos de Framingham (Massachusetts) y acuñó la expresión «factor de riesgo»: identificó la hipertensión, el colesterol y el tabaco como causas de [enfermedad cardiovascular](../../enfermedades/enfermedad-cardiovascular/). Sigue activa con los hijos y nietos de los participantes.
- **Nurses' Health Study (1976).** Más de 120.000 enfermeras estadounidenses; aportó gran parte de lo que sabemos sobre anticonceptivos orales, dieta y cáncer.
- **UK Biobank (2006-2010).** Unas 500.000 personas de 40 a 69 años con muestras biológicas, genotipado e imagen; es una de las bases de datos de salud más usadas del mundo.
- **En España**, el **Proyecto SUN** (Seguimiento Universidad de Navarra, desde 1999) y la participación española en la cohorte europea **EPIC** han estudiado la dieta mediterránea, la obesidad y el cáncer.

Las cohortes también se usan para estimar la [efectividad de las vacunas](../../vacunas/eficacia-y-efectividad-vacunal/) a partir de registros de vacunación vinculados con datos de hospitalización.

## Cómo se publica

La guía [STROBE](../../guias-y-recursos/strobe/) indica qué debe informar un estudio de cohortes: criterios de elegibilidad, fuentes y métodos de seguimiento, número de pérdidas y motivos, persona-tiempo, estimaciones crudas y ajustadas con sus intervalos de confianza, y qué variables de confusión se ajustaron y por qué. Para las cohortes que emulan un ensayo, la declaración TARGET (2025) añade la descripción del ensayo diana (elegibilidad, estrategias de tratamiento, inicio del seguimiento, contraste causal).

## Relación con otros diseños

| Diseño | Parte de | Mide | Mejor para |
|---|---|---|---|
| Cohortes | Exposición | Incidencia, RR, RA | Exposiciones raras, varios desenlaces |
| [Casos y controles](../estudios-de-casos-y-controles/) | Enfermedad | [Odds ratio](../odds-ratio/) | Enfermedades raras, latencia larga |
| [Ensayo aleatorizado](../ensayos-clinicos-aleatorizados/) | Exposición asignada al azar | RR, NNT | Evaluar intervenciones |
| Transversal | Un momento | Prevalencia | Planificar servicios |

Dentro de una cohorte se pueden anidar estudios de casos y controles (*nested case-control*) o diseños caso-cohorte, que ahorran costes al analizar muestras biológicas solo en una parte de los participantes. Su papel en el razonamiento causal se resume en los [criterios de Bradford Hill](../causalidad-y-criterios-de-bradford-hill/).

## Preguntas de examen típicas

**1. ¿Qué medida de asociación se calcula directamente en un estudio de cohortes?**
El riesgo relativo (o razón de tasas, o hazard ratio), porque se conoce la incidencia en expuestos y no expuestos.

**2. ¿Por qué no es eficiente un estudio de cohortes para una enfermedad muy rara?**
Porque haría falta seguir a muchísimas personas durante mucho tiempo para reunir suficientes casos; para eso es preferible un estudio de casos y controles.

**3. Una cohorte de trabajadores de una fábrica muestra una mortalidad inferior a la de la población general. ¿Qué sesgo puede explicarlo?**
El efecto del trabajador sano: la población activa está más sana que la general, que incluye a personas enfermas o con discapacidad.

## Fuentes

1. Doll R, Hill AB. The mortality of doctors in relation to their smoking habits: a preliminary report. *BMJ*. 1954;1(4877):1451-1455.
2. Doll R, Peto R, Boreham J, Sutherland I. Mortality in relation to smoking: 50 years' observations on male British doctors. *BMJ*. 2004;328(7455):1519.
3. Dawber TR, Meadors GF, Moore FE. Epidemiological approaches to heart disease: the Framingham Study. *Am J Public Health*. 1951;41(3):279-286.
4. Sudlow C, Gallacher J, Allen N, et al. UK Biobank: an open access resource for identifying the causes of a wide range of complex diseases of middle and old age. *PLoS Med*. 2015;12(3):e1001779.
5. von Elm E, Altman DG, Egger M, et al. The Strengthening the Reporting of Observational Studies in Epidemiology (STROBE) statement. *Lancet*. 2007;370(9596):1453-1457.
6. Cashin AG, Hansford HJ, Hernán MA, et al. Transparent reporting of observational studies emulating a target trial: the TARGET statement. *BMJ*. 2025;390:e087179.
7. Celentano DD, Szklo M, Farag YMK. *Gordis Epidemiology*. 7.ª ed. Filadelfia: Elsevier; 2024.
8. Hernán MA, Robins JM. *Causal Inference: What If*. Boca Raton: Chapman & Hall/CRC; 2025 (versión en línea revisada, 2024).
9. Rothman KJ, Greenland S, Lash TL, VanderWeele TJ, Haneuse S. *Modern Epidemiology*. 4.ª ed. Filadelfia: Wolters Kluwer; 2021.
