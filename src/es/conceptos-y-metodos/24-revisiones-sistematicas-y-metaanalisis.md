---
title: Revisiones sistemáticas y metaanálisis
desc: Una revisión sistemática reúne con un método explícito y reproducible todos los estudios sobre una pregunta; el metaanálisis combina sus resultados en una sola estimación. Cómo se hacen, cómo se lee un forest plot, qué es la heterogeneidad y cuándo desconfiar.
img: concep-revisiones-sistematicas-y-m
img_alt: Diagrama de bosque (forest plot) de un metaanálisis
img_pie: El forest plot resume en una figura los resultados de cada estudio y su combinación.
health: si
grupo: Diseños de estudio
rel: conceptos-y-metodos/ensayos-clinicos-aleatorizados, conceptos-y-metodos/piramide-de-la-evidencia-y-grade, conceptos-y-metodos/sesgos-en-epidemiologia, guias-y-recursos/prisma, preguntas-frecuentes/por-que-un-estudio-dice-una-cosa-y-otro-la-contraria
---
**En resumen**

- **Qué mide:** Lo que dice **el conjunto de la evidencia** sobre una pregunta concreta (por ejemplo, si una vacuna previene hospitalizaciones), en lugar de lo que dice un estudio aislado.
- **Cómo se calcula:** La revisión sistemática busca, selecciona y valora todos los estudios con un protocolo previo; el metaanálisis los combina con una **media ponderada** (más peso a los estudios más precisos) y mide la **heterogeneidad** (I²).
- **Cómo se interpreta:** Con el **forest plot**: cada estudio es un cuadrado con su intervalo; el rombo final es el efecto combinado. Su fiabilidad depende de la calidad de los estudios incluidos y de su coherencia.
- **Errores frecuentes:** Creer que un metaanálisis es siempre la mejor evidencia («basura entra, basura sale»), ignorar el sesgo de publicación y combinar estudios demasiado distintos.

## Qué son

Una **revisión sistemática** es una síntesis de la evidencia que responde a una **pregunta bien definida** (formato PICO: población, intervención o exposición, comparador, desenlace) mediante **métodos explícitos, predefinidos y reproducibles** para buscar, seleccionar, valorar y resumir todos los estudios pertinentes. Se diferencia de la **revisión narrativa** clásica, en la que un experto elige los artículos que conoce y le parecen relevantes, con riesgo de que su opinión dirija la selección.

Un **metaanálisis** es la técnica **estadística** que combina los resultados numéricos de varios estudios en una estimación global. Puede haber revisiones sistemáticas sin metaanálisis (cuando los estudios son demasiado distintos para combinarlos) y metaanálisis sin revisión sistemática (por ejemplo, de los estudios de un solo laboratorio), aunque estos últimos son mucho menos fiables.

Las revisiones sistemáticas de [ensayos clínicos aleatorizados](../ensayos-clinicos-aleatorizados/) bien hechas ocupan la cúspide de la [pirámide de la evidencia](../piramide-de-la-evidencia-y-grade/) para preguntas sobre intervenciones. También se hacen de estudios observacionales ([cohortes](../estudios-de-cohortes/), [casos y controles](../estudios-de-casos-y-controles/)), de pruebas diagnósticas, de pronóstico y de prevalencia.

## Por qué hacen falta

- **Un estudio aislado puede equivocarse** por azar o por sesgo; muchos estudios pequeños no tienen potencia suficiente para detectar un efecto moderado. Por eso [un estudio dice una cosa y otro la contraria](../../preguntas-frecuentes/por-que-un-estudio-dice-una-cosa-y-otro-la-contraria/).
- **La literatura es inabarcable**: nadie puede leer todos los ensayos de un tema.
- **Ejemplo histórico**: un metaanálisis acumulado de los ensayos de estreptocinasa en el infarto (Lau y cols., *NEJM*, 1992) mostró que su beneficio sobre la mortalidad era claro desde principios de los años setenta, muchos años antes de que los libros de texto lo recomendaran de forma generalizada.
- El logotipo de **Cochrane**, organización fundada en 1993, es un forest plot de los ensayos de corticoides prenatales en el parto prematuro: un tratamiento que reducía la mortalidad de los recién nacidos y que tardó años en generalizarse porque nadie había reunido la evidencia.

## Cómo se hace, paso a paso

| Paso | Qué se hace | Herramienta o norma |
|---|---|---|
| 1. Pregunta | Definir PICO y criterios de inclusión | — |
| 2. Protocolo | Registrar métodos antes de empezar | PROSPERO, protocolos Cochrane |
| 3. Búsqueda | Varias bases (PubMed/MEDLINE, Embase, CENTRAL), registros de ensayos, literatura gris, sin restricción de idioma si es posible | Estrategia reproducible |
| 4. Selección | Dos revisores independientes, por título y resumen y luego a texto completo | Diagrama de flujo PRISMA |
| 5. Extracción | Datos de cada estudio, por duplicado | Formularios estandarizados |
| 6. Riesgo de sesgo | Valorar cada estudio | RoB 2 (ensayos), ROBINS-I (intervenciones no aleatorizadas), ROBINS-E (exposiciones) |
| 7. Síntesis | Metaanálisis si procede; si no, síntesis narrativa estructurada | Forest plot |
| 8. Certeza | Valorar la confianza en cada resultado | [GRADE](../piramide-de-la-evidencia-y-grade/) |
| 9. Publicación | Informe completo y transparente | [PRISMA 2020](../../guias-y-recursos/prisma/) (27 ítems) |

El manual de referencia es el *Cochrane Handbook for Systematic Reviews of Interventions*, cuya versión vigente en línea es la 6.5 (2024). Para valorar la calidad de una revisión ya publicada se usa AMSTAR 2.

## Cómo se calcula un metaanálisis

El método básico es la **media ponderada por el inverso de la varianza**: cada estudio pesa más cuanto más preciso es (más participantes y más eventos). Los cocientes ([riesgo relativo](../riesgo-relativo/), [odds ratio](../odds-ratio/), hazard ratio) se combinan en escala **logarítmica**.

- Peso de cada estudio: `w = 1 / EE²` (EE: error estándar del logaritmo del RR)
- Efecto combinado: `ln RRc = Σ(w × ln RR) / Σw`
- Error estándar combinado: `EEc = 1 / √Σw`
- Heterogeneidad: `Q = Σ w × (ln RR − ln RRc)²`, con k − 1 grados de libertad
- `I² = (Q − gl) / Q`, expresado en porcentaje (0 si Q < gl)

### Ejemplo resuelto (ejemplo, datos inventados)

Tres ensayos evalúan un programa de visitas domiciliarias para reducir los reingresos.

| Estudio | RR | ln RR | EE | Peso w = 1/EE² | Peso (%) |
|---|---|---|---|---|---|
| A | 0,80 | −0,223 | 0,20 | 25,0 | 14,8 % |
| B | 0,70 | −0,357 | 0,10 | 100,0 | 59,0 % |
| C | 0,90 | −0,105 | 0,15 | 44,4 | 26,2 % |
| **Total** | | | | **169,4** | 100 % |

1. Σ(w × ln RR) = (25 × −0,223) + (100 × −0,357) + (44,4 × −0,105) = −5,58 − 35,67 − 4,68 = −45,93.
2. ln RRc = −45,93 / 169,4 = −0,271 → **RRc = e^−0,271 = 0,76**.
3. EEc = 1 / √169,4 = 0,077.
4. IC 95 %: −0,271 ± 1,96 × 0,077 = −0,422 a −0,121 → **0,66 a 0,89**.
5. Q = 25 × (0,048)² + 100 × (−0,086)² + 44,4 × (0,166)² ≈ 0,06 + 0,73 + 1,22 = 2,01; con 2 grados de libertad.
6. I² = (2,01 − 2) / 2,01 ≈ **0 %**: no hay heterogeneidad apreciable más allá del azar.

Conclusión del ejemplo: el programa se asocia con una reducción del 24 % de los reingresos (RR 0,76; IC 95 %: 0,66 a 0,89). El estudio B, el más grande, aporta casi el 60 % del peso. Para convertirlo en un número de pacientes, hace falta el riesgo basal y el [número necesario a tratar](../numero-necesario-a-tratar/).

### Efectos fijos y efectos aleatorios

- **Efectos fijos (común)**: supone que todos los estudios estiman el mismo efecto verdadero y que las diferencias son solo azar.
- **Efectos aleatorios** (por ejemplo, DerSimonian-Laird o REML): supone que el efecto verdadero varía entre estudios (por población, dosis, contexto) y estima su media. Da más peso relativo a los estudios pequeños y un intervalo más ancho.

Con heterogeneidad cercana a cero, ambos dan resultados casi iguales, como en el ejemplo.

## Cómo se interpreta

### El forest plot

Cada fila es un estudio: el **cuadrado** marca su estimación (su tamaño, el peso) y la **línea horizontal**, su [intervalo de confianza](../intervalos-de-confianza-y-valor-p/). La **línea vertical** marca el no efecto (RR = 1). El **rombo** final es el efecto combinado: su centro, la estimación; su anchura, el intervalo. Si el rombo no toca la línea vertical, el resultado combinado es estadísticamente significativo.

### La heterogeneidad

| I² | Interpretación orientativa (Cochrane Handbook) |
|---|---|
| 0 a 40 % | Puede no ser importante |
| 30 a 60 % | Moderada |
| 50 a 90 % | Sustancial |
| 75 a 100 % | Considerable |

Los tramos se solapan a propósito: I² se interpreta junto con el número de estudios y la dirección de los efectos. Cuando hay heterogeneidad, la pregunta no es «¿qué media sale?», sino «**¿por qué difieren?**» (análisis de subgrupos o metarregresión, ver [confusión y modificación del efecto](../confusion-y-modificacion-del-efecto/)).

### El sesgo de publicación

Los estudios con resultados favorables y significativos se publican más, antes y en revistas más leídas. El **gráfico en embudo** (*funnel plot*) representa cada estudio según su efecto y su precisión: sin sesgo, forma un embudo simétrico; si faltan los estudios pequeños con resultados nulos, queda asimétrico. La prueba de Egger lo cuantifica, aunque con menos de diez estudios tiene poca potencia. Los registros obligatorios de ensayos ayudan a encontrar los no publicados.

## Ejemplos reales

- **Triple vírica y autismo.** Un metaanálisis de estudios de cohortes y de casos y controles con más de 1,2 millones de niños (Taylor y cols., *Vaccine*, 2014) no encontró asociación entre la vacunación y el autismo (ver [vacuna triple vírica](../../vacunas/vacuna-triple-virica/) y [mitos sobre las vacunas](../../vacunas/mitos-sobre-las-vacunas/)).
- **Rosiglitazona.** El metaanálisis de Nissen y Wolski (*NEJM*, 2007) sugirió un aumento del riesgo de infarto con este antidiabético (OR 1,43), lo que desencadenó revisiones regulatorias en Europa y Estados Unidos y mostró el valor de combinar ensayos para detectar efectos adversos.
- **Eficacia vacunal.** Las recomendaciones de la OMS y de las agencias nacionales se apoyan en revisiones sistemáticas de la [eficacia y efectividad vacunal](../../vacunas/eficacia-y-efectividad-vacunal/).

## Errores frecuentes

- **«Basura entra, basura sale»**: combinar estudios sesgados produce un resultado sesgado, pero con un intervalo estrecho que aparenta precisión.
- **Mezclar manzanas y naranjas**: combinar poblaciones, intervenciones o desenlaces muy distintos.
- **Doble recuento** de los mismos pacientes publicados en varios artículos.
- **Metaanálisis de observacionales tratados como si fueran ensayos**: la confusión no desaparece al sumar estudios; solo se vuelve más precisa.
- **Revisiones redundantes**: hay temas con decenas de metaanálisis casi idénticos, a menudo con conflictos de interés.

Variantes modernas: **metaanálisis en red** (compara varios tratamientos a la vez, incluso sin ensayos directos), **metaanálisis con datos individuales**, **revisiones paraguas** (revisión de revisiones), **revisiones rápidas** y **revisiones vivas**, que se actualizan de forma continua, como las que se hicieron durante la COVID-19.

## Preguntas de examen típicas

**1. ¿Qué indica una I² del 85 % en un metaanálisis?** Heterogeneidad considerable: la mayor parte de la variabilidad entre estudios no se explica por el azar. Hay que investigar sus causas y desconfiar del efecto combinado.

**2. ¿Qué gráfico se usa para explorar el sesgo de publicación?** El gráfico en embudo (*funnel plot*); la asimetría sugiere que faltan estudios pequeños con resultados negativos.

**3. ¿Qué guía orienta la publicación de una revisión sistemática?** PRISMA 2020, con 27 ítems y un diagrama de flujo de la selección de estudios.

## Fuentes

1. Higgins JPT, Thomas J, Chandler J, et al., eds. [*Cochrane Handbook for Systematic Reviews of Interventions*, versión 6.5](https://www.cochrane.org/authors/handbooks-and-manuals/handbook/current). Cochrane; 2024.
2. Page MJ, McKenzie JE, Bossuyt PM, et al. The PRISMA 2020 statement: an updated guideline for reporting systematic reviews. *BMJ*. 2021;372:n71.
3. Guyatt G, et al. Core GRADE 1: overview of the Core GRADE approach. *BMJ*. 2025. [doi:10.1136/bmj-2024-081903](https://doi.org/10.1136/bmj-2024-081903).
4. Celentano DD, Szklo M, Farag YMK. *Gordis Epidemiology*. 7.ª ed. Filadelfia: Elsevier; 2024.
5. Lau J, Antman EM, Jimenez-Silva J, et al. Cumulative meta-analysis of therapeutic trials for myocardial infarction. *N Engl J Med*. 1992;327(4):248-254.
6. Taylor LE, Swerdfeger AL, Eslick GD. Vaccines are not associated with autism: an evidence-based meta-analysis of case-control and cohort studies. *Vaccine*. 2014;32(29):3623-3629.
7. Nissen SE, Wolski K. Effect of rosiglitazone on the risk of myocardial infarction and death from cardiovascular causes. *N Engl J Med*. 2007;356(24):2457-2471.
8. Shea BJ, Reeves BC, Wells G, et al. AMSTAR 2: a critical appraisal tool for systematic reviews that include randomised or non-randomised studies of healthcare interventions, or both. *BMJ*. 2017;358:j4008.
