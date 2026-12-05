---
title: Aprendizaje automático frente a estadística clásica
desc: ¿Es mejor un bosque aleatorio que una regresión logística? Qué distingue de verdad al aprendizaje automático de la estadística clásica, cuándo gana cada uno, cuántos datos necesita y por qué en datos tabulares la ventaja suele ser pequeña.
img: ia-aprendizaje-automatico
img_alt: Diagrama de un bosque aleatorio de cuatro árboles de decisión que clasifican una muestra tumoral
img_pie: La regresión y el aprendizaje automático son dos formas de aprender de los datos; elegir entre ellas depende de la pregunta.
health: si
grupo: Fundamentos
rel: ia-en-epidemiologia/que-es-la-ia-aplicada-a-la-epidemiologia, ia-en-epidemiologia/modelos-predictivos-de-riesgo-con-ia, ia-en-epidemiologia/inferencia-causal-y-aprendizaje-automatico, conceptos-y-metodos/odds-ratio, conceptos-y-metodos/intervalos-de-confianza-y-valor-p, calculadoras/calculadora-de-tamano-muestral
---
**En resumen**

- **Qué es:** Dos tradiciones para aprender de los datos. La **estadística clásica** (regresión lineal, logística, de Cox) parte de un modelo con pocas variables elegidas y busca **estimar y explicar** efectos con su incertidumbre. El **aprendizaje automático** deja que el algoritmo encuentre la forma de la relación y busca sobre todo **predecir bien** en datos nuevos.
- **Para qué sirve en epidemiología:** El aprendizaje automático brilla con imágenes, texto y miles de variables; la estadística clásica sigue siendo la referencia para estimar asociaciones, efectos y riesgos con datos tabulares.
- **Ejemplo real:** Una revisión sistemática de 71 estudios (Christodoulou y colaboradores, 2019) no encontró ventaja de los métodos de aprendizaje automático sobre la regresión logística en los modelos clínicos de predicción con bajo riesgo de sesgo.
- **Límites:** Los algoritmos flexibles necesitan muchos más datos, se sobreajustan con facilidad y suelen estar peor calibrados; la regresión exige especificar bien el modelo y puede perder relaciones no lineales.

## Qué es y cómo funciona

En 2001 el estadístico Leo Breiman describió «las dos culturas» del modelado. La primera supone que los datos se generan según un modelo conocido (por ejemplo, el logaritmo de la odds del resultado es una suma de efectos) y se dedica a estimar sus parámetros. La segunda trata el mecanismo como una caja desconocida y evalúa los modelos por **cuánto aciertan en datos nuevos**. Galit Shmueli lo resumió en 2010 con otra fórmula: **explicar no es predecir**. Un modelo excelente para explicar puede predecir regular, y al revés.

La frontera es difusa: la regresión logística es a la vez el método epidemiológico por excelencia y un algoritmo de aprendizaje supervisado. Lo que cambia es **la pregunta y la forma de evaluar**.

| | Estadística clásica (regresión) | Aprendizaje automático |
|---|---|---|
| Objetivo principal | Estimar y explicar: [odds ratio](../../conceptos-y-metodos/odds-ratio/), [hazard ratio](../../conceptos-y-metodos/hazard-ratio-y-analisis-de-supervivencia/), con su IC 95 % | Predecir o clasificar en datos nuevos |
| Forma de la relación | La fija el investigador (lineal, con interacciones elegidas) | La descubre el algoritmo |
| Número de variables | Pocas, elegidas con conocimiento previo | Pueden ser miles |
| Datos que necesita | Moderados | Muchos más |
| Cómo se evalúa | Ajuste, [intervalos de confianza y valor p](../../conceptos-y-metodos/intervalos-de-confianza-y-valor-p/), plausibilidad | Rendimiento en datos de validación: discriminación, calibración |
| Interpretación | Directa (cada coeficiente) | Indirecta (importancia de variables, gráficos) |
| Ejemplos | Regresión logística, de Poisson, de Cox | LASSO, bosques aleatorios, *gradient boosting*, redes neuronales |

### Los algoritmos más usados, sin jerga

- **Regresión penalizada (LASSO, ridge):** una regresión clásica que «castiga» los coeficientes grandes para evitar el sobreajuste. Es el puente entre las dos culturas.
- **Árbol de decisión:** divide a la población en ramas («¿edad > 65?», «¿diabetes?») hasta formar grupos de riesgo. Fácil de leer, pero inestable.
- **Bosque aleatorio:** cientos de árboles construidos con muestras distintas de los datos que «votan» la predicción.
- **Gradient boosting** (XGBoost, LightGBM): árboles que se construyen uno tras otro, cada uno corrigiendo los errores del anterior. Suele ser el más competitivo en datos tabulares.
- **Redes neuronales:** capas de funciones simples encadenadas; imprescindibles para imágenes y texto.

### Sobreajuste, sesgo y varianza

Un modelo demasiado simple se equivoca de forma sistemática (**sesgo**); uno demasiado flexible memoriza el ruido y cambia mucho con cada muestra (**varianza**). El aprendizaje automático controla este equilibrio con **regularización** (penalizar la complejidad) y **validación cruzada**: dividir los datos en, por ejemplo, cinco partes, entrenar con cuatro y evaluar con la quinta, rotando.

**Ejemplo** (datos inventados): con 5.000 personas de una [cohorte](../../conceptos-y-metodos/estudios-de-cohortes/) y 250 eventos (infartos a cinco años), se ajustan dos modelos con 20 predictores.

| | Regresión logística | Gradient boosting |
|---|---|---|
| AUC en los datos de desarrollo | 0,78 | 0,93 |
| AUC en una muestra de validación externa | 0,76 | 0,75 |
| Pendiente de calibración en validación | 0,95 | 0,70 |

Paso a paso: en desarrollo el *boosting* parece muy superior (0,93), pero en datos nuevos ambos discriminan igual (0,76 frente a 0,75). La pendiente de calibración ideal es 1; un valor de 0,70 indica que el *boosting* da **predicciones demasiado extremas**: exagera el riesgo de los de alto riesgo y lo infravalora en los de bajo riesgo. El aparente 0,93 era sobreajuste.

### Cuántos datos hacen falta

En regresión se usaba la regla de **10 eventos por variable**, hoy sustituida por cálculos específicos (Riley y colaboradores, *BMJ*, 2020), que dependen del número de predictores, la frecuencia del resultado y el rendimiento esperado (ver la [calculadora de tamaño muestral](../../calculadoras/calculadora-de-tamano-muestral/)). Los métodos flexibles son **mucho más «hambrientos» de datos**: en simulaciones de van der Ploeg y colaboradores (2014), los bosques aleatorios, las máquinas de vectores de soporte y las redes neuronales necesitaron **más de 200 eventos por variable** para estabilizar su rendimiento, varias veces más que la regresión logística.

## Estudios y aplicaciones reales

### Christodoulou y colaboradores (*Journal of Clinical Epidemiology*, 2019)

Revisión sistemática de **71 estudios** que comparaban regresión logística con aprendizaje automático para predecir resultados clínicos binarios. En las comparaciones con **bajo riesgo de sesgo**, la diferencia media de AUC (en escala logit) fue **prácticamente nula**; en las de alto riesgo de sesgo, el aprendizaje automático parecía mejor. Es decir: **la ventaja aparecía sobre todo cuando la comparación estaba mal hecha** (por ejemplo, regresión sin términos no lineales frente a un algoritmo afinado con esmero). Además, la calibración rara vez se informaba.

### Riesgo cardiovascular en la base CPRD (Reino Unido)

Weng y colaboradores (*PLOS ONE*, 2017) compararon el algoritmo clásico ACC/AHA con cuatro métodos de aprendizaje automático en **378.256 pacientes** de atención primaria británica para predecir la [enfermedad cardiovascular](../../enfermedades/enfermedad-cardiovascular/) a diez años. La red neuronal mejoró la discriminación de forma **modesta** (AUC 0,76 frente a 0,73). Una mejora real, pero pequeña, en una base de datos enorme: el patrón típico en datos tabulares.

### Donde el aprendizaje automático sí cambia el juego

Con datos **no estructurados** la comparación ni se plantea: ninguna regresión clásica lee una retinografía o una mamografía. Ahí el aprendizaje profundo ha logrado rendimientos comparables a los de especialistas (ver [IA en el cribado de cáncer](../ia-en-el-cribado-de-cancer/)) y permite extraer información del texto libre (ver [procesamiento del lenguaje natural e historias clínicas](../procesamiento-del-lenguaje-natural-e-historias-clinicas/)).

## Ventajas frente a los métodos clásicos

- Captura **relaciones no lineales e interacciones** sin especificarlas.
- Maneja **muchas variables**, incluidas las correlacionadas.
- Funciona con **imágenes, texto y señales**.
- Su cultura de **validación en datos no vistos** es una lección útil también para la regresión.

## Límites, sesgos y errores frecuentes

- **Sobreajuste** y optimismo cuando no hay validación independiente.
- **Mala calibración**: buenos en ordenar a las personas por riesgo, peores en dar el riesgo absoluto correcto.
- **Fuga de datos** en la validación cruzada: normalizar, imputar o seleccionar variables con todos los datos antes de dividirlos infla el rendimiento.
- **Comparaciones injustas**: una regresión «de paja» frente a un algoritmo optimizado.
- **Opacidad**: no hay un coeficiente con su IC 95 % que interpretar.
- **Deriva de los datos**: los modelos complejos pueden ser más frágiles ante cambios de población o de registro.
- **Ninguna de las dos culturas resuelve la [confusión](../../conceptos-y-metodos/confusion-y-modificacion-del-efecto/)**: predecir bien no es estimar un efecto (ver [inferencia causal y aprendizaje automático](../inferencia-causal-y-aprendizaje-automatico/)).

**Cuidado con la interpretación**: la «importancia de variables» de un bosque aleatorio no es un riesgo relativo. Indica cuánto ayuda una variable a predecir en ese modelo, no cuánto cambiaría el riesgo si la modificáramos. Ese es el error de confundir [correlación y causalidad](../../conceptos-y-metodos/correlacion-no-es-causalidad/).

## Cómo leer críticamente un estudio que compara métodos

1. ¿La regresión se ajustó **con el mismo cuidado** (términos no lineales, interacciones plausibles)?
2. ¿Se usaron **los mismos datos y predictores** para todos los modelos?
3. ¿La afinación de hiperparámetros se hizo **dentro** de la validación cruzada?
4. ¿Se informa la **calibración** además del AUC?
5. ¿Hay **validación externa** o solo interna?
6. ¿La diferencia de AUC es **clínicamente relevante** y tiene IC 95 %?
7. ¿Se evalúa el **beneficio neto** para decidir (ver [modelos predictivos de riesgo con IA](../modelos-predictivos-de-riesgo-con-ia/))?
8. ¿Sigue **TRIPOD+AI** y se ha valorado con **PROBAST+AI** (ver [guías para publicar estudios con IA](../guias-para-publicar-estudios-con-ia/))?

## Situación en España y Europa

Las herramientas de riesgo que recomiendan las guías europeas, como **SCORE2** (2021) para el riesgo cardiovascular, siguen siendo modelos de regresión recalibrados por región, porque son transparentes, portables y bien calibrados. Los modelos de aprendizaje automático con finalidad clínica son productos sanitarios regulados por la **AEMPS** y, según el **Reglamento europeo de IA**, sistemas de alto riesgo (ver [regulación y ética de la IA en salud](../regulacion-y-etica-de-la-ia-en-salud/)). El **Espacio Europeo de Datos Sanitarios** (2025) facilitará disponer de las grandes bases que estos métodos necesitan.

## Qué falta por saber

- En qué tipos de datos tabulares de salud pública hay una **ventaja consistente** de los métodos flexibles.
- Cómo **calcular el tamaño muestral** para algoritmos complejos.
- Cómo combinar lo mejor de ambos mundos: modelos interpretables con la flexibilidad necesaria.

## Preguntas de examen

1. **¿Qué técnica reduce el sobreajuste penalizando la magnitud de los coeficientes y además selecciona variables?** La regresión LASSO.
2. **Un estudio afirma que su red neuronal «supera» a la regresión logística (AUC 0,91 frente a 0,80) usando solo validación interna con 120 eventos y 60 predictores. ¿Qué objeción principal harías?** Muy pocos eventos por variable (2 por predictor): alto riesgo de sobreajuste; faltan validación externa, calibración y una regresión bien especificada.
3. **¿Qué significa una pendiente de calibración de 0,6 en la validación?** Predicciones demasiado extremas, típico del sobreajuste: el modelo sobreestima los riesgos altos e infraestima los bajos.

## Fuentes

1. Breiman L. Statistical modeling: the two cultures. *Stat Sci*. 2001;16:199-231.
2. Shmueli G. To explain or to predict? *Stat Sci*. 2010;25:289-310.
3. Christodoulou E, Ma J, Collins GS, Steyerberg EW, Verbakel JY, Van Calster B. A systematic review shows no performance benefit of machine learning over logistic regression for clinical prediction models. *J Clin Epidemiol*. 2019;110:12-22.
4. van der Ploeg T, Austin PC, Steyerberg EW. Modern modelling techniques are data hungry: a simulation study for predicting dichotomous endpoints. *BMC Med Res Methodol*. 2014;14:137.
5. Riley RD, Ensor J, Snell KIE, et al. Calculating the sample size required for developing a clinical prediction model. *BMJ*. 2020;368:m441.
6. Weng SF, Reps J, Kai J, Garibaldi JM, Qureshi N. Can machine-learning improve cardiovascular risk prediction using routine clinical data? *PLOS ONE*. 2017;12:e0174944.
7. Collins GS, Moons KGM, Dhiman P, et al. TRIPOD+AI statement: updated guidance for reporting clinical prediction models that use regression or machine learning methods. *BMJ*. 2024;385:e078378.
8. Moons KGM, et al. PROBAST+AI: an updated quality, risk of bias, and applicability assessment tool for prediction models using regression or artificial intelligence methods. *BMJ*. 2025;388:e082505.
9. Celentano DD, Szklo M. *Gordis Epidemiology*. 7.ª ed. Filadelfia: Elsevier; 2024.
10. SCORE2 working group and ESC Cardiovascular risk collaboration. SCORE2 risk prediction algorithms. *Eur Heart J*. 2021;42:2439-2454.
