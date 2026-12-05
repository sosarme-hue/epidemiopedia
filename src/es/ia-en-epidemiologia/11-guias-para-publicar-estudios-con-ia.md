---
title: Guías para publicar estudios con IA
desc: CONSORT-AI, SPIRIT-AI, DECIDE-AI, TRIPOD+AI, STARD-AI, TRIPOD-LLM y CHART: qué guía de publicación corresponde a cada estudio que usa inteligencia artificial, qué añaden a las guías clásicas y cómo usarlas para escribir o leer críticamente un artículo.
img: ia-guias-publicacion
img_alt: Estanterías con revistas médicas en la biblioteca de la Liverpool Medical Institution
img_pie: Las guías de publicación indican qué debe contar un artículo para que otros puedan evaluarlo y reproducirlo.
health: si
grupo: Ética y regulación
rel: guias-y-recursos/consort, guias-y-recursos/stard, guias-y-recursos/strobe, guias-y-recursos/prisma, ia-en-epidemiologia/sesgos-equidad-y-validacion-de-algoritmos, ia-en-epidemiologia/modelos-predictivos-de-riesgo-con-ia
---
**En resumen**

- **Qué es:** Un conjunto de listas de comprobación, la mayoría reunidas por la red EQUATOR, que dicen qué información mínima debe publicar un estudio que desarrolla, evalúa o usa un sistema de inteligencia artificial en salud.
- **Para qué sirve en epidemiología:** Para que un artículo cuente lo necesario para juzgar su validez y reproducirlo: qué versión del algoritmo se usó, con qué datos, cómo se trataron los casos dudosos, cómo se validó y en quién falla.
- **Ejemplo real:** **TRIPOD+AI** (*BMJ*, 2024) sustituyó a TRIPOD 2015 como guía para publicar cualquier modelo predictivo, se haya construido con regresión clásica o con aprendizaje automático.
- **Límites:** Una lista de comprobación mejora la transparencia, no la calidad del estudio. Su cumplimiento es todavía irregular y varias guías (para revisiones sistemáticas o estudios de exactitud con IA) siguen en desarrollo.

## Qué es y cómo funciona

Las **guías de publicación** (*reporting guidelines*) nacieron en los años noventa para combatir los artículos incompletos: ensayos que no decían cómo se aleatorizó, estudios observacionales que no explicaban de dónde venían los participantes. Las más conocidas son [CONSORT](../../guias-y-recursos/consort/) para ensayos, [STROBE](../../guias-y-recursos/strobe/) para estudios observacionales, [STARD](../../guias-y-recursos/stard/) para exactitud diagnóstica y [PRISMA](../../guias-y-recursos/prisma/) para revisiones sistemáticas. La red **EQUATOR** (*Enhancing the QUAlity and Transparency Of health Research*) las reúne en su web.

Cuando la intervención o la prueba es un algoritmo, las guías clásicas se quedan cortas. Un lector necesita saber cosas que no existían en un ensayo de un fármaco:

- **Qué versión** del algoritmo se usó y si cambió durante el estudio.
- **Con qué datos** se entrenó, y si los pacientes del estudio estaban entre ellos (riesgo de fuga de datos).
- **Qué entra** en el algoritmo (imágenes, texto, variables), con qué calidad y qué pasa con los datos ausentes o de mala calidad.
- **Qué sale** y cómo se usa: umbral elegido, quién ve el resultado y quién decide.
- **Interacción persona-máquina**: formación de los usuarios, si podían ignorar la recomendación y con qué frecuencia lo hicieron.
- **Análisis de errores**: en qué casos y en qué grupos falla el sistema.

Por eso, desde 2020 se han publicado **extensiones «-AI»** de las guías clásicas y alguna guía nueva. Cada una corresponde a un diseño y a una fase de evaluación.

| Guía (año) | Tipo de estudio | Qué añade |
|---|---|---|
| **SPIRIT-AI** (2020) | Protocolo de ensayo clínico con una intervención de IA | Ítems sobre versión, datos de entrada, interacción y análisis de errores, ya en el protocolo |
| **CONSORT-AI** (2020) | Publicación de un [ensayo clínico aleatorizado](../../conceptos-y-metodos/ensayos-clinicos-aleatorizados/) con IA | Los mismos aspectos, en el informe final |
| **DECIDE-AI** (2022) | Primera evaluación clínica, a pequeña escala y en tiempo real, de un sistema de apoyo a la decisión | Seguridad, factores humanos, curva de aprendizaje y cambios en el algoritmo antes de un ensayo grande |
| **TRIPOD+AI** (2024) | Desarrollo o validación de un modelo predictivo diagnóstico o pronóstico | Sustituye a TRIPOD 2015; equidad, datos, validación, calibración, disponibilidad del código y del modelo |
| **STARD-AI** (2025) | Estudio de exactitud diagnóstica cuyo índice es un sistema de IA | 18 ítems nuevos o modificados sobre STARD 2015: manejo de datos, descripción de la prueba de IA, sesgo algorítmico |
| **TRIPOD-LLM** (2025) | Estudios que desarrollan o evalúan grandes modelos de lenguaje | Versión del modelo, instrucciones (*prompts*), parámetros, evaluación humana |
| **CHART** (2025) | Estudios que evalúan chatbots que dan consejo de salud | 12 ítems y 39 subítems: modelo, *prompts*, criterios de evaluación de las respuestas |
| **CLAIM** (2020; actualizada en 2024) | Estudios de IA en imagen médica | Lista específica de la revista *Radiology: Artificial Intelligence* |

A ellas se suma una herramienta que no es de publicación sino de **evaluación del riesgo de sesgo**: **PROBAST+AI** (*BMJ*, 2025), con 16 preguntas para el desarrollo de un modelo y 18 para su evaluación, que se usa en revisiones sistemáticas de modelos predictivos (ver [sesgos, equidad y validación de algoritmos](../sesgos-equidad-y-validacion-de-algoritmos/)).

### Cómo elegir la guía: un ejemplo

**Ejemplo** (inventado): un equipo de salud pública quiere publicar tres trabajos sobre un algoritmo que predice el riesgo de hospitalización por [gripe](../../enfermedades/gripe/) en personas mayores a partir de la historia de atención primaria.

1. Artículo 1: desarrollo del modelo con datos de 2018-2023 y validación en otra comunidad autónoma → **TRIPOD+AI**.
2. Artículo 2: estudio piloto en diez centros de salud, donde los profesionales ven la puntuación al recomendar la [vacuna de la gripe](../../vacunas/vacuna-de-la-gripe/) → **DECIDE-AI**.
3. Artículo 3: ensayo aleatorizado por conglomerados (centros con y sin el algoritmo), con la cobertura vacunal y las hospitalizaciones como resultados → protocolo con **SPIRIT-AI** y resultados con **CONSORT-AI** (y su extensión para ensayos por conglomerados).

Si además el equipo hubiera usado un gran modelo de lenguaje para extraer variables de las notas clínicas, debería describirlo según **TRIPOD-LLM** (ver [grandes modelos de lenguaje en la investigación](../grandes-modelos-de-lenguaje-en-la-investigacion/) y [procesamiento del lenguaje natural e historias clínicas](../procesamiento-del-lenguaje-natural-e-historias-clinicas/)).

## Estudios y aplicaciones reales

- **El problema de partida**: una revisión sistemática de estudios que comparaban aprendizaje profundo con médicos en imagen médica (Nagendran y cols., *BMJ*, 2020) encontró muy pocos ensayos aleatorizados y estudios prospectivos; la mayoría de los estudios tenía alto riesgo de sesgo y no seguía las guías de publicación existentes. Fue uno de los argumentos para crear las extensiones «-AI».
- **Modelos predictivos**: la revisión viva de modelos de COVID-19 (Wynants y cols., *BMJ*, 2020) mostró que muchos artículos ni siquiera describían bien la población o el resultado, lo que impedía saber si eran útiles; fue un estímulo directo para TRIPOD+AI.
- **Ensayos con IA**: una revisión de ensayos aleatorizados de intervenciones de aprendizaje automático (Plana y cols., *JAMA Network Open*, 2022) encontró que ninguno cumplía todos los ítems de CONSORT-AI y que con frecuencia faltaban el análisis de errores y la descripción de los datos de entrada.
- **Uso en el cribado**: los ensayos de IA en el cribado de cáncer, como MASAI, son el tipo de estudio para el que se pensaron CONSORT-AI y STARD-AI; leerlos con la lista en la mano ayuda a comparar su diseño (ver [IA en el cribado de cáncer](../ia-en-el-cribado-de-cancer/)).

## Qué añaden frente a las guías clásicas

- Obligan a describir el **algoritmo como intervención**: versión, entrenamiento, umbral y forma de uso.
- Ponen el foco en la **validez externa** y en la **equidad**: rendimiento por subgrupos, representatividad de los datos.
- Piden **transparencia** sobre datos y código, o al menos explicar por qué no se comparten.
- Introducen la **interacción persona-máquina**, ausente de las guías clásicas.
- Encajan con la [pirámide de la evidencia y GRADE](../../conceptos-y-metodos/piramide-de-la-evidencia-y-grade/): un estudio bien publicado es más fácil de evaluar y de incluir en una [revisión sistemática](../../conceptos-y-metodos/revisiones-sistematicas-y-metaanalisis/).

## Límites, sesgos y errores frecuentes

- **Cumplir la lista no es hacer un buen estudio**: un modelo sobreajustado, sin validación externa, puede estar perfectamente «publicado según TRIPOD+AI».
- **Cumplimiento irregular**: muchas revistas no exigen las extensiones «-AI» y los revisores no siempre las comprueban.
- **Guías que envejecen**: la tecnología avanza más deprisa que el consenso; CONSORT y SPIRIT se actualizaron en 2025, y sus extensiones de IA, publicadas en 2020, se basan en las versiones anteriores.
- **Proliferación**: hay tantas listas que cuesta elegir; usar la equivocada (por ejemplo, STROBE para un modelo predictivo) es un error habitual.
- **Huecos**: las extensiones para revisiones sistemáticas de estudios con IA y para la evaluación de la calidad de los estudios de exactitud diagnóstica con IA siguen en desarrollo.

## Cómo leer críticamente un estudio que usa IA

1. ¿Qué diseño es (desarrollo de modelo, exactitud diagnóstica, evaluación temprana, ensayo) y qué guía le corresponde?
2. ¿Los autores declaran haberla seguido y adjuntan la lista cumplimentada?
3. ¿Se identifica la **versión** del algoritmo y se dice si cambió durante el estudio?
4. ¿Se describen los datos de entrenamiento y se descarta que los pacientes del estudio estuvieran en ellos?
5. ¿Hay **análisis de errores** y resultados por subgrupos?
6. ¿Están disponibles el código, el modelo o los datos, o se explica por qué no?
7. ¿Se declara el uso de IA generativa en la redacción o el análisis, como piden las revistas?

## Situación en España y Europa

Las guías de publicación no son normas legales, sino requisitos editoriales: las revistas biomédicas, incluidas muchas españolas, piden adjuntar la lista correspondiente al enviar un artículo. Las recomendaciones del ICMJE piden además declarar el uso de herramientas de IA en la redacción y no aceptan que figuren como autoras.

Hay un solapamiento útil con la regulación: el **Reglamento europeo de IA** exige a los sistemas de alto riesgo documentación técnica sobre datos, rendimiento y limitaciones, y los productos sanitarios necesitan evaluación clínica según el Reglamento (UE) 2017/745. Un estudio publicado según TRIPOD+AI, STARD-AI o CONSORT-AI facilita esa evaluación (ver [regulación y ética de la IA en salud](../regulacion-y-etica-de-la-ia-en-salud/)).

## Qué falta por saber

- Si el uso de estas guías mejora de verdad la calidad y la reproducibilidad de los estudios con IA.
- Cómo se actualizarán CONSORT-AI y SPIRIT-AI para adaptarse a CONSORT 2025 y SPIRIT 2025.
- Cómo publicar estudios con modelos que cambian cada pocos meses, como los grandes modelos de lenguaje.

## Preguntas de examen

1. **Un equipo desarrolla un modelo de aprendizaje automático que predice la mortalidad a 30 días tras un ingreso y lo valida en otro hospital. ¿Qué guía debe seguir?** TRIPOD+AI.
2. **¿Qué diferencia hay entre TRIPOD+AI y PROBAST+AI?** TRIPOD+AI dice qué debe contar el artículo (publicación); PROBAST+AI sirve para valorar el riesgo de sesgo y la aplicabilidad del estudio (evaluación crítica).
3. **¿Qué guía corresponde a la primera prueba de un sistema de apoyo a la decisión en la práctica real, con pocos pacientes, antes de un ensayo?** DECIDE-AI.

## Fuentes

1. Liu X, Cruz Rivera S, Moher D, Calvert MJ, Denniston AK; SPIRIT-AI and CONSORT-AI Working Group. Reporting guidelines for clinical trial reports for interventions involving artificial intelligence: the CONSORT-AI extension. *Nat Med*. 2020;26:1364-1374.
2. Cruz Rivera S, Liu X, Chan AW, et al. Guidelines for clinical trial protocols for interventions involving artificial intelligence: the SPIRIT-AI extension. *Nat Med*. 2020;26:1351-1363.
3. Vasey B, Nagendran M, Campbell B, et al. Reporting guideline for the early-stage clinical evaluation of decision support systems driven by artificial intelligence: DECIDE-AI. *Nat Med*. 2022;28:924-933.
4. Collins GS, Moons KGM, Dhiman P, et al. TRIPOD+AI statement: updated guidance for reporting clinical prediction models that use regression or machine learning methods. *BMJ*. 2024;385:e078378.
5. Sounderajah V, et al. The STARD-AI reporting guideline for diagnostic accuracy studies using artificial intelligence. *Nat Med*. 2025;31:3283-3289.
6. Gallifant J, Afshar M, Ameen S, et al. The TRIPOD-LLM reporting guideline for studies using large language models. *Nat Med*. 2025.
7. CHART Collaborative. Reporting guideline for chatbot health advice studies: the CHART statement. *BMC Med*. 2025;23. Publicado simultáneamente en otras revistas.
8. Moons KGM, Damen JAA, Kaul T, et al. PROBAST+AI. *BMJ*. 2025;388:e082505.
9. Mongan J, Moy L, Kahn CE Jr. Checklist for Artificial Intelligence in Medical Imaging (CLAIM). *Radiol Artif Intell*. 2020;2:e200029.
10. Nagendran M, Chen Y, Lovejoy CA, et al. Artificial intelligence versus clinicians: systematic review of design, reporting standards, and claims of deep learning studies. *BMJ*. 2020;368:m689.
11. Plana D, Shung DL, Grimshaw AA, et al. Randomized clinical trials of machine learning interventions in health care: a systematic review. *JAMA Netw Open*. 2022;5:e2233946.
12. EQUATOR Network. Reporting guidelines for artificial intelligence studies. equator-network.org (consultado en diciembre de 2026).
