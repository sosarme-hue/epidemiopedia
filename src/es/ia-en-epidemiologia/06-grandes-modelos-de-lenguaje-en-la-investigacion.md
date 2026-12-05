---
title: Grandes modelos de lenguaje en la investigación
desc: ChatGPT y sus parientes ya escriben código, resumen artículos y criban referencias para revisiones sistemáticas. Qué hacen bien, qué inventan, qué dicen los estudios y las revistas, y cómo usarlos en epidemiología sin perder el rigor.
img: ia-grandes-modelos-lenguaje
img_alt: Ilustración de una persona investigadora frente a una pantalla con un asistente de texto
img_pie: Los grandes modelos de lenguaje son asistentes útiles, pero cada dato que producen debe comprobarse.
health: si
grupo: Métodos
rel: ia-en-epidemiologia/procesamiento-del-lenguaje-natural-e-historias-clinicas, conceptos-y-metodos/revisiones-sistematicas-y-metaanalisis, guias-y-recursos/prisma, ia-en-epidemiologia/guias-para-publicar-estudios-con-ia, ia-en-epidemiologia/regulacion-y-etica-de-la-ia-en-salud
---
**En resumen**

- **Qué es:** Un gran modelo de lenguaje (en inglés, *large language model* o LLM) es un programa entrenado con enormes cantidades de texto para predecir la palabra siguiente; de ahí sale su capacidad de redactar, resumir, traducir, clasificar y escribir código. ChatGPT, Claude, Gemini o Llama son ejemplos.
- **Para qué sirve en epidemiología:** Como asistente en tareas laboriosas: cribar títulos y resúmenes en revisiones sistemáticas, extraer datos de artículos o de informes, escribir y depurar código de análisis, codificar respuestas abiertas de encuestas o preparar borradores.
- **Ejemplo real:** En un estudio publicado en *Scientific Reports* (2023), el 55 % de las referencias bibliográficas generadas por GPT-3.5 y el 18 % de las de GPT-4 eran inventadas. Por eso nunca se debe aceptar una cita sin comprobarla.
- **Límites:** Inventan con aplomo («alucinaciones»), cambian de versión sin aviso, no son reproducibles por defecto y no deben recibir datos personales de pacientes fuera de entornos autorizados. La responsabilidad del trabajo sigue siendo del investigador.

## Qué es y cómo funciona

Un gran modelo de lenguaje es una red neuronal de tipo **transformador** (la arquitectura se describió en 2017) con miles de millones de parámetros. Se entrena en dos fases:

1. **Preentrenamiento**: lee una cantidad gigantesca de texto (páginas web, libros, artículos, código) y aprende a predecir la siguiente palabra (o fragmento de palabra, llamado *token*). Para hacerlo bien, el modelo acaba capturando gramática, hechos, razonamientos frecuentes y estilos.
2. **Ajuste**: se le enseña a seguir instrucciones y a responder de forma útil y prudente, con ejemplos escritos por personas y con la valoración humana de sus respuestas.

La idea clave para un epidemiólogo: **el modelo produce el texto más plausible, no el más verdadero**. Cuando conoce bien un tema, plausible y verdadero coinciden. Cuando no, rellena el hueco con algo que suena bien: una cifra, un autor o un DOI inexistentes.

### En qué se diferencia de otras herramientas

| Herramienta | Qué hace | Riesgo principal |
|---|---|---|
| Buscador bibliográfico (PubMed) | Encuentra documentos que existen | Perder artículos por una mala estrategia |
| Programa estadístico (R, Stata) | Calcula exactamente lo que se le pide | Pedirle el análisis equivocado |
| [PLN clásico](../procesamiento-del-lenguaje-natural-e-historias-clinicas/) | Extrae conceptos definidos de antemano | Baja sensibilidad ante textos nuevos |
| **Gran modelo de lenguaje** | Genera texto nuevo a partir de una instrucción | **Inventar** datos o citas; resultados que cambian entre ejecuciones |

### Un ejemplo concreto (ejemplo didáctico)

Una residente prepara una revisión sobre [vacunas frente al VRS](../../vacunas/vacunas-frente-al-vrs/) en mayores y obtiene 4.000 referencias. Pide a un LLM que clasifique cada título y resumen como «incluir» o «excluir» según sus criterios. Para saber si puede fiarse, compara las decisiones del modelo con las de dos revisores humanos en 500 referencias. Si de 40 artículos relevantes el modelo solo marca 34, su **sensibilidad es del 85 %** (34/40): perdería uno de cada siete estudios, algo inaceptable en una [revisión sistemática](../../conceptos-y-metodos/revisiones-sistematicas-y-metaanalisis/). Puede usarse como **segundo revisor** o para priorizar, pero no como único filtro.

## Estudios y aplicaciones reales

### Conocimiento médico: aprobar exámenes no es hacer ciencia

- **Med-PaLM** (Singhal y colaboradores, *Nature*, 2023) alcanzó un 67,6 % en preguntas tipo examen de licencia médica de Estados Unidos (MedQA), por encima del umbral de aprobado; versiones posteriores y modelos generales más recientes superaron ampliamente esa cifra.
- Estos resultados miden **conocimiento en preguntas de opción múltiple**, no la capacidad de diseñar un estudio, valorar un [sesgo](../../conceptos-y-metodos/sesgos-en-epidemiologia/) o interpretar datos reales.

### Referencias inventadas

- **Walters y Wilder** (*Scientific Reports*, 2023) pidieron revisiones breves sobre 42 temas: de 636 citas, eran inventadas el **55 % con GPT-3.5 y el 18 % con GPT-4**; además, muchas de las citas reales tenían errores sustanciales (43 % y 24 %).
- Los modelos con acceso a buscadores reducen el problema, pero no lo eliminan: pueden citar un artículo real para una afirmación que el artículo no contiene.

### Revisiones sistemáticas

Se ha probado el uso de LLM para el cribado de referencias, la extracción de datos y la valoración del riesgo de sesgo, con resultados muy variables según la tarea y el tema. En **noviembre de 2025**, Cochrane, la Campbell Collaboration, JBI y la Collaboration for Environmental Evidence publicaron una **declaración conjunta sobre el uso de IA en la síntesis de la evidencia**, basada en las recomendaciones **RAISE**: se permite usar IA si se demuestra que no compromete el rigor, con supervisión humana, y hay que declarar la herramienta, la versión, la fecha y en qué fases se usó. Encaja con los principios de [PRISMA](../../guias-y-recursos/prisma/) y [GRADE](../../conceptos-y-metodos/piramide-de-la-evidencia-y-grade/): todo lo que influye en el resultado debe ser transparente.

### Cuánta ciencia se escribe ya con LLM

Kobak y colaboradores (*Science Advances*, 2025) analizaron más de 15 millones de resúmenes de PubMed y detectaron un aumento brusco de palabras típicas de estos modelos (como *delves*, «profundiza»). Estimaron que **al menos el 13,5 % de los resúmenes de 2024** se procesaron con un LLM, con cifras mucho mayores en algunos países y revistas.

### Extracción de información en salud pública

Los LLM se están probando para clasificar noticias de brotes en sistemas de inteligencia epidémica (ver [IA en la vigilancia y la detección de brotes](../ia-en-la-vigilancia-y-la-deteccion-de-brotes/)), para extraer variables de informes clínicos y para codificar respuestas abiertas de encuestas. En casi todos los casos los mejores resultados se obtienen con **supervisión humana** y validación frente a un patrón de referencia.

## Ventajas frente a los métodos clásicos

- **Ahorro de tiempo** en tareas repetitivas: primer cribado, borradores de código, traducción de protocolos.
- **Barrera técnica menor**: un epidemiólogo sin formación en programación puede obtener un primer esqueleto de un análisis en R o Python y entenderlo línea a línea.
- **Flexibilidad**: la misma herramienta sirve para clasificar textos, resumir y reformular sin entrenar un modelo nuevo.
- **Accesibilidad lingüística**: facilita leer literatura en otros idiomas o redactar en inglés.

## Límites, sesgos y errores frecuentes

- **Alucinaciones**: cifras, estudios, autores y DOI inexistentes; también errores sutiles en artículos reales.
- **Errores de cálculo y de método**: pueden proponer un análisis inadecuado (por ejemplo, ignorar la [confusión](../../conceptos-y-metodos/confusion-y-modificacion-del-efecto/) o confundir [odds ratio](../../conceptos-y-metodos/odds-ratio/) con [riesgo relativo](../../conceptos-y-metodos/riesgo-relativo/)) y defenderlo con seguridad.
- **Falta de reproducibilidad**: la misma pregunta da respuestas distintas; el proveedor actualiza el modelo y el resultado cambia. Hay que guardar instrucciones, versión, fecha y salidas.
- **Contaminación de las evaluaciones**: si las preguntas de un examen o un conjunto de datos estaban en el texto de entrenamiento, el rendimiento se sobreestima (una forma de fuga de datos).
- **Sesgos**: reflejan los sesgos de los textos con los que se entrenaron, con más información sobre países ricos y en inglés.
- **Privacidad**: pegar datos de pacientes en un servicio comercial puede vulnerar el Reglamento General de Protección de Datos. Solo deben usarse entornos aprobados por la institución.
- **Autoría y responsabilidad**: según el ICMJE y el COPE, una IA **no puede ser autora** de un artículo; los autores responden de todo el contenido y deben declarar su uso.

## Cómo leer críticamente un estudio que usa un LLM

1. ¿Se indica **qué modelo, qué versión y en qué fecha** se usó?
2. ¿Se publican las **instrucciones** (*prompts*) completas?
3. ¿Se comparó con un **patrón de referencia humano**, con sensibilidad, especificidad o acuerdo (kappa)?
4. ¿Se repitió la tarea varias veces para medir la **variabilidad** de las respuestas?
5. ¿Los datos de evaluación podían estar **en el entrenamiento** del modelo?
6. ¿Se revisó por personas cada dato que entra en el análisis final?
7. ¿Dónde se procesaron los datos y con qué garantías de **protección de datos**?
8. ¿Sigue la guía **TRIPOD-LLM** (*Nature Medicine*, 2025)? Ver [guías para publicar estudios con IA](../guias-para-publicar-estudios-con-ia/).

**Importante**: un gran modelo de lenguaje no es una fuente. Es un asistente cuyas afirmaciones deben verificarse en la fuente primaria, igual que se verifica una cifra leída en prensa.

## Situación en España y Europa

- **Reglamento europeo de IA** (2024/1689): los modelos de uso general están sujetos a obligaciones de transparencia desde agosto de 2025; la investigación científica tiene excepciones, pero un uso clínico o de salud pública con decisiones sobre personas puede ser de alto riesgo. Ver [regulación y ética de la IA en salud](../regulacion-y-etica-de-la-ia-en-salud/).
- **OMS**: orientaciones sobre ética y gobernanza de los grandes modelos multimodales en salud (enero de 2024), con recomendaciones para gobiernos, desarrolladores y usuarios.
- **España**: en enero de 2025 se presentó **ALIA**, infraestructura pública de modelos de lenguaje abiertos en castellano y lenguas cooficiales coordinada por el Barcelona Supercomputing Center; su uso en investigación sanitaria está empezando.
- Muchas universidades y centros de investigación españoles han publicado guías internas sobre el uso de IA generativa en docencia e investigación; conviene consultar la de la propia institución.

## Qué falta por saber

- Si el cribado y la extracción de datos con LLM mantienen una sensibilidad suficiente **en temas distintos** de los ya estudiados.
- Cómo garantizar la **reproducibilidad** cuando los modelos comerciales cambian o desaparecen.
- Qué efecto tendrá la escritura masiva con LLM en la **calidad de la literatura** y en la revisión por pares.
- Cómo usar modelos abiertos instalados localmente para trabajar con datos sanitarios sin sacarlos de la institución.

## Preguntas de examen

**1. ¿Por qué un LLM puede inventar una referencia bibliográfica?**
Porque genera el texto más probable según lo aprendido, no consulta una base de datos; si la cita «suena» plausible, la produce aunque no exista.

**2. Un LLM criba referencias para una revisión con especificidad del 95 % y sensibilidad del 80 %. ¿Puede sustituir a los revisores humanos?**
No: perdería uno de cada cinco estudios relevantes. Puede servir de segundo revisor o para priorizar la lectura, con verificación humana.

**3. ¿Puede figurar ChatGPT como autor de un artículo?**
No. Según el ICMJE y el COPE, la autoría exige responsabilidad sobre el trabajo, algo que una herramienta no puede asumir; su uso debe declararse en los métodos o los agradecimientos.

## Fuentes

1. Walters WH, Wilder EI. Fabrication and errors in the bibliographic citations generated by ChatGPT. *Sci Rep*. 2023;13:14045.
2. Singhal K, Azizi S, Tu T, et al. Large language models encode clinical knowledge. *Nature*. 2023;620:172-180.
3. Kobak D, González-Márquez R, Horvát EÁ, Lause J. Delving into LLM-assisted writing in biomedical publications through excess vocabulary. *Sci Adv*. 2025;11(27):eadt3813.
4. Cochrane, Campbell Collaboration, JBI, Collaboration for Environmental Evidence. Position statement on artificial intelligence (AI) use in evidence synthesis. *Cochrane Database Syst Rev*. Noviembre de 2025.
5. Gallifant J, Afshar M, Ameen S, et al. The TRIPOD-LLM reporting guideline for studies using large language models. *Nat Med*. 2025;31(1):60-69.
6. Organización Mundial de la Salud. *Ethics and governance of artificial intelligence for health: guidance on large multi-modal models*. Ginebra: OMS; 2024.
7. International Committee of Medical Journal Editors. *Recommendations for the Conduct, Reporting, Editing, and Publication of Scholarly Work in Medical Journals*. Actualización vigente. icmje.org
8. Reglamento (UE) 2024/1689 del Parlamento Europeo y del Consejo, de 13 de junio de 2024, de inteligencia artificial. *Diario Oficial de la Unión Europea*. 2024.
9. Vaswani A, Shazeer N, Parmar N, et al. Attention is all you need. *Advances in Neural Information Processing Systems*. 2017;30.
