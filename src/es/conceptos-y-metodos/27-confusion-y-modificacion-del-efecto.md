---
title: Confusión y modificación del efecto
desc: La confusión es una mezcla de efectos que hay que eliminar; la modificación del efecto es una diferencia real entre grupos que hay que describir. Definiciones, ejemplos numéricos con Mantel-Haenszel, la paradoja de Simpson y el caso del amianto y el tabaco.
img: concep-confusion-y-modificacion-de
img_alt: Taza de café y cigarrillos
img_pie: Una variable de confusión abre un camino alternativo entre la exposición y el efecto.
health: si
grupo: Errores y validez
rel: conceptos-y-metodos/sesgos-en-epidemiologia, conceptos-y-metodos/correlacion-no-es-causalidad, conceptos-y-metodos/estandarizacion-de-tasas, conceptos-y-metodos/riesgo-relativo, conceptos-y-metodos/ensayos-clinicos-aleatorizados, calculadoras/calculadora-de-tabla-2-2
---
**En resumen**

- **Qué mide:** La **confusión** es la distorsión de una asociación por una tercera variable relacionada con la exposición y con el efecto. La **modificación del efecto** (interacción) es que la magnitud real de una asociación cambie según otra variable, como la edad o el sexo.
- **Cómo se calcula:** Se compara la medida cruda con las medidas por estratos y con la medida ajustada (Mantel-Haenszel, regresión). Si las de los estratos son parecidas entre sí pero distintas de la cruda, hay confusión; si difieren entre estratos, hay modificación del efecto.
- **Cómo se interpreta:** La confusión se **controla** y se informa la medida ajustada; la modificación del efecto se **describe** y se informan las medidas de cada estrato.
- **Errores frecuentes:** Ajustar por una variable intermedia o por un colisionador; creer que ajustar elimina toda la confusión; dar una única medida promedio cuando el efecto cambia mucho entre grupos.

## Qué es la confusión

Una variable de **confusión** (o factor de confusión) es un factor que mezcla su efecto con el de la exposición estudiada y hace que la asociación observada no refleje el efecto causal. Clásicamente debe cumplir tres condiciones:

1. Estar **asociada con la exposición** en la población de estudio.
2. Ser **causa (o marcador de una causa) del efecto**, también entre los no expuestos.
3. **No ser un paso intermedio** en el camino causal entre exposición y efecto.

El ejemplo de manual: los bebedores de café tienen más cáncer de pulmón. No porque el café lo cause, sino porque, en muchas poblaciones, quienes beben más café también fuman más. El [tabaquismo](../../enfermedades/tabaquismo/) está asociado al café y causa cáncer de pulmón: es un factor de confusión. La epidemiología causal moderna lo representa con **diagramas causales (DAG)**: la confusión es un «camino por la puerta de atrás» abierto entre exposición y efecto que hay que bloquear.

La confusión puede **crear** una asociación inexistente, **ocultar** una real, **exagerarla** o incluso **invertir su sentido**. Es la principal razón por la que [correlación no es causalidad](../correlacion-no-es-causalidad/).

## Ejemplo numérico de confusión (ejemplo inventado)

Cohorte de 10.000 personas seguidas diez años. Se estudia el café y el cáncer de pulmón.

**Tabla cruda** (sin tener en cuenta el tabaco):

| | Casos | Total | Riesgo |
|---|---|---|---|
| Bebedores de café | 82 | 5.000 | 1,64 % |
| No bebedores | 28 | 5.000 | 0,56 % |

RR crudo = 0,0164 / 0,0056 = **2,93**.

**Estratificada por tabaco:**

| Estrato | Café: casos/total | Sin café: casos/total | RR |
|---|---|---|---|
| Fumadores | 80/4.000 (2 %) | 20/1.000 (2 %) | **1,0** |
| No fumadores | 2/1.000 (0,2 %) | 8/4.000 (0,2 %) | **1,0** |

Dentro de cada estrato el café no cambia el riesgo. La asociación cruda se debía a que el 80 % de los bebedores de café fumaba, frente al 20 % de los no bebedores.

**RR ajustado de Mantel-Haenszel:**

RR(MH) = Σ [a × N0 / T] / Σ [c × N1 / T]

donde, en cada estrato, a = casos expuestos, c = casos no expuestos, N1 = total de expuestos, N0 = total de no expuestos y T = total del estrato.

- Fumadores: a × N0 / T = 80 × 1.000 / 5.000 = 16; c × N1 / T = 20 × 4.000 / 5.000 = 16.
- No fumadores: 2 × 4.000 / 5.000 = 1,6; 8 × 1.000 / 5.000 = 1,6.
- RR(MH) = (16 + 1,6) / (16 + 1,6) = **1,0**.

Una regla práctica muy usada: si la medida ajustada difiere de la cruda en más de un 10 %, la variable es un factor de confusión relevante. Puedes hacer los cálculos de cada estrato con la [calculadora de tabla 2×2](../../calculadoras/calculadora-de-tabla-2-2/).

## La paradoja de Simpson: un caso real

La confusión extrema puede invertir una asociación. En 1986, Charig y colaboradores compararon en el *BMJ* dos técnicas para extraer cálculos renales:

| Tamaño del cálculo | Cirugía abierta (A) | Nefrolitotomía percutánea (B) |
|---|---|---|
| Pequeños | 81/87 (93 %) | 234/270 (87 %) |
| Grandes | 192/263 (73 %) | 55/80 (69 %) |
| **Total** | 273/350 (**78 %**) | 289/350 (**83 %**) |

La técnica A tiene más éxito en cálculos pequeños **y** en grandes, pero menos en el total. ¿Por qué? Porque A se usaba sobre todo en cálculos grandes, más difíciles. El tamaño del cálculo es el factor de confusión (aquí, **confusión por indicación**, muy frecuente en estudios de tratamientos con datos de la práctica clínica).

## Cómo se controla la confusión

| Momento | Método | Comentario |
|---|---|---|
| Diseño | **Aleatorización** | Reparte por igual los factores de confusión conocidos y desconocidos; es la gran ventaja del [ensayo clínico aleatorizado](../ensayos-clinicos-aleatorizados/) |
| Diseño | **Restricción** | Estudiar solo no fumadores, por ejemplo; limita la generalización |
| Diseño | **Emparejamiento** | Frecuente en [casos y controles](../estudios-de-casos-y-controles/); exige análisis emparejado |
| Análisis | **Estratificación** y Mantel-Haenszel | Transparente, útil con pocas variables |
| Análisis | **[Estandarización](../estandarizacion-de-tasas/)** | Clásica para comparar tasas con distinta estructura de edad |
| Análisis | **Regresión multivariable** | Ajusta muchas variables a la vez |
| Análisis | **Puntuaciones de propensión**, ponderación por probabilidad inversa | Útiles en estudios de tratamientos con datos de registros |
| Análisis | **Variables instrumentales**, aleatorización mendeliana | Intentan controlar también la confusión no medida, con supuestos fuertes |

**Cuidado con la interpretación**: el ajuste solo corrige la confusión **por las variables medidas, y medidas bien**. Queda casi siempre **confusión residual** (variables mal medidas, como «fumador sí/no» en vez de paquetes-año) y confusión por factores no medidos. Además, ajustar por una variable que está en el camino causal (un **mediador**) o por un efecto común de exposición y desenlace (un **colisionador**) puede **introducir** un sesgo en lugar de quitarlo.

## Qué es la modificación del efecto

Hay **modificación del efecto** cuando el efecto de una exposición es realmente distinto según los valores de una tercera variable. No es un error que eliminar, sino **información valiosa**: dice a quién afecta más una exposición o a quién beneficia más una intervención.

Depende de la escala:

- **Escala multiplicativa:** se comparan los riesgos relativos de los estratos.
- **Escala aditiva:** se comparan las diferencias de riesgos. Para la salud pública es la más relevante, porque indica **cuántos casos** se evitarían actuando en cada grupo (ver [riesgo atribuible](../riesgo-atribuible-y-fraccion-atribuible/)).

### Un caso clásico: amianto y tabaco

En la cohorte de trabajadores del aislamiento estudiada por Hammond, Selikoff y Seidman (publicada en 1979), la mortalidad por cáncer de pulmón, comparada con los no fumadores no expuestos, fue aproximadamente:

| Grupo | RR aproximado |
|---|---|
| Ni amianto ni tabaco | 1 (referencia) |
| Solo amianto | ~5 |
| Solo tabaco | ~11 |
| Amianto y tabaco | ~53 |

Si los efectos se **sumaran** (escala aditiva), esperaríamos 1 + 4 + 10 ≈ 15. Lo observado (~53) se parece más al producto (5 × 11 ≈ 55): hay una fuerte **interacción en escala aditiva** (sinergia), aunque apenas la haya en escala multiplicativa. El exceso de riesgo debido a la interacción (RERI) = RR11 − RR10 − RR01 + 1 ≈ 53 − 5 − 11 + 1 = **38**. Consecuencia práctica: dejar de fumar evita muchos más cánceres en los expuestos al amianto, un argumento central de la [salud laboral](../../prevencion-y-salud-publica/salud-laboral/).

### Ejemplo numérico de modificación del efecto (ejemplo inventado)

Una vacuna se evalúa por edad. En menores de 65 años, riesgo de hospitalización 2 % en no vacunados y 0,4 % en vacunados (RR = 0,2; eficacia 80 %). En mayores de 65, 6 % frente a 3 % (RR = 0,5; eficacia 50 %). La edad **modifica** la eficacia relativa; dar un RR global ocultaría que la vacuna protege menos a los mayores. Sin embargo, en escala aditiva evita 1,6 hospitalizaciones por cada 100 vacunados jóvenes y 3 por cada 100 mayores: en términos absolutos beneficia más a los mayores. Es lo que se ve con la [vacuna de la gripe](../../vacunas/vacuna-de-la-gripe/) y la [eficacia y efectividad vacunal](../../vacunas/eficacia-y-efectividad-vacunal/).

## Cómo distinguirlas

| | Confusión | Modificación del efecto |
|---|---|---|
| Qué es | Sesgo: mezcla de efectos | Fenómeno real de la biología o de la sociedad |
| Medidas por estratos | Parecidas entre sí, distintas de la cruda | Distintas entre sí |
| Qué hacer | Controlarla y dar la medida ajustada | Describirla y dar las medidas de cada estrato |
| Depende de la escala | No | Sí (aditiva o multiplicativa) |
| ¿Puede darse a la vez? | Sí: una variable puede ser confusora y modificadora | |

Una diferencia entre estratos puede deberse al **azar**, sobre todo si los subgrupos son pequeños. Por eso las pruebas de interacción deben estar **planificadas de antemano** y los análisis de subgrupos post hoc se interpretan con mucha cautela.

## Errores frecuentes, también en prensa

- «**Los resultados se ajustaron por edad y sexo, así que la relación es causal**»: puede quedar confusión por tabaco, renta o actividad física.
- «**Funciona en mujeres pero no en hombres**» a partir de un subgrupo pequeño: puede ser azar.
- Presentar solo RR por grupos y olvidar el riesgo absoluto: **un riesgo relativo sin el riesgo absoluto no informa**.
- Confundir confusión con [sesgo de selección](../sesgos-en-epidemiologia/): ambos afectan a la validez interna, pero se previenen de forma distinta.

## Relación con otras medidas

La confusión afecta a cualquier medida de asociación: [riesgo relativo](../riesgo-relativo/), [odds ratio](../odds-ratio/) o [hazard ratio](../hazard-ratio-y-analisis-de-supervivencia/). En los [estudios ecológicos](../estudios-ecologicos/) es especialmente difícil de controlar. Los [criterios de Bradford Hill](../causalidad-y-criterios-de-bradford-hill/) se aplican una vez razonablemente descartada.

## Preguntas de examen típicas

**1. El RR crudo es 2,5; los RR estratificados por edad son 1,1 y 1,2. ¿Qué ocurre?** Respuesta: la edad es un **factor de confusión**; se informa el RR ajustado (~1,15).

**2. El RR es 1,2 en no fumadores y 4,0 en fumadores, y el crudo es 2,3. ¿Qué se informa?** Respuesta: hay **modificación del efecto** por el tabaco; se dan los dos RR por separado, no un promedio.

**3. ¿Qué método de diseño controla también los factores de confusión desconocidos?** Respuesta: la **aleatorización**.

## Fuentes

1. Celentano DD, Szklo M, Farag YMK. *Gordis Epidemiology*. 7.ª ed. Filadelfia: Elsevier; 2024.
2. Hernán MA, Robins JM. *Causal Inference: What If*. Boca Raton: Chapman & Hall/CRC; 2020 (revisión en línea de 2024).
3. Cashin AG, Hansford HJ, Hernán MA, et al. Transparent reporting of observational studies emulating a target trial: the TARGET statement. *JAMA*. 2025;334(12):1084-1093 (publicado también en *BMJ*. 2025;390:e087179).
4. Higgins JPT, Morgan RL, Rooney AA, et al. A tool to assess risk of bias in non-randomized follow-up studies of exposure effects (ROBINS-E). *Environ Int*. 2024;186:108602.
5. Lash TL, VanderWeele TJ, Haneuse S, Rothman KJ. *Modern Epidemiology*. 4.ª ed. Filadelfia: Wolters Kluwer; 2021.
6. Charig CR, Webb DR, Payne SR, Wickham JE. Comparison of treatment of renal calculi by open surgery, percutaneous nephrolithotomy, and extracorporeal shockwave lithotripsy. *BMJ*. 1986;292:879-882.
7. Hammond EC, Selikoff IJ, Seidman H. Asbestos exposure, cigarette smoking and death rates. *Ann N Y Acad Sci*. 1979;330:473-490.
8. Mantel N, Haenszel W. Statistical aspects of the analysis of data from retrospective studies of disease. *J Natl Cancer Inst*. 1959;22:719-748.
9. Knol MJ, VanderWeele TJ. Recommendations for presenting analyses of effect modification and interaction. *Int J Epidemiol*. 2012;41(2):514-520.
