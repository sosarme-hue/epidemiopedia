---
title: Inferencia causal y aprendizaje automático
desc: Predecir no es lo mismo que saber qué pasaría si interviniéramos. Cómo se combinan el aprendizaje automático y la inferencia causal (ensayo diana, puntuación de propensión, TMLE, doble aprendizaje automático, bosques causales), con un ejemplo resuelto y sus trampas.
img: ia-inferencia-causal
img_alt: Grafo acíclico dirigido con los supuestos de la aleatorización mendeliana
img_pie: Un diagrama causal hace explícitas las hipótesis; el aprendizaje automático puede ayudar a estimar, pero no a sustituir ese razonamiento.
health: si
grupo: Métodos
rel: ia-en-epidemiologia/aprendizaje-automatico-frente-a-estadistica-clasica, ia-en-epidemiologia/modelos-predictivos-de-riesgo-con-ia, conceptos-y-metodos/confusion-y-modificacion-del-efecto, conceptos-y-metodos/causalidad-y-criterios-de-bradford-hill, conceptos-y-metodos/ensayos-clinicos-aleatorizados, vacunas/eficacia-y-efectividad-vacunal
---
**En resumen**

- **Qué es:** El uso de algoritmos de aprendizaje automático **dentro de un marco causal explícito** (pregunta bien definida, diagrama de causas, ensayo diana) para estimar qué pasaría si se interviniera: vacunar, tratar, cambiar una política. El algoritmo ayuda a ajustar por muchos confusores o a buscar efectos distintos en subgrupos; **no decide qué es causa**.
- **Para qué sirve en epidemiología:** Estimar efectos de intervenciones con datos observacionales masivos (historias clínicas, registros), con métodos como la puntuación de propensión ajustada con aprendizaje automático, la estimación por máxima verosimilitud dirigida (TMLE), el doble aprendizaje automático y los bosques causales.
- **Ejemplo real:** En Israel, un estudio que emuló un ensayo con casi 600.000 parejas emparejadas de personas vacunadas y no vacunadas estimó una efectividad del 92 % de la vacuna BNT162b2 frente a la infección documentada por SARS-CoV-2 (*NEJM*, 2021), en línea con el ensayo aleatorizado.
- **Límites:** Ningún algoritmo corrige la **confusión no medida**; los métodos flexibles pueden dar intervalos de confianza engañosos si se usan mal, y los efectos «personalizados» suelen ser exploratorios.

## Qué es y cómo funciona

### Tres tareas distintas

Miguel Hernán y colaboradores propusieron en 2019 clasificar las tareas de la ciencia de datos en salud en tres:

| Tarea | Pregunta | Ejemplo | Qué hace falta |
|---|---|---|---|
| **Descripción** | ¿Qué hay? | Incidencia de gripe por edad | Buenos datos y medidas de frecuencia |
| **Predicción** | ¿Qué pasará? | Riesgo de ingreso de cada persona | Asociaciones estables; validación |
| **Predicción contrafactual** (causal) | ¿Qué pasaría si…? | Ingresos evitados si se vacunara a todos | Conocimiento experto sobre las causas, además de datos |

El aprendizaje automático es excelente en la segunda tarea. La tercera requiere algo que los datos solos no dan: **hipótesis sobre la estructura causal** (qué variables son confusoras, cuáles mediadoras, cuáles colisionadores). Un algoritmo que predice muy bien el ingreso puede usar variables que son consecuencia del tratamiento o marcadores de la [confusión](../../conceptos-y-metodos/confusion-y-modificacion-del-efecto/), y por eso **sus «variables importantes» no son dianas de intervención**. Recuerda el modelo que aprendió que el asma protegía de morir por neumonía (ver [modelos predictivos de riesgo con IA](../modelos-predictivos-de-riesgo-con-ia/)).

### El marco: el ensayo diana

Hernán y Robins propusieron en 2016 empezar cualquier análisis causal con datos observacionales (por ejemplo, de [cohortes](../../conceptos-y-metodos/estudios-de-cohortes/)) describiendo el **ensayo diana** (*target trial*): el [ensayo aleatorizado](../../conceptos-y-metodos/ensayos-clinicos-aleatorizados/) ideal que querríamos hacer (criterios de elegibilidad, estrategias comparadas, asignación, inicio del seguimiento, resultado, contraste causal) y después **emularlo** con los datos disponibles. Esto evita errores clásicos como el sesgo de tiempo inmortal. En 2025 se publicó la guía **TARGET** (*BMJ* y *JAMA*) para informar de estos estudios.

Solo dentro de ese marco entra el aprendizaje automático, como herramienta para estimar las piezas del análisis.

### Dónde ayuda el aprendizaje automático

| Método | Qué hace | Papel del aprendizaje automático |
|---|---|---|
| **Puntuación de propensión** | Probabilidad de recibir la exposición según los confusores; se usa para emparejar o ponderar | Estimar esa probabilidad sin suponer relaciones lineales |
| **TMLE** (van der Laan y Rubin, 2006) | Combina un modelo del resultado y uno de la exposición y corrige el primero con el segundo | Ambos modelos se ajustan con *Super Learner*, una combinación de algoritmos |
| **Doble aprendizaje automático** (Chernozhukov y colaboradores, 2018) | Elimina de exposición y resultado lo que explican los confusores y estima el efecto con lo que queda | Los dos ajustes se hacen con cualquier algoritmo, con división de la muestra |
| **Bosques causales** (Wager y Athey, 2018) | Buscan cómo varía el efecto entre personas (efecto heterogéneo) | Árboles adaptados para estimar diferencias de efecto, no de riesgo |

TMLE y el doble aprendizaje automático son **«doblemente robustos»**: el efecto es correcto si al menos uno de los dos modelos (exposición o resultado) está bien especificado, y permiten calcular intervalos de confianza válidos aunque se usen algoritmos flexibles.

### Ejemplo resuelto: ponderar para comparar lo comparable

**Ejemplo** (datos inventados): queremos saber si la vacuna antigripal reduce los ingresos en mayores. Hay 2.000 personas: 1.000 robustas y 1.000 frágiles. Las robustas se vacunan más (80 %) que las frágiles (20 %).

| Grupo | Vacunadas | Riesgo de ingreso | No vacunadas | Riesgo de ingreso |
|---|---|---|---|---|
| Robustas | 800 | 2 % (16) | 200 | 4 % (8) |
| Frágiles | 200 | 10 % (20) | 800 | 20 % (160) |

1. **Análisis crudo:** vacunadas 36/1.000 = 3,6 %; no vacunadas 168/1.000 = 16,8 %. [Riesgo relativo](../../conceptos-y-metodos/riesgo-relativo/) = 3,6/16,8 = **0,21**: la vacuna parecería evitar el 79 % de los ingresos.
2. **Dentro de cada estrato**, el RR es 2/4 = 0,5 y 10/20 = 0,5. La fragilidad confunde: los frágiles se vacunan menos y enferman más.
3. **Ponderación por la inversa de la propensión:** la probabilidad de vacunarse es 0,8 en robustos y 0,2 en frágiles. Cada vacunado robusto pesa 1/0,8 = 1,25; cada vacunado frágil, 1/0,2 = 5. Así, los vacunados «representan» a 800 × 1,25 = 1.000 robustos y 200 × 5 = 1.000 frágiles. Riesgo ponderado con vacuna = (1.000 × 0,02 + 1.000 × 0,10) / 2.000 = **6 %**. Igual con los no vacunados (pesos 1/0,2 = 5 y 1/0,8 = 1,25): (1.000 × 0,04 + 1.000 × 0,20) / 2.000 = **12 %**.
4. **RR ajustado = 6/12 = 0,5**: la vacuna reduce los ingresos a la mitad, no en un 79 %.

Con dos estratos basta una tabla. Con 300 posibles confusores de la historia clínica (diagnósticos, fármacos, visitas, analíticas), la propensión hay que **estimarla con un modelo**, y ahí el aprendizaje automático es útil. Pero si la fragilidad **no está registrada**, ningún algoritmo la ajustará.

## Estudios y aplicaciones reales

### Efectividad vacunal con datos masivos (Israel, 2021)

Dagan y colaboradores emplearon los datos del servicio de salud Clalit para emular un ensayo de la vacuna BNT162b2 frente a la COVID-19: **596.618 personas vacunadas emparejadas con otras tantas no vacunadas** según muchas características. La [efectividad](../../vacunas/eficacia-y-efectividad-vacunal/) estimada a partir de los 7 días de la segunda dosis fue del **92 % frente a la infección documentada, 94 % frente a la enfermedad sintomática y 87 % frente al ingreso** (*NEJM*, 2021), coherente con el ensayo aleatorizado. No usó algoritmos complejos, pero muestra el marco al que el aprendizaje automático se incorpora: pregunta bien definida, emparejamiento por muchas variables y comparación con un ensayo.

### Efectos heterogéneos: ¿quién se beneficia más?

Varios grupos han aplicado métodos causales de aprendizaje automático a ensayos ya hechos para buscar quién se beneficia más de una intervención. Por ejemplo, Duan y colaboradores (2019) analizaron con bosques causales el ensayo SPRINT de control intensivo de la [presión arterial](../../enfermedades/hipertension-arterial/) para predecir el beneficio individual. Estos resultados son **generadores de hipótesis**: buscar subgrupos en muchos sitios multiplica los falsos hallazgos, y casi ninguno se ha confirmado en un ensayo nuevo.

### El panorama en 2024

La revisión de Feuerriegel y colaboradores (*Nature Medicine*, 2024) sobre aprendizaje automático causal en medicina concluye que estos métodos son prometedores para personalizar tratamientos, pero que su uso exige **hipótesis causales explícitas**, comprobación de la positividad y validación cuidadosa, y que todavía hay pocas aplicaciones con impacto demostrado.

## Ventajas frente a los métodos clásicos

- **Menos riesgo de especificar mal** la relación entre confusores y exposición o resultado (ver [aprendizaje automático frente a estadística clásica](../aprendizaje-automatico-frente-a-estadistica-clasica/)).
- Manejo de **muchos confusores** (cientos de variables de la historia clínica).
- **Robustez doble** (TMLE, doble aprendizaje automático) con intervalos de confianza válidos.
- Herramientas para explorar **efectos heterogéneos** de forma más disciplinada que el análisis de subgrupos tradicional.

## Límites, sesgos y errores frecuentes

- **Confusión no medida:** el problema central de la epidemiología observacional sigue ahí. Los algoritmos ajustan mejor lo que se ha medido, nada más.
- **Ajustar por lo que no se debe:** meter todas las variables disponibles incluye mediadores y colisionadores e introduce [sesgos](../../conceptos-y-metodos/sesgos-en-epidemiologia/). La selección de variables debe guiarse por un diagrama causal, no por su capacidad predictiva.
- **Falta de positividad:** si en algún grupo nadie (o todos) recibe la exposición, no hay con quién comparar; los pesos extremos lo delatan.
- **Sesgos de diseño** que el algoritmo no ve: tiempo inmortal, inicio del seguimiento mal alineado, usuarios prevalentes.
- **Inferencia inválida** si se usan algoritmos flexibles sin división de la muestra ni corrección.
- **Confundir explicabilidad con causalidad:** los valores SHAP y otros métodos de «IA explicable» describen el modelo, no el mundo.

**Cuidado con la interpretación**: un estudio que titula «el aprendizaje automático identifica las causas de…» casi siempre ha encontrado **predictores**. Para hablar de causas hacen falta un diseño y unas hipótesis que la [correlación](../../conceptos-y-metodos/correlacion-no-es-causalidad/) no aporta, como recordaban los [criterios de Bradford Hill](../../conceptos-y-metodos/causalidad-y-criterios-de-bradford-hill/).

## Cómo leer críticamente un estudio causal con aprendizaje automático

1. ¿Se formula una **pregunta causal precisa** (intervención, comparador, población, resultado, horizonte)?
2. ¿Se describe el **ensayo diana** y cómo se emula? ¿Sigue la guía **TARGET**?
3. ¿Hay un **diagrama causal** que justifique los confusores elegidos?
4. ¿Se comprueba la **positividad** (distribución de la propensión, pesos extremos)?
5. ¿Se usa un estimador con **inferencia válida** (TMLE, doble aprendizaje automático con división de la muestra)?
6. ¿Hay **análisis de sensibilidad** frente a confusión no medida (por ejemplo, el valor E)?
7. ¿Se comparan los resultados con **ensayos existentes** o controles negativos?
8. Si se buscan efectos heterogéneos, ¿se **validan** en otros datos?

## Situación en España y Europa

Las bases de datos poblacionales de atención primaria, como **BIFAP** (AEMPS) o **SIDIAP** (Cataluña), se usan cada vez más para emular ensayos en farmacoepidemiología. La red europea **DARWIN EU**, coordinada por la Agencia Europea de Medicamentos desde 2022, genera evidencia de vida real a partir de historias clínicas de varios países con un modelo común de datos. El **Espacio Europeo de Datos Sanitarios** (Reglamento (UE) 2025/327) ampliará este acceso con fines de investigación y salud pública, con garantías de protección de datos.

## Qué falta por saber

- Cuándo los métodos causales de aprendizaje automático **cambian de verdad las conclusiones** frente a una buena regresión con un diagrama causal.
- Cómo validar **efectos individualizados**, que por definición no se observan.
- Cómo combinar datos de ensayos y de vida real para estimar efectos en poblaciones no incluidas en los ensayos.

## Preguntas de examen

1. **¿Por qué no deben usarse las variables más importantes de un modelo predictivo como dianas de intervención?** Porque la importancia predictiva refleja asociación, que puede deberse a confusión, causalidad inversa o efecto del tratamiento; no indica qué pasaría al modificar la variable.
2. **¿Qué significa que un estimador sea doblemente robusto?** Que el efecto estimado es consistente si al menos uno de los dos modelos (el de la exposición o el del resultado) está bien especificado.
3. **En un estudio observacional, ¿puede el aprendizaje automático corregir la confusión por una variable que no se registró?** No. Solo puede ajustar mejor por los confusores medidos; para los no medidos hacen falta análisis de sensibilidad u otros diseños.

## Fuentes

1. Hernán MA, Robins JM. *Causal Inference: What If*. Boca Ratón: Chapman & Hall/CRC; 2020 (versión revisada, 2024).
2. Hernán MA, Robins JM. Using big data to emulate a target trial when a randomized trial is not available. *Am J Epidemiol*. 2016;183:758-764.
3. Hernán MA, Hsu J, Healy B. A second chance to get causal inference right: a classification of data science tasks. *Chance*. 2019;32:42-49.
4. Cashin AG, Hansford HJ, et al. Transparent reporting of observational studies emulating a target trial: the TARGET statement. *BMJ*. 2025;390:e087179 (publicada también en *JAMA*, 2025).
5. van der Laan MJ, Rubin D. Targeted maximum likelihood learning. *Int J Biostat*. 2006;2(1).
6. Chernozhukov V, Chetverikov D, Demirer M, et al. Double/debiased machine learning for treatment and structural parameters. *Econom J*. 2018;21:C1-C68.
7. Wager S, Athey S. Estimation and inference of heterogeneous treatment effects using random forests. *J Am Stat Assoc*. 2018;113:1228-1242.
8. Dagan N, Barda N, Kepten E, et al. BNT162b2 mRNA Covid-19 vaccine in a nationwide mass vaccination setting. *N Engl J Med*. 2021;384:1412-1423.
9. Duan T, Rajpurkar P, Laird D, Ng AY, Basu S. Clinical value of predicting individual treatment effects for intensive blood pressure therapy. *Circ Cardiovasc Qual Outcomes*. 2019;12:e005010.
10. Feuerriegel S, Frauen D, Melnychuk V, et al. Causal machine learning for predicting treatment outcomes. *Nat Med*. 2024;30:958-968.
11. Reglamento (UE) 2025/327 del Parlamento Europeo y del Consejo, relativo al Espacio Europeo de Datos de Salud. *Diario Oficial de la Unión Europea*. 2025.
