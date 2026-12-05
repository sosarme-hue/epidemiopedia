---
title: IA en los modelos y pronósticos de epidemias
desc: Modelos SIR, aprendizaje automático y conjuntos de modelos: qué aporta la IA a la predicción de la gripe, la COVID-19 o el dengue, qué dicen las evaluaciones de FluSight y de los hubs europeos y por qué ningún modelo acierta más allá de unas pocas semanas.
img: ia-pronosticos
img_alt: Gráfico de una curva epidémica con una banda sombreada de predicción hacia el futuro
img_pie: Un buen pronóstico epidémico no da una cifra única, sino un intervalo de valores probables.
health: si
grupo: Aplicaciones
rel: conceptos-y-metodos/modelos-epidemiologicos, calculadoras/simulador-sir-de-una-epidemia, conceptos-y-metodos/numero-reproductivo-basico-y-efectivo, vigilancia-y-control/preparacion-ante-pandemias, ia-en-epidemiologia/ia-en-la-vigilancia-y-la-deteccion-de-brotes, enfermedades/gripe
---
**En resumen**

- **Qué es:** El uso de aprendizaje automático, solo o combinado con los modelos epidemiológicos clásicos (como el SIR), para predecir cuántos casos, hospitalizaciones o muertes habrá en las próximas semanas o para estimar el curso de una epidemia.
- **Para qué sirve en epidemiología:** Para anticipar la demanda hospitalaria en la temporada de gripe, ayudar a planificar recursos en una pandemia, prever brotes de dengue con datos climáticos o combinar muchas fuentes de vigilancia en una sola estimación.
- **Ejemplo real:** En las temporadas 2021-22 y 2022-23, el conjunto de modelos FluSight de los CDC fue uno de los predictores más fiables de hospitalizaciones por gripe en Estados Unidos, pero, como todos los modelos, falló más en los cambios bruscos y a más semanas vista (*Nature Communications*, 2024).
- **Límites:** Las epidemias dependen del comportamiento humano y de las decisiones políticas, que el modelo no conoce de antemano; la precisión cae rápidamente más allá de 2-4 semanas y los métodos de IA no han demostrado ser sistemáticamente mejores que los clásicos.

## Qué es y cómo funciona

Hay tres grandes familias de modelos para anticipar una epidemia:

| Tipo | Cómo funciona | Fortalezas | Debilidades |
|---|---|---|---|
| **Mecanicistas** (SIR, SEIR, modelos de agentes) | Representan cómo se transmite la infección: susceptibles, infectados, recuperados, contactos | Permiten simular «qué pasaría si» (vacunar, cerrar colegios); interpretables | Dependen de supuestos (R, duración de la inmunidad) que pueden ser erróneos |
| **Estadísticos** (series temporales, regresión) | Extrapolan la tendencia reciente y la estacionalidad | Sencillos, buenos a corto plazo | No entienden la transmisión; fallan ante cambios bruscos |
| **Aprendizaje automático** (árboles de decisión, redes neuronales, modelos fundacionales de series temporales) | Aprenden patrones complejos a partir de muchas variables (clima, movilidad, búsquedas, aguas residuales) | Combinan muchas fuentes; capturan relaciones no lineales | Necesitan muchos datos históricos; opacos; sobreajuste |

Cada vez son más frecuentes los **modelos híbridos**: un modelo mecanicista cuyos parámetros (por ejemplo, el [número reproductivo efectivo](../../conceptos-y-metodos/numero-reproductivo-basico-y-efectivo/)) se estiman con aprendizaje automático a partir de datos de movilidad o clima. Y, sobre todo, los **conjuntos de modelos** (*ensembles*): se combinan las predicciones de muchos equipos y se toma, por ejemplo, la mediana. Una predicción de conjunto suele ser más estable que la de cualquier modelo individual. El fundamento de los modelos SIR se explica en [modelos epidemiológicos](../../conceptos-y-metodos/modelos-epidemiologicos/) y puede probarse en el [simulador SIR](../../calculadoras/simulador-sir-de-una-epidemia/).

### Pronóstico, proyección y escenario

**Cuidado con la interpretación**: no es lo mismo:

- **Pronóstico** (*forecast*): lo que se espera que ocurra en las próximas 1-4 semanas, con un intervalo. Se puede comprobar después.
- **Escenario** (*scenario*): lo que ocurriría **si** se cumplen ciertos supuestos (una nueva variante, una cobertura vacunal). No es una predicción y no se «falla» si el supuesto no ocurre.

Muchas críticas a los «modelos de la pandemia» confundieron ambas cosas.

### Cómo se evalúa un pronóstico (ejemplo didáctico, datos inventados)

Un modelo predice para la semana próxima **1.200 ingresos por gripe**, con un intervalo de predicción del 95 % de 900 a 1.600. Ocurren **1.450**. El valor cae dentro del intervalo: el pronóstico es **bien calibrado** en esta semana, aunque el valor central falló en 250 (un error del 17 %).

Se evalúan dos cosas a lo largo de muchas semanas:

1. **Cobertura**: los intervalos del 95 % deberían contener el valor real en torno al 95 % de las veces. Si solo lo contienen el 70 %, el modelo es demasiado confiado.
2. **Precisión**: se mide con puntuaciones como el *weighted interval score* (WIS), que penaliza a la vez la distancia al valor real y la anchura del intervalo, y se compara con un **modelo de referencia ingenuo** (por ejemplo, «la semana que viene será igual que esta»). Un modelo sofisticado que no supera a ese modelo ingenuo no aporta nada.

## Estudios y aplicaciones reales

### FluSight: una década de pronósticos de gripe

Los CDC organizan desde la temporada 2013-14 el reto **FluSight**, en el que decenas de equipos envían cada semana pronósticos de [gripe](../../enfermedades/gripe/). En la evaluación de las temporadas 2021-22 y 2022-23 (Mathis y colaboradores, *Nature Communications*, 2024), con hospitalizaciones confirmadas como objetivo, **solo 6 de 23 modelos** superaron al modelo de referencia en la primera temporada y **12 de 18** en la segunda. El **conjunto** fue de los mejores (2.º y 5.º puesto), pero la precisión y la cobertura de los intervalos empeoraron a más semanas vista y en los cambios rápidos de tendencia.

### Hubs de COVID-19 en Estados Unidos y Europa

En la [pandemia de COVID-19](../../brotes-y-pandemias/pandemia-de-covid-19/), el **COVID-19 Forecast Hub** de Estados Unidos (Cramer y colaboradores, *PNAS*, 2022) y el **European COVID-19 Forecast Hub** coordinado con el ECDC (Sherratt y colaboradores, *eLife*, 2023) recogieron miles de pronósticos. Conclusiones coincidentes: el **conjunto** fue más fiable que casi todos los modelos individuales, y los pronósticos de casos más allá de 1-2 semanas fueron poco fiables; los de muertes, algo mejores porque siguen a los casos con retraso.

### RespiCast y RespiCompass (ECDC)

A finales de **2023** el ECDC lanzó **RespiCast**, el centro europeo de pronósticos de enfermedades respiratorias, que recoge cada semana pronósticos probabilísticos a 1-4 semanas de síndrome gripal, infección respiratoria aguda y COVID-19 en los países europeos, y publica un conjunto. Se complementa con **RespiCompass**, un centro de **escenarios** para la temporada respiratoria. Ambos ilustran la tendencia actual: más que un modelo «inteligente», muchos modelos evaluados de forma abierta y combinados.

### Dengue y clima

El [dengue](../../enfermedades/dengue/) depende de la temperatura, la lluvia y el mosquito *Aedes*. En un reto abierto del Gobierno de Estados Unidos para predecir el dengue en Perú y Puerto Rico (Johansson y colaboradores, *PNAS*, 2019), los conjuntos de modelos volvieron a estar entre los mejores. Con la expansión del dengue autóctono en Europa (ver [dengue en Europa](../../novedades/dengue-en-europa/)) y el [cambio climático](../../enfermedades/cambio-climatico-y-salud/), crece el interés por estos modelos, que también se benefician de las nuevas predicciones meteorológicas basadas en IA.

## Ventajas frente a los métodos clásicos

- **Integración de muchas fuentes**: vigilancia clínica, [aguas residuales](../../vigilancia-y-control/vigilancia-de-aguas-residuales/), movilidad, clima, búsquedas en internet.
- **Relaciones no lineales**: el efecto del calor o la humedad sobre la transmisión no es una línea recta.
- **Corrección de retrasos de notificación** (*nowcasting*): estimar los casos de esta semana que todavía no se han notificado.
- **Automatización**: pronósticos semanales para muchos países y enfermedades con poco trabajo manual.

## Límites, sesgos y errores frecuentes

- **Sobreajuste**: con pocas temporadas de datos (una por año en la gripe), un modelo complejo aprende el ruido; predice muy bien el pasado y mal el futuro.
- **Pocos datos para lo excepcional**: una pandemia o una variante nueva no se parecen a nada del conjunto de entrenamiento.
- **Desplazamiento de los datos**: cambian las definiciones de caso, la intensidad de las pruebas diagnósticas o la forma de notificar, y el modelo se desajusta.
- **Profecías que se autodestruyen**: si un pronóstico alarmante lleva a adoptar [medidas no farmacológicas](../../vigilancia-y-control/medidas-no-farmacologicas/), la epidemia cambia y el pronóstico parece «fallado».
- **Fuga de datos**: evaluar un modelo con datos que no estaban disponibles en el momento de la predicción (datos ya corregidos) sobreestima su rendimiento; las evaluaciones honestas usan los datos «tal como se conocían» cada semana.
- **Opacidad**: un modelo que no explica por qué predice un pico es difícil de defender ante quien debe tomar decisiones.
- **Intervalos demasiado estrechos**: dar una cifra única o un intervalo optimista transmite falsa certeza (ver [comunicación de riesgos](../../vigilancia-y-control/comunicacion-de-riesgos/)).

## Cómo leer críticamente un estudio de predicción epidémica con IA

1. ¿Es un **pronóstico** o un **escenario**?
2. ¿Se evaluó de forma **prospectiva** (pronósticos registrados antes de conocer el resultado) o retrospectiva?
3. ¿Se usaron los datos **tal como estaban disponibles** en cada momento?
4. ¿Se compara con un **modelo de referencia ingenuo** y con modelos clásicos?
5. ¿Se informa de **intervalos de predicción** y de su cobertura, y no solo de un error medio?
6. ¿Cuántas temporadas o regiones se evaluaron? ¿Funciona fuera de donde se desarrolló ([validez externa](../../conceptos-y-metodos/validez-interna-y-externa/))?
7. ¿Se separa el rendimiento por **horizonte** (1, 2, 3, 4 semanas)?
8. ¿Se publican el código y los datos?

## Situación en España y Europa

- El **ECDC** coordina RespiCast y RespiCompass, a los que contribuyen equipos de varios países europeos; sus resultados son públicos y se actualizan cada semana durante la temporada.
- En España, la vigilancia de infecciones respiratorias agudas (**SiVIRA**) del [Centro Nacional de Epidemiología y la RENAVE](../../guias-y-recursos/centro-nacional-de-epidemiologia-y-renave/) proporciona los datos de base; durante la COVID-19 numerosos grupos académicos españoles publicaron modelos. No existe, que sepamos, un sistema nacional oficial de pronóstico basado en IA evaluado públicamente.
- El **Reglamento europeo de IA** afecta sobre todo a los sistemas que toman decisiones sobre personas; los modelos poblacionales de pronóstico tienen menos obligaciones, pero las buenas prácticas de transparencia siguen siendo exigibles. Ver [regulación y ética de la IA en salud](../regulacion-y-etica-de-la-ia-en-salud/).
- El **Acuerdo de la OMS sobre Pandemias** (2025) y la [preparación ante pandemias](../../vigilancia-y-control/preparacion-ante-pandemias/) insisten en compartir datos y capacidades de análisis.

## Qué falta por saber

- Si los modelos fundacionales de series temporales y los grandes modelos de lenguaje mejoran **de forma consistente** los pronósticos frente a los conjuntos clásicos.
- Cómo incorporar el **comportamiento humano** y las decisiones políticas en los modelos.
- Qué valor tienen los pronósticos para la **toma de decisiones** real (camas, vacunas, personal), más allá de su precisión.
- Cómo hacer útiles estos modelos en países con vigilancia débil, donde más falta hacen.

## Preguntas de examen

**1. ¿Qué es un pronóstico bien calibrado?**
Aquel cuyos intervalos de predicción contienen el valor real con la frecuencia anunciada: los intervalos del 95 % aciertan en torno al 95 % de las veces.

**2. Un modelo de aprendizaje automático predice muy bien las cinco temporadas de gripe con las que se entrenó y mal la sexta. ¿Qué problema es probable?**
Sobreajuste: el modelo aprendió particularidades de los datos de entrenamiento y no generaliza; debe evaluarse con datos fuera de la muestra y de forma prospectiva.

**3. ¿Por qué no se puede decir que un escenario «falló» si la epidemia no siguió su curva?**
Porque un escenario no es una predicción, sino una simulación condicionada a unos supuestos; si los supuestos no se cumplen (por ejemplo, porque se adoptaron medidas), la curva es distinta.

## Fuentes

1. Mathis SM, et al. Evaluation of FluSight influenza forecasting in the 2021-22 and 2022-23 seasons with a new target laboratory-confirmed influenza hospitalizations. *Nat Commun*. 2024;15:6289.
2. European Centre for Disease Prevention and Control. [The European Respiratory Diseases Forecasting Hub (RespiCast)](https://respicast.ecdc.europa.eu/). Consultado en 2026.
3. Cramer EY, Ray EL, Lopez VK, et al. Evaluation of individual and ensemble probabilistic forecasts of COVID-19 mortality in the United States. *Proc Natl Acad Sci USA*. 2022;119(15):e2113561119.
4. Sherratt K, Gruson H, Grah R, et al. Predictive performance of multi-model ensemble forecasts of COVID-19 across European nations. *eLife*. 2023;12:e81916.
5. Johansson MA, Apfeldorf KM, Dobson S, et al. An open challenge to advance probabilistic forecasting for dengue epidemics. *Proc Natl Acad Sci USA*. 2019;116(48):24268-24274.
6. Reich NG, Brooks LC, Fox SJ, et al. A collaborative multiyear, multimodel assessment of seasonal influenza forecasting in the United States. *Proc Natl Acad Sci USA*. 2019;116(8):3146-3154.
7. Bracher J, Ray EL, Gneiting T, Reich NG. Evaluating epidemic forecasts in an interval format. *PLoS Comput Biol*. 2021;17(2):e1008618.
8. European Centre for Disease Prevention and Control. [RespiCompass: European Respiratory Diseases Scenario Modelling Hub](https://respicompass.ecdc.europa.eu/). Consultado en 2026.
9. Reglamento (UE) 2024/1689 del Parlamento Europeo y del Consejo, de 13 de junio de 2024, de inteligencia artificial. *Diario Oficial de la Unión Europea*. 2024.
