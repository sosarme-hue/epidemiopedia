---
title: Sesgos, equidad y validación de algoritmos
desc: Un algoritmo hereda los sesgos de sus datos y puede fallar en un hospital distinto del que lo vio nacer. De dónde vienen los sesgos algorítmicos, cómo se mide la equidad, por qué la validación externa es imprescindible y qué enseñan los casos de Obermeyer o el modelo de sepsis de Epic.
img: ia-sesgos-equidad
img_alt: Gráfico del error de entrenamiento y de validación que ilustra el sobreajuste de un modelo
img_pie: Un algoritmo solo es tan justo y fiable como los datos con los que se entrena y se valida.
health: si
grupo: Ética y regulación
rel: conceptos-y-metodos/sesgos-en-epidemiologia, conceptos-y-metodos/validez-interna-y-externa, prevencion-y-salud-publica/desigualdades-sociales-en-salud, ia-en-epidemiologia/modelos-predictivos-de-riesgo-con-ia, ia-en-epidemiologia/guias-para-publicar-estudios-con-ia, ia-en-epidemiologia/regulacion-y-etica-de-la-ia-en-salud
---
**En resumen**

- **Qué es:** El estudio de los errores sistemáticos de los algoritmos (sesgos), de si esos errores recaen más sobre unos grupos que sobre otros (equidad) y de si el modelo sigue funcionando fuera de los datos con los que se construyó (validación).
- **Para qué sirve en epidemiología:** Para decidir si un modelo predictivo o un sistema de IA se puede usar en una población concreta sin empeorar las desigualdades. Son los viejos conceptos de [sesgo](../../conceptos-y-metodos/sesgos-en-epidemiologia/) y [validez externa](../../conceptos-y-metodos/validez-interna-y-externa/) aplicados a herramientas nuevas.
- **Ejemplo real:** Un algoritmo usado en Estados Unidos para unos 200 millones de personas infravaloraba la necesidad de atención de los pacientes negros porque predecía el **gasto sanitario**, no la enfermedad (Obermeyer y cols., *Science*, 2019).
- **Límites:** No existe una definición única de equidad: varias métricas razonables son matemáticamente incompatibles entre sí, y quitar la variable «raza» o «sexo» no elimina el sesgo.

## Qué es y cómo funciona

### De dónde vienen los sesgos de un algoritmo

Un algoritmo no tiene prejuicios propios: aprende las regularidades de sus datos, incluidas las injustas. Para un epidemiólogo, los sesgos algorítmicos son variantes de los de siempre:

| Origen | Qué ocurre | Equivalente clásico |
|---|---|---|
| **Datos de entrenamiento poco representativos** | Hay pocas mujeres, personas mayores o de piel oscura; el modelo aprende peor sus patrones | Sesgo de selección |
| **Etiqueta o variable sustituta** | Se predice algo medible (gasto, diagnóstico registrado) en lugar de lo que importa (enfermedad) | Sesgo de medición o de clasificación |
| **Etiquetas que ya reflejan desigualdad** | Si un grupo se diagnostica menos, el modelo aprende que enferma menos | Sesgo de detección |
| **Diferente calidad de los datos** | Historias más incompletas en personas con menos acceso a la sanidad | Error de medida diferencial |
| **Despliegue** | El modelo se usa en otra población, otra época u otro hospital | Falta de validez externa |
| **Uso humano** | Los profesionales confían más o menos en la máquina según el paciente | Sesgo de automatización |

### Qué significa que un algoritmo sea «equitativo»

Hay varias definiciones formales de equidad (*fairness*), y cada una protege algo distinto:

- **Paridad de resultados**: el algoritmo marca como positivas a la misma proporción de personas en cada grupo.
- **Igualdad de oportunidades**: la **sensibilidad** es la misma en todos los grupos (ningún grupo pierde más casos).
- **Igualdad de errores** (*equalised odds*): sensibilidad y especificidad iguales en todos los grupos.
- **Calibración por grupos**: una puntuación de riesgo del 20 % significa un 20 % de riesgo real en cada grupo.

**Ejemplo** (inventado): un algoritmo tiene sensibilidad del 80 % y especificidad del 90 % en dos grupos de 1.000 personas. En el grupo A la prevalencia es del 10 %: detecta 80 de 100 enfermos y da 90 falsos positivos entre 900 sanos; VPP = 80 / 170 ≈ 47 %. En el grupo B la prevalencia es del 30 %: detecta 240 de 300 y da 70 falsos positivos entre 700 sanos; VPP = 240 / 310 ≈ 77 %. El algoritmo cumple la igualdad de errores, pero un positivo **no significa lo mismo** en los dos grupos. Cuando la prevalencia difiere, es imposible cumplir a la vez igualdad de errores y calibración, salvo con un modelo perfecto (Kleinberg y cols., 2016; Chouldechova, 2017). Elegir qué métrica priorizar es una **decisión ética y de salud pública**, no técnica (ver [valores predictivos y teorema de Bayes](../../conceptos-y-metodos/valores-predictivos-y-teorema-de-bayes/)).

### Cómo se valida un modelo

| Nivel | Qué se hace | Qué demuestra |
|---|---|---|
| **Validación interna** | Validación cruzada o *bootstrap* en los mismos datos | Que el modelo no está muy sobreajustado |
| **Validación temporal** | Se prueba con pacientes posteriores del mismo centro | Que resiste cambios en el tiempo |
| **Validación externa** | Se prueba en otros centros, regiones o países | Que es transportable |
| **Evaluación de impacto** | Ensayo o estudio prospectivo con el modelo en uso | Que mejora decisiones y resultados de salud |
| **Vigilancia tras la implantación** | Auditorías periódicas de rendimiento y equidad | Que no se degrada con el tiempo |

En cada nivel deben informarse la **discriminación** (área bajo la curva ROC o estadístico C), la **calibración** (si las probabilidades predichas coinciden con las observadas) y la **utilidad clínica** (por ejemplo, el beneficio neto), siempre por subgrupos (Collins y cols., *BMJ*, 2024). La calibración es el «talón de Aquiles» de los modelos predictivos: un modelo puede ordenar bien a los pacientes y aun así sobrestimar sistemáticamente su riesgo (ver [modelos predictivos de riesgo con IA](../modelos-predictivos-de-riesgo-con-ia/)).

## Estudios y aplicaciones reales

- **El gasto como sustituto de la enfermedad** (Obermeyer y cols., *Science*, 2019): con la misma puntuación de riesgo, los pacientes negros estaban más enfermos que los blancos, porque históricamente se gastaba menos en ellos. Al cambiar la variable a predecir por indicadores de salud, la proporción de pacientes negros seleccionados para el programa de atención aumentaba de forma sustancial. Es un ejemplo de manual de cómo las [desigualdades sociales en salud](../../prevencion-y-salud-publica/desigualdades-sociales-en-salud/) entran en el algoritmo a través de la variable resultado.
- **Infradiagnóstico en radiografías de tórax** (Seyyed-Kalantari y cols., *Nat Med*, 2021): clasificadores entrenados con tres grandes bancos públicos de radiografías etiquetaban como sanas con más frecuencia a pacientes de grupos desfavorecidos (mujeres, pacientes negros e hispanos, con seguro público), y el problema era mayor en la intersección de varios grupos.
- **La IA reconoce la raza en las imágenes** (Gichoya y cols., *Lancet Digit Health*, 2022): los modelos predecían la raza autodeclarada a partir de radiografías con gran exactitud, aunque los radiólogos no saben hacerlo. Eliminar la variable no basta: el modelo puede reconstruirla.
- **Modelo de sepsis de Epic** (Wong y cols., *JAMA Intern Med*, 2021): en la validación externa en Michigan, su discriminación fue muy inferior a la anunciada por el fabricante y no detectó unos dos tercios de los casos de [sepsis](../../enfermedades/sepsis/), mientras generaba muchas alertas.
- **Modelos de COVID-19**: una revisión sistemática viva (Wynants y cols., *BMJ*, 2020 y actualizaciones) encontró cientos de modelos de diagnóstico y pronóstico de [COVID-19](../../enfermedades/covid-19/), casi todos con alto riesgo de sesgo: muestras pequeñas, sobreajuste y escasa validación externa.
- **Un precedente sin IA**: los pulsioxímetros sobrestiman la saturación de oxígeno en personas de piel oscura, y la hipoxemia oculta era unas tres veces más frecuente en pacientes negros que en blancos (Sjoding y cols., *NEJM*, 2020). Cualquier dispositivo o algoritmo debe evaluarse por subgrupos.

## Ventajas frente a los métodos clásicos

La IA no inventó el sesgo: las escalas clínicas tradicionales y el juicio humano también son desiguales. Lo nuevo es que un algoritmo se puede **auditar de forma sistemática**: se puede medir su rendimiento en cada grupo, simular el efecto de cambiar el umbral y corregirlo. Bien usadas, las métricas de equidad obligan a hacer explícitas decisiones que antes quedaban ocultas.

## Límites, sesgos y errores frecuentes

- **Sobreajuste**: el modelo memoriza el ruido de los datos de entrenamiento y rinde mal en datos nuevos; es más probable con muchas variables y pocos eventos.
- **Fuga de datos** (*data leakage*): información del resultado se cuela en los predictores (por ejemplo, una prueba pedida porque ya se sospechaba el diagnóstico) o el mismo paciente aparece en los datos de entrenamiento y de prueba.
- **Confundir validación interna con externa**: dividir al azar una base de datos de un hospital no demuestra que el modelo funcione en otro.
- **Desplazamiento de los datos** (*dataset shift*): cambian la población, los códigos diagnósticos, los aparatos o las prácticas clínicas, y el modelo se degrada sin avisar. Le ocurrió a Google Flu Trends con la [gripe](../../enfermedades/gripe/).
- **Métricas globales que ocultan subgrupos**: un área bajo la curva de 0,85 puede esconder un rendimiento pobre en mujeres o en personas mayores.
- **Quitar la variable sensible**: no elimina el sesgo si otras variables (código postal, tipo de seguro) actúan como sustitutos.
- **Tamaño muestral insuficiente**: para desarrollar y validar un modelo hacen falta suficientes eventos en cada subgrupo (ver [calculadora de tamaño muestral](../../calculadoras/calculadora-de-tamano-muestral/)).

## Cómo leer críticamente un estudio que usa IA

1. ¿De dónde salen los datos, a quién representan y a quién dejan fuera?
2. ¿Qué se predice exactamente? ¿Es la variable que importa o un sustituto?
3. ¿Se separaron pacientes (no solo registros) entre entrenamiento y prueba? ¿Hay riesgo de fuga de datos?
4. ¿Hay **validación externa** en otra población o época?
5. ¿Se informan discriminación **y calibración**, también por sexo, edad, etnia y nivel socioeconómico?
6. ¿Se justificó el tamaño muestral?
7. ¿Se evaluó el riesgo de sesgo con **PROBAST+AI** y se siguió **TRIPOD+AI** (ver [guías para publicar estudios con IA](../guias-para-publicar-estudios-con-ia/))?
8. ¿Hay un plan de vigilancia tras la implantación?

## Situación en España y Europa

El **Reglamento europeo de IA** (Reglamento (UE) 2024/1689) exige a los sistemas de alto riesgo, entre ellos la mayoría de los sanitarios, una **gobernanza de datos** que examine los posibles sesgos de los conjuntos de entrenamiento, validación y prueba, y permite tratar categorías especiales de datos con el fin estricto de detectarlos y corregirlos; también obliga a la vigilancia tras la comercialización. El **Espacio Europeo de Datos Sanitarios** (Reglamento (UE) 2025/327) facilitará, desde 2029, el uso secundario de datos de salud de varios países para entrenar y validar algoritmos con poblaciones más diversas (ver [regulación y ética de la IA en salud](../regulacion-y-etica-de-la-ia-en-salud/)).

En el plano científico, la iniciativa internacional **STANDING Together** publicó en 2024 recomendaciones para documentar la diversidad de los conjuntos de datos sanitarios, y la herramienta **PROBAST+AI** (*BMJ*, 2025) incorpora preguntas específicas sobre equidad. En España, las bases de datos de atención primaria y los registros autonómicos permiten validar modelos en población local, pero recogen mal variables como la etnia o la clase social, lo que limita las auditorías de equidad.

## Qué falta por saber

- Qué métrica de equidad es preferible en cada uso sanitario, y quién debe decidirlo.
- Cómo vigilar de forma rutinaria el rendimiento de los algoritmos ya implantados, como se hace con los medicamentos.
- Cómo validar modelos que se actualizan continuamente.
- Si los métodos para «corregir» el sesgo mejoran los resultados de salud reales o solo las métricas.

## Preguntas de examen

1. **Un modelo de riesgo cardiovascular tiene un área bajo la curva de 0,82 en validación cruzada. ¿Está listo para usarse en otro país?** No: la validación cruzada es interna. Hace falta validación externa, con calibración, en la población de destino, y probablemente una recalibración.
2. **¿Por qué el algoritmo estudiado por Obermeyer discriminaba a los pacientes negros si no usaba la raza como variable?** Porque predecía el gasto sanitario, que era menor en ellos por desigualdades de acceso; la variable sustituta llevaba el sesgo.
3. **Un algoritmo tiene la misma sensibilidad y especificidad en dos grupos con distinta prevalencia. ¿Tendrá el mismo VPP?** No. El VPP será menor en el grupo con menor prevalencia.

## Fuentes

1. Obermeyer Z, Powers B, Vogeli C, Mullainathan S. Dissecting racial bias in an algorithm used to manage the health of populations. *Science*. 2019;366:447-453.
2. Seyyed-Kalantari L, Zhang H, McDermott MBA, Chen IY, Ghassemi M. Underdiagnosis bias of artificial intelligence algorithms applied to chest radiographs in under-served patient populations. *Nat Med*. 2021;27:2176-2182.
3. Gichoya JW, Banerjee I, Bhimireddy AR, et al. AI recognition of patient race in medical imaging: a modelling study. *Lancet Digit Health*. 2022;4:e406-e414.
4. Wong A, Otles E, Donnelly JP, et al. External validation of a widely implemented proprietary sepsis prediction model in hospitalized patients. *JAMA Intern Med*. 2021;181:1065-1070.
5. Wynants L, Van Calster B, Collins GS, et al. Prediction models for diagnosis and prognosis of covid-19: systematic review and critical appraisal. *BMJ*. 2020;369:m1328.
6. Sjoding MW, Dickson RP, Iwashyna TJ, Gay SE, Valley TS. Racial bias in pulse oximetry measurement. *N Engl J Med*. 2020;383:2477-2478.
7. Collins GS, Dhiman P, Ma J, et al. Evaluation of clinical prediction models (part 1): from development to external validation. *BMJ*. 2024;384:e074819.
8. Moons KGM, Damen JAA, Kaul T, et al. PROBAST+AI: an updated quality, risk of bias, and applicability assessment tool for prediction models using regression or artificial intelligence methods. *BMJ*. 2025;388:e082505.
9. STANDING Together collaboration. Tackling algorithmic bias and promoting transparency in health datasets: the STANDING Together consensus recommendations. 2024.
10. Kleinberg J, Mullainathan S, Raghavan M. Inherent trade-offs in the fair determination of risk scores. arXiv. 2016.
11. Reglamento (UE) 2024/1689 de inteligencia artificial (artículo 10, datos y gobernanza de datos). *Diario Oficial de la Unión Europea*.
