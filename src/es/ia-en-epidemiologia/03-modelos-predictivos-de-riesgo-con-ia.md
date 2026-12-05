---
title: Modelos predictivos de riesgo con IA
desc: Algoritmos que calculan quién tiene más riesgo de empeorar, ingresar o morir. Cómo se construyen y validan, qué son la discriminación, la calibración y el beneficio neto, qué han demostrado los estudios prospectivos y por qué tantos modelos fallan fuera del hospital donde nacieron.
img: ia-modelos-predictivos
img_alt: Curva ROC de un modelo de clasificación con el índice de Youden señalado
img_pie: Un buen modelo predictivo no solo ordena a las personas por riesgo: también acierta en la magnitud de ese riesgo.
health: si
grupo: Métodos
rel: ia-en-epidemiologia/aprendizaje-automatico-frente-a-estadistica-clasica, ia-en-epidemiologia/sesgos-equidad-y-validacion-de-algoritmos, ia-en-epidemiologia/guias-para-publicar-estudios-con-ia, conceptos-y-metodos/validez-interna-y-externa, calculadoras/calculadora-de-sensibilidad-especificidad-y-valores-predictivos, enfermedades/sepsis
---
**En resumen**

- **Qué es:** Un modelo que combina varias características de una persona (edad, constantes, analíticas, diagnósticos previos) para estimar la **probabilidad de un suceso futuro** (ingreso, deterioro, muerte) o de una enfermedad presente. La IA permite usar muchas más variables y actualizarlas en tiempo real desde la historia clínica.
- **Para qué sirve en epidemiología:** Estratificar poblaciones, priorizar recursos, activar alertas tempranas y seleccionar a quién ofrecer una intervención preventiva.
- **Ejemplo real:** El sistema Advance Alert Monitor de Kaiser Permanente (California), que avisa del deterioro de pacientes hospitalizados, se asoció a una **mortalidad a 30 días menor** (riesgo relativo ajustado 0,84) en un estudio de implantación escalonada en 19 hospitales (*NEJM*, 2020).
- **Límites:** La mayoría de los modelos publicados nunca se validan fuera de su centro, muchos están mal calibrados, y un buen AUC no garantiza que su uso mejore la salud.

## Qué es y cómo funciona

Los modelos de predicción no son nuevos: la escala de Apgar, el SCORE2 cardiovascular o el índice de Charlson son modelos predictivos. Lo que aporta la IA es **escala y automatización**: modelos que leen cientos de variables de la historia clínica electrónica cada hora y emiten una alerta sin que nadie tenga que calcular nada.

Hay dos grandes tipos:

- **Diagnósticos:** probabilidad de tener **ahora** una enfermedad (por ejemplo, [sepsis](../../enfermedades/sepsis/) en urgencias).
- **Pronósticos:** probabilidad de un suceso **futuro** (reingreso a 30 días, infarto a diez años, ingreso por [gripe](../../enfermedades/gripe/) este invierno).

### Las fases de vida de un modelo

| Fase | Pregunta | Diseño típico |
|---|---|---|
| Desarrollo | ¿Qué variables y qué algoritmo? | Cohorte retrospectiva, validación interna (cruzada o *bootstrap*) |
| Validación externa | ¿Funciona en otro sitio u otra época? | Cohorte independiente, idealmente de otro equipo |
| Estudio de impacto | ¿Su uso cambia decisiones y resultados? | Ensayo aleatorizado (por conglomerados) o implantación escalonada |
| Implantación y vigilancia | ¿Sigue funcionando? | Monitorización continua, recalibración |

La inmensa mayoría de los modelos publicados se queda en la primera fila.

### Cómo se mide si un modelo es bueno

1. **Discriminación**: capacidad de ordenar a las personas, de modo que quien sufre el suceso tenga un riesgo predicho mayor. Se mide con el **estadístico C** o área bajo la curva ROC (AUC): 0,5 es azar; 1, perfección.
2. **Calibración**: concordancia entre el riesgo predicho y el observado. Si el modelo dice 20 %, ¿enferman unas 20 de cada 100? Se valora con la **calibración global** (riesgo medio predicho frente a observado), la **pendiente de calibración** (ideal = 1) y el gráfico de calibración. Van Calster y colaboradores la llamaron en 2019 «el talón de Aquiles» de la analítica predictiva.
3. **Utilidad clínica**: ¿tomar decisiones con el modelo es mejor que tratar a todos o a nadie? Se mide con el **beneficio neto** y las **curvas de decisión** (Vickers y Elkin, 2006).

### Ejemplo resuelto: beneficio neto

Fórmula: **Beneficio neto = VP/n − (FP/n) × [pt / (1 − pt)]**, donde *pt* es el umbral de probabilidad a partir del cual actuaríamos.

**Ejemplo** (datos inventados): 1.000 personas mayores; 100 (10 %) ingresarán por neumonía este invierno. Se ofrecerá un programa de seguimiento a quien tenga un riesgo predicho ≥ 20 % (*pt* = 0,20, de modo que *pt*/(1 − *pt*) = 0,25).

| Estrategia | VP | FP | Cálculo | Beneficio neto |
|---|---|---|---|---|
| Seguimiento a nadie | 0 | 0 | 0 | **0** |
| Seguimiento a todos | 100 | 900 | 0,100 − 0,900 × 0,25 | **−0,125** |
| Según el modelo (marca 200) | 70 | 130 | 0,070 − 0,130 × 0,25 | **0,0375** |

El modelo gana: equivale a identificar **37,5 ingresos reales por cada 1.000 personas sin ningún falso positivo**. Si con otro umbral el beneficio neto del modelo quedara por debajo del de «a todos» o «a nadie», no merecería la pena usarlo. Las cifras de sensibilidad y especificidad de este ejemplo (70 % y 86 %) pueden comprobarse con la [calculadora de sensibilidad, especificidad y valores predictivos](../../calculadoras/calculadora-de-sensibilidad-especificidad-y-valores-predictivos/).

## Estudios y aplicaciones reales

### Advance Alert Monitor (Kaiser Permanente, *NEJM* 2020)

Modelo automatizado que puntúa cada hora a los adultos hospitalizados con datos de la historia clínica y predice el deterioro en las 12 horas siguientes; las alertas las revisa primero un equipo de enfermeras a distancia. Escobar y colaboradores analizaron **43.949 hospitalizaciones** en 19 hospitales con implantación escalonada. En los hospitales con el sistema, la **mortalidad a 30 días tras una alerta fue del 15,8 % frente al 20,4 %** (riesgo relativo ajustado 0,84; IC 95 %: 0,78-0,90). No fue un ensayo aleatorizado, pero sí una evaluación prospectiva de **resultados en salud**, que es lo que casi nunca se hace. El modelo, además, iba acompañado de un protocolo de respuesta: **el algoritmo solo no salva vidas; lo hace el circuito que activa**.

### COMPOSER (UC San Diego, *npj Digital Medicine* 2024)

Modelo de aprendizaje profundo que vigila más de 150 variables para anticipar la sepsis en urgencias. En un estudio **antes-después** en dos servicios de urgencias con 6.217 pacientes sépticos, su implantación se asoció a una **reducción absoluta del 1,9 % de la mortalidad hospitalaria por sepsis** (17 % relativa) y a un mayor cumplimiento de las medidas recomendadas. Varios autores tenían intereses comerciales declarados en la herramienta, y el diseño antes-después es vulnerable a tendencias temporales.

### El contraejemplo: neumonía y asma

En los años noventa se entrenaron modelos para decidir qué pacientes con [neumonía](../../enfermedades/neumonia/) podían tratarse en casa. Uno aprendió que tener [asma](../../enfermedades/asma/) **reducía** el riesgo de morir. El motivo era real pero engañoso: los pacientes asmáticos se ingresaban directamente en cuidados intensivos y, gracias a ello, morían menos. Caruana y colaboradores lo usaron en 2015 como ejemplo de por qué conviene poder **leer** lo que ha aprendido un modelo: aplicado sin más, habría mandado a casa a los pacientes de mayor riesgo. El modelo predecía bien en los datos, pero **la predicción reflejaba el tratamiento recibido, no el riesgo intrínseco**.

### Validación externa: el caso de la sepsis

El fracaso del modelo de sepsis de Epic al validarlo fuera, comentado en la ficha de [inteligencia artificial en epidemiología](../../novedades/inteligencia-artificial-en-epidemiologia/), muestra que la [validez externa](../../conceptos-y-metodos/validez-interna-y-externa/) no se presupone: se demuestra.

## Ventajas frente a los métodos clásicos

- **Actualización continua**: calculan el riesgo cada hora, no una vez al ingreso.
- **Más información**: tendencias de constantes, texto de notas, imágenes.
- **Automatización**: no dependen de que alguien rellene una escala.
- Con grandes bases de datos, **discriminación algo mejor** en algunos problemas, aunque a menudo la ventaja sobre una buena regresión es pequeña (ver [aprendizaje automático frente a estadística clásica](../aprendizaje-automatico-frente-a-estadistica-clasica/)).

## Límites, sesgos y errores frecuentes

- **Sobreajuste y falta de validación externa**: la revisión de modelos de COVID-19 de Wynants y colaboradores (*BMJ*, 2020) encontró riesgo de sesgo alto en casi todos.
- **Fuga de datos**: usar variables que solo existen porque el médico ya sospechaba el diagnóstico (pedir un hemocultivo «predice» sepsis).
- **Deriva de los datos**: cambios en la población, los códigos o los aparatos degradan el modelo (Finlayson y colaboradores, *NEJM*, 2021).
- **Profecía que se cumple sola**: una vez implantado, el modelo cambia las decisiones y, por tanto, los resultados con los que se evaluaría.
- **Fatiga de alertas**: con baja prevalencia, el valor predictivo positivo es bajo y los profesionales acaban ignorando las alarmas.
- **Sesgos e inequidad**: si un grupo está infrarrepresentado o su resultado se mide peor, el modelo funciona peor en él (ver [sesgos, equidad y validación de algoritmos](../sesgos-equidad-y-validacion-de-algoritmos/) y [desigualdades sociales en salud](../../prevencion-y-salud-publica/desigualdades-sociales-en-salud/)).
- **Predecir no es explicar**: las variables con más peso no son necesariamente causas ni dianas de intervención (ver [inferencia causal y aprendizaje automático](../inferencia-causal-y-aprendizaje-automatico/)).

**Cuidado con la interpretación**: un riesgo predicho es una probabilidad para un grupo de personas parecidas, no un destino individual. Igual que con el [número necesario a tratar](../../conceptos-y-metodos/numero-necesario-a-tratar/), lo que interesa es cuántas personas se benefician por cada una a la que se actúa.

## Cómo leer críticamente un modelo predictivo

Siguiendo los dominios de **PROBAST+AI** (*BMJ*, 2025):

1. **Participantes y datos**: ¿de dónde vienen, de qué periodo, se parecen a mi población?
2. **Predictores**: ¿estarán disponibles en el momento de usar el modelo, y medidos igual?
3. **Resultado**: ¿definido de forma objetiva e independiente de los predictores?
4. **Análisis**: ¿suficientes eventos, manejo correcto de datos perdidos, sin fuga de datos?
5. ¿Se informan **discriminación y calibración**, con IC 95 %?
6. ¿Hay **validación externa** y **análisis por subgrupos**?
7. ¿Se evalúa la **utilidad clínica** (beneficio neto) y, mejor aún, el **impacto en resultados**?
8. ¿Sigue **TRIPOD+AI** (ver [guías para publicar estudios con IA](../guias-para-publicar-estudios-con-ia/))?

## Situación en España y Europa

En España, el Sistema Nacional de Salud usa desde hace años herramientas de **estratificación poblacional** como los **Grupos de Morbilidad Ajustados (GMA)**, que clasifican a la población por carga de enfermedad para orientar la atención a la cronicidad; son modelos estadísticos, no de IA, pero plantean las mismas preguntas de calibración y equidad. Un modelo predictivo con finalidad clínica es un **producto sanitario** (Reglamento (UE) 2017/745, supervisado por la AEMPS) y, como sistema de IA, de **alto riesgo** según el Reglamento europeo de IA, con obligaciones de calidad de datos, documentación, supervisión humana y vigilancia poscomercialización (ver [regulación y ética de la IA en salud](../regulacion-y-etica-de-la-ia-en-salud/)).

## Qué falta por saber

- Cuántos modelos implantados **mejoran resultados** en ensayos aleatorizados, no solo en estudios antes-después. Una revisión de alcance de los ensayos aleatorizados de IA en la práctica clínica (Han y colaboradores, *Lancet Digital Health*, 2024) pidió que estos ensayos midan **resultados relevantes para los pacientes**.
- Cómo **recalibrar y vigilar** modelos de forma rutinaria y quién es responsable de hacerlo.
- Cómo evitar que modelos entrenados en hospitales con muchos recursos fallen en atención primaria o en otros países.

## Preguntas de examen

1. **Un modelo tiene un AUC de 0,85, pero predice un riesgo medio del 30 % en una población donde el suceso ocurre en el 10 %. ¿Qué falla?** La calibración global: discrimina bien pero sobreestima el riesgo. Necesita recalibración antes de usarse.
2. **¿Qué compara una curva de decisión?** El beneficio neto de usar el modelo frente a tratar a todos y a nadie, para un rango de umbrales de probabilidad.
3. **¿Por qué un modelo de neumonía aprendió que el asma era protectora?** Porque los pacientes con asma recibían atención más intensiva y morían menos: el modelo captó el efecto del tratamiento, no el riesgo intrínseco. Es un problema de confusión por la indicación.

## Fuentes

1. Escobar GJ, Liu VX, Schuler A, Lawson B, Greene JD, Kipnis P. Automated identification of adults at risk for in-hospital clinical deterioration. *N Engl J Med*. 2020;383:1951-1960.
2. Boussina A, Shashikumar SP, Malhotra A, et al. Impact of a deep learning sepsis prediction model on quality of care and survival. *npj Digit Med*. 2024;7:14.
3. Caruana R, Lou Y, Gehrke J, Koch P, Sturm M, Elhadad N. Intelligible models for healthcare: predicting pneumonia risk and hospital 30-day readmission. *Proceedings of the 21st ACM SIGKDD Conference*. 2015:1721-1730.
4. Van Calster B, McLernon DJ, van Smeden M, Wynants L, Steyerberg EW. Calibration: the Achilles heel of predictive analytics. *BMC Med*. 2019;17:230.
5. Vickers AJ, Elkin EB. Decision curve analysis: a novel method for evaluating prediction models. *Med Decis Making*. 2006;26:565-574.
6. Finlayson SG, Subbaswamy A, Singh K, et al. The clinician and dataset shift in artificial intelligence. *N Engl J Med*. 2021;385:283-286.
7. Wynants L, Van Calster B, Collins GS, et al. Prediction models for diagnosis and prognosis of covid-19: systematic review and critical appraisal. *BMJ*. 2020;369:m1328.
8. Collins GS, Moons KGM, Dhiman P, et al. TRIPOD+AI statement: updated guidance for reporting clinical prediction models that use regression or machine learning methods. *BMJ*. 2024;385:e078378.
9. Moons KGM, et al. PROBAST+AI: an updated quality, risk of bias, and applicability assessment tool for prediction models using regression or artificial intelligence methods. *BMJ*. 2025;388:e082505.
10. Han R, Acosta JN, Shakeri Z, Ioannidis JPA, Topol EJ, Rajpurkar P. Randomised controlled trials evaluating artificial intelligence in clinical practice: a scoping review. *Lancet Digit Health*. 2024;6:e367-e373.
