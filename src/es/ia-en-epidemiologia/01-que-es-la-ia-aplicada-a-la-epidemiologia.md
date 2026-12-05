---
title: Qué es la IA aplicada a la epidemiología
desc: Qué significa de verdad «inteligencia artificial» cuando se habla de salud pública: aprendizaje supervisado, no supervisado, redes neuronales y grandes modelos de lenguaje, explicados para epidemiólogos, con ejemplos reales, límites y lo que exige la normativa europea.
img: ia-que-es
img_alt: Esquema abstracto de datos que entran en un algoritmo y salen como predicciones
img_pie: Un algoritmo de IA aprende patrones de los datos con los que se entrena; su utilidad depende de esos datos y de cómo se valida.
health: si
grupo: Fundamentos
rel: ia-en-epidemiologia/aprendizaje-automatico-frente-a-estadistica-clasica, ia-en-epidemiologia/modelos-predictivos-de-riesgo-con-ia, ia-en-epidemiologia/inferencia-causal-y-aprendizaje-automatico, novedades/inteligencia-artificial-en-epidemiologia, conceptos-y-metodos/sensibilidad-y-especificidad, conceptos-y-metodos/validez-interna-y-externa
---
**En resumen**

- **Qué es:** Un conjunto de técnicas informáticas que **aprenden patrones a partir de datos** en lugar de seguir reglas escritas a mano. En epidemiología se usan sobre todo el aprendizaje automático (*machine learning*), las redes neuronales profundas y, desde 2022, los grandes modelos de lenguaje.
- **Para qué sirve en epidemiología:** Para **predecir** (quién enfermará, cuántos casos habrá la semana que viene), **clasificar** (una radiografía, un informe, una noticia), **extraer información** de textos e imágenes y **ordenar grandes volúmenes de datos** para que los revise una persona.
- **Ejemplo real:** En 2018 la FDA autorizó IDx-DR, primer sistema autónomo de diagnóstico de retinopatía diabética, tras un estudio prospectivo con 900 personas (sensibilidad del 87 %, especificidad del 91 %).
- **Límites:** Un algoritmo hereda los sesgos de sus datos, puede **sobreajustarse**, falla cuando la población cambia y **no distingue correlación de causa**. Casi toda la evidencia es retrospectiva.

## Qué es y cómo funciona

«Inteligencia artificial» es una etiqueta amplia y algo engañosa. En salud pública casi nunca hablamos de máquinas que piensan, sino de **programas que ajustan millones de parámetros para que su salida se parezca lo más posible a un resultado conocido**. Para un epidemiólogo, la idea es familiar: es **una regresión muy flexible**, con más variables, más interacciones y menos hipótesis previas que la regresión logística.

### Las cuatro familias que conviene conocer

| Familia | Qué hace | Analogía epidemiológica | Ejemplo en salud pública |
|---|---|---|---|
| **Aprendizaje supervisado** | Aprende a predecir una etiqueta conocida (enfermo/sano, número de casos) | Una prueba diagnóstica o un modelo de pronóstico | Predecir el ingreso por gripe a partir de la historia clínica |
| **Aprendizaje no supervisado** | Busca grupos o estructuras sin etiqueta previa | Análisis de conglomerados, detección de agregaciones | Identificar fenotipos de multimorbilidad en atención primaria |
| **Aprendizaje profundo** (redes neuronales) | Aprende directamente de imágenes, sonido o texto en bruto | Un lector experto que ha visto millones de casos | Lectura de retinografías, mamografías o radiografías de tórax |
| **Grandes modelos de lenguaje** | Leen, resumen, clasifican y generan texto | Un ayudante que codifica y resume documentos | Extraer variables de informes, apoyar revisiones sistemáticas |

### Cómo «aprende» un algoritmo: un ejemplo

Un servicio de salud pública quiere anticipar qué semanas habrá un pico de consultas por gastroenteritis en una ciudad.

1. **Datos de entrenamiento.** Reúne diez años de datos semanales: consultas, temperatura, festivos, ventas de antidiarreicos, carga de norovirus en [aguas residuales](../../vigilancia-y-control/vigilancia-de-aguas-residuales/).
2. **Objetivo.** Define qué quiere predecir: «la semana que viene se superará el umbral epidémico, sí o no».
3. **Ajuste.** El algoritmo (por ejemplo, un bosque aleatorio, que combina cientos de árboles de decisión) prueba combinaciones de variables y umbrales hasta acertar lo más posible.
4. **Validación.** Se reservan los dos últimos años, que el modelo **nunca ha visto**, para medir cuánto acierta de verdad.
5. **Uso y seguimiento.** Si funciona, se integra en la [vigilancia epidemiológica](../../vigilancia-y-control/vigilancia-epidemiologica/) y se revisa cada temporada.

**Ejemplo** (datos inventados): en los años de validación hubo 12 semanas epidémicas. El modelo dio la alerta en 10 de ellas (sensibilidad 10/12 = 83 %) y dio 8 falsas alarmas en las 92 semanas sin pico (especificidad 84/92 = 91 %). De las 18 alertas, 10 fueron reales: **valor predictivo positivo 10/18 = 56 %**. Casi la mitad de las alarmas serían en falso, una consecuencia directa de que los picos son poco frecuentes, como explica la ficha de [valores predictivos y teorema de Bayes](../../conceptos-y-metodos/valores-predictivos-y-teorema-de-bayes/).

La lección es que **un algoritmo se evalúa como cualquier prueba**: con [sensibilidad y especificidad](../../conceptos-y-metodos/sensibilidad-y-especificidad/), valores predictivos, calibración y, sobre todo, con datos distintos de los que sirvieron para construirlo.

## Estudios y aplicaciones reales

La ficha de novedades sobre [inteligencia artificial en epidemiología](../../novedades/inteligencia-artificial-en-epidemiologia/) repasa los ensayos de cribado mamográfico (MASAI, PRAIM), el sistema EIOS de la OMS y fracasos célebres como Google Flu Trends. Aquí añadimos otros ejemplos que ilustran los distintos usos.

### Diagnóstico autónomo en atención primaria: IDx-DR (2018)

La [diabetes tipo 2](../../enfermedades/diabetes-tipo-2/) exige revisar la retina cada uno o dos años, y muchas personas no lo hacen. El sistema IDx-DR (hoy LumineticsCore) analiza retinografías sin intervención del médico. En un **ensayo prospectivo en 10 centros de atención primaria de Estados Unidos con 900 personas** con diabetes, detectó la retinopatía más que leve con una **sensibilidad del 87,2 %** y una **especificidad del 90,7 %** frente al patrón de referencia (Abràmoff y colaboradores, *npj Digital Medicine*, 2018). La FDA lo autorizó en abril de 2018: fue el primer dispositivo de IA autónomo aprobado en medicina. Es un buen ejemplo porque se **evaluó de forma prospectiva** frente a un patrón de referencia independiente.

### Vigilancia basada en eventos: HealthMap

Desde 2006, el sistema **HealthMap** (Boston Children's Hospital) rastrea automáticamente noticias y avisos oficiales en varios idiomas y los clasifica por enfermedad y lugar. En marzo de 2014 recogió informes de una «fiebre hemorrágica misteriosa» en Guinea días antes de que la OMS anunciara el brote de [ébola en África Occidental](../../brotes-y-pandemias/ebola-en-africa-occidental-2014-2016/). Los algoritmos **filtran y priorizan** señales que después verifica un epidemiólogo: así hay que entender la [IA en la vigilancia y la detección de brotes](../ia-en-la-vigilancia-y-la-deteccion-de-brotes/).

### La avalancha de modelos de COVID-19

La revisión sistemática viva de Wynants y colaboradores (*BMJ*, 2020, con actualizaciones posteriores) evaluó cientos de modelos de diagnóstico y pronóstico de [COVID-19](../../enfermedades/covid-19/) y encontró que **casi todos tenían alto riesgo de sesgo**: muestras pequeñas, sobreajuste y falta de validación externa. Roberts y colaboradores (*Nature Machine Intelligence*, 2021) revisaron 62 estudios de aprendizaje automático con radiografías y TAC de tórax y concluyeron que **ninguno estaba listo para uso clínico**.

## Ventajas frente a los métodos clásicos

- **Datos no estructurados:** imágenes, texto libre de historias clínicas o noticias, que la estadística clásica no maneja bien (ver [procesamiento del lenguaje natural e historias clínicas](../procesamiento-del-lenguaje-natural-e-historias-clinicas/)).
- **Muchas variables e interacciones** sin especificarlas una a una.
- **Escala y automatización:** revisar miles de señales, imágenes o resúmenes de artículos al día.

En datos tabulares sencillos, sin embargo, la ventaja suele ser pequeña o nula frente a una buena regresión, como se explica en [aprendizaje automático frente a estadística clásica](../aprendizaje-automatico-frente-a-estadistica-clasica/).

## Límites, sesgos y errores frecuentes

- **Sobreajuste:** rendimiento brillante en los datos de desarrollo y mediocre fuera.
- **Fuga de datos (*data leakage*):** información del resultado se cuela en los predictores (por ejemplo, incluir la prescripción de un antibiótico para predecir una infección). El modelo parece excelente y no sirve.
- **Falta de validación externa:** el mismo modelo puede fallar en otro centro, otro país u otra época (problema de [validez externa](../../conceptos-y-metodos/validez-interna-y-externa/)).
- **Opacidad:** saber qué variables pesan no explica por qué.
- **Deriva de los datos:** cambian los aparatos, los códigos o la población.
- **Sesgos heredados:** si un grupo está infrarrepresentado o mal medido en los datos, el algoritmo rinde peor en él (ver [sesgos, equidad y validación de algoritmos](../sesgos-equidad-y-validacion-de-algoritmos/)). Son [sesgos](../../conceptos-y-metodos/sesgos-en-epidemiologia/) clásicos con otra cara.
- **Confundir predicción con causa:** que una variable «pese» mucho en el modelo no significa que modificarla cambie el resultado. **Correlación no es causalidad**, también en IA (ver [inferencia causal y aprendizaje automático](../inferencia-causal-y-aprendizaje-automatico/)).

**Cuidado con la interpretación**: un área bajo la curva alta en un estudio retrospectivo de un solo centro no demuestra que el algoritmo mejore la salud de nadie. Lo que importa es si, al usarlo, **mejoran los resultados de salud** sin daños añadidos como el [sobrediagnóstico](../../conceptos-y-metodos/sobrediagnostico/).

## Cómo leer críticamente un estudio que usa IA

1. **¿Qué pregunta responde?** Describir, predecir o estimar un efecto causal no son lo mismo.
2. **¿De dónde salen los datos?** ¿Se parecen a mi población?
3. **¿Cómo se definió el resultado?** ¿Patrón de referencia independiente o códigos administrativos?
4. **¿Hubo fuga de datos?** ¿Algún predictor se mide después del resultado o depende de él?
5. **¿Se separaron bien los datos?** Por paciente y por tiempo, no por registro.
6. **¿Hay validación externa?** En otro centro u otro periodo, idealmente por otro equipo.
7. **¿Se informa la calibración**, no solo la discriminación (AUC)?
8. **¿Se analiza el rendimiento por subgrupos** (sexo, edad, origen, nivel socioeconómico)?
9. **¿Es prospectivo o retrospectivo?** ¿Hay un ensayo que mida resultados en salud?
10. **¿Sigue una guía de publicación** (TRIPOD+AI, CONSORT-AI, STARD-AI)? Ver [guías para publicar estudios con IA](../guias-para-publicar-estudios-con-ia/).

## Situación en España y Europa

- **Reglamento europeo de IA** (Reglamento (UE) 2024/1689): en vigor desde el 1 de agosto de 2024, con aplicación escalonada. Las prohibiciones rigen desde febrero de 2025 y las obligaciones de los modelos de uso general desde agosto de 2025. La mayoría de los sistemas sanitarios son de **alto riesgo**. En mayo de 2026 el Parlamento y el Consejo alcanzaron un acuerdo provisional (paquete «Ómnibus digital») para aplazar las obligaciones de alto riesgo a diciembre de 2027 y, para la IA integrada en productos regulados como los productos sanitarios, a agosto de 2028.
- **Productos sanitarios:** el software de IA con finalidad médica necesita marcado CE (Reglamento (UE) 2017/745); en España lo supervisa la **AEMPS**.
- **Espacio Europeo de Datos Sanitarios** (Reglamento (UE) 2025/327): regula el uso secundario de datos de salud para investigación y salud pública, con aplicación progresiva.
- **España:** la Agencia Española de Supervisión de la Inteligencia Artificial (**AESIA**), con sede en A Coruña, es la autoridad de vigilancia del mercado para la IA. El detalle normativo está en [regulación y ética de la IA en salud](../regulacion-y-etica-de-la-ia-en-salud/).

## Qué falta por saber

- Cuántos de los miles de modelos publicados **mejoran resultados de salud** cuando se usan de verdad.
- Cómo **vigilar algoritmos tras su implantación**, como se hace con los medicamentos.
- Cómo garantizar que funcionen igual en **todos los grupos**.

## Preguntas de examen

1. **Un modelo de IA alcanza un AUC de 0,95 en los datos con los que se entrenó y de 0,68 en otro hospital. ¿Qué ha pasado probablemente?** Sobreajuste y falta de validez externa (o deriva de los datos entre centros). El rendimiento real es el de la validación externa.
2. **¿Qué tipo de aprendizaje usarías para descubrir grupos de pacientes con patrones de multimorbilidad sin una etiqueta previa?** Aprendizaje no supervisado (por ejemplo, análisis de conglomerados).
3. **Un algoritmo de alerta de brotes tiene sensibilidad del 90 % y especificidad del 95 %, pero los brotes ocurren en el 2 % de las semanas. ¿Será alto su valor predictivo positivo?** No: con esa prevalencia, VPP = (0,90 × 0,02) / (0,90 × 0,02 + 0,05 × 0,98) ≈ 27 %. La mayoría de las alertas serán falsas.

## Fuentes

1. Abràmoff MD, Lavin PT, Birch M, Shah N, Folk JC. Pivotal trial of an autonomous AI-based diagnostic system for detection of diabetic retinopathy in primary care offices. *npj Digit Med*. 2018;1:39.
2. Wynants L, Van Calster B, Collins GS, et al. Prediction models for diagnosis and prognosis of covid-19: systematic review and critical appraisal. *BMJ*. 2020;369:m1328.
3. Roberts M, Driggs D, Thorpe M, et al. Common pitfalls and recommendations for using machine learning to detect and prognosticate for COVID-19 using chest radiographs and CT scans. *Nat Mach Intell*. 2021;3:199-217.
4. Collins GS, Moons KGM, Dhiman P, et al. TRIPOD+AI statement: updated guidance for reporting clinical prediction models that use regression or machine learning methods. *BMJ*. 2024;385:e078378.
5. Moons KGM, et al. PROBAST+AI: an updated quality, risk of bias, and applicability assessment tool for prediction models using regression or artificial intelligence methods. *BMJ*. 2025;388:e082505.
6. Organización Mundial de la Salud (OMS). *Ethics and governance of artificial intelligence for health: guidance on large multi-modal models*. Ginebra: OMS; 2024.
7. Reglamento (UE) 2024/1689 del Parlamento Europeo y del Consejo, de 13 de junio de 2024, de inteligencia artificial. *Diario Oficial de la Unión Europea*.
8. Reglamento (UE) 2025/327 del Parlamento Europeo y del Consejo, relativo al Espacio Europeo de Datos de Salud. *Diario Oficial de la Unión Europea*. 2025.
9. Consejo de la UE y Parlamento Europeo. Acuerdo provisional sobre el «Ómnibus digital» de IA (modificación del Reglamento de IA). Mayo de 2026.
10. Brownstein JS, Freifeld CC, Madoff LC. Digital disease detection: harnessing the web for public health surveillance. *N Engl J Med*. 2009;360:2153-2157.
