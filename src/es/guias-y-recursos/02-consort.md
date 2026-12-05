---
title: CONSORT
desc: CONSORT es la guía para publicar ensayos clínicos aleatorizados. La edición vigente, CONSORT 2025, tiene 30 ítems y una nueva sección de ciencia abierta. Qué contiene, qué cambió respecto a 2010, extensiones, diagrama de flujo y errores frecuentes.
img: guias--consort
img_alt: Esquema de datos de ensayos clínicos de ClinicalTrials.gov
img_pie: El diagrama de flujo muestra cuántas personas entraron en cada brazo del ensayo y cuántas llegaron al final.
health: si
grupo: Guías de comunicación científica
rel: conceptos-y-metodos/ensayos-clinicos-aleatorizados, conceptos-y-metodos/numero-necesario-a-tratar, conceptos-y-metodos/intervalos-de-confianza-y-valor-p, conceptos-y-metodos/sesgos-en-epidemiologia, guias-y-recursos/prisma
---
**En resumen**

- **Qué es:** La guía internacional que indica qué debe contar el artículo que publica un **[ensayo clínico aleatorizado](../../conceptos-y-metodos/ensayos-clinicos-aleatorizados/)**: una lista de comprobación y un **diagrama de flujo** de participantes.
- **Quién la publica:** El grupo CONSORT (*Consolidated Standards of Reporting Trials*), vinculado al Centro de Estadística en Medicina de la Universidad de Oxford y a la red EQUATOR.
- **Edición vigente:** **CONSORT 2025**, publicada el 14 de abril de 2025 a la vez en *BMJ*, *JAMA*, *The Lancet*, *Nature Medicine* y *PLOS Medicine*. Tiene **30 ítems** y sustituye a CONSORT 2010 (25 ítems).
- **Novedad principal:** Una sección de **ciencia abierta** (registro, protocolo, plan de análisis, intercambio de datos, financiación y conflictos de intereses), más detalle sobre **daños** y la **participación de pacientes y público**.

## Qué es CONSORT

El ensayo aleatorizado es el diseño que mejor controla la [confusión](../../conceptos-y-metodos/confusion-y-modificacion-del-efecto/): al repartir a los participantes al azar, los grupos se parecen en todo salvo en la intervención. Pero solo si la aleatorización está bien hecha y bien **ocultada**, si las pérdidas no son distintas entre grupos y si se analiza lo que se planeó. Si el artículo no lo cuenta, el lector no puede saberlo, y los estudios metodológicos de los años noventa mostraron que los ensayos con ocultación de la asignación poco clara exageraban el efecto de los tratamientos.

De ahí nació la primera declaración **CONSORT en 1996** (*JAMA*), revisada en **2001** y en **2010**. La de 2010, con 25 ítems, fue durante quince años la referencia y la adoptaron cientos de revistas. En 2025 se publicó una actualización completa, coordinada con la de su guía hermana para protocolos, **SPIRIT 2025**.

## Qué contiene CONSORT 2025

La lista tiene **30 ítems** agrupados por apartados del artículo. La tabla resume su contenido; la numeración exacta y el texto completo están en la lista oficial.

| Apartado | Qué hay que contar |
|---|---|
| Título y resumen | Que es un ensayo aleatorizado; resumen estructurado con diseño, métodos, resultados y conclusiones |
| **Ciencia abierta** (nuevo) | Registro del ensayo (nombre y número); dónde consultar el protocolo y el plan de análisis estadístico; política de intercambio de datos y código; financiación y conflictos de intereses |
| Introducción | Antecedentes y justificación; objetivos específicos |
| Métodos: diseño | Participación de pacientes y público (nuevo); tipo de ensayo (paralelo, factorial, por conglomerados…) y razón de asignación; cambios importantes tras el inicio, con sus motivos |
| Métodos: participantes e intervenciones | Contexto y lugares; criterios de elegibilidad de participantes y, si procede, de centros y profesionales; intervenciones con detalle suficiente para reproducirlas |
| Métodos: resultados | Variables de resultado primarias y secundarias definidas de antemano, cómo y cuándo se midieron; cómo se recogieron los **daños** |
| Métodos: tamaño y aleatorización | Cálculo del tamaño muestral; generación de la secuencia; mecanismo de **ocultación de la asignación**; quién generó, reclutó y asignó |
| Métodos: enmascaramiento y análisis | Quién estaba cegado (participantes, profesionales, evaluadores) y cómo; métodos estadísticos, incluido el manejo de los datos faltantes y los análisis adicionales |
| Resultados | Diagrama de flujo con números en cada fase y pérdidas con sus motivos; fechas de reclutamiento y seguimiento; cómo se aplicaron realmente las intervenciones; características basales; número analizado en cada grupo; efecto con su precisión (IC 95 %), en términos **absolutos y relativos** para variables binarias; daños en cada grupo; análisis secundarios |
| Discusión | Interpretación coherente con los resultados, balanceando beneficios y daños; limitaciones; generalizabilidad |

Respecto a CONSORT 2010, los autores **añadieron siete ítems, revisaron tres y eliminaron uno**, e integraron elementos de extensiones clave (daños, resultados, descripción de intervenciones con TIDieR). Publicaron además una **versión ampliada** de la lista con viñetas para cada ítem y un documento de explicación y elaboración con ejemplos.

### El diagrama de flujo

Es la parte más reconocible de CONSORT. Recorre cuatro fases: **reclutamiento** (evaluados para elegibilidad, excluidos y por qué), **asignación** (cuántos a cada grupo y cuántos recibieron la intervención asignada), **seguimiento** (pérdidas e interrupciones con motivos) y **análisis** (cuántos se analizaron y cuántos se excluyeron del análisis). Permite ver de un vistazo si hubo pérdidas desiguales, una fuente clásica de [sesgo de desgaste](../../conceptos-y-metodos/sesgos-en-epidemiologia/).

## Por qué importa: ejemplo

*Ejemplo inventado.* Un ensayo informa de que un fármaco «reduce un 33 % los infartos». Con CONSORT, el artículo debe dar las cifras absolutas: 3 % de infartos en el grupo control frente a 2 % en el grupo tratado durante 5 años. La reducción absoluta es del 1 % y el **[NNT](../../conceptos-y-metodos/numero-necesario-a-tratar/)** es 1 / 0,01 = **100**: hay que tratar a 100 personas cinco años para evitar un infarto. Junto con el [intervalo de confianza](../../conceptos-y-metodos/intervalos-de-confianza-y-valor-p/) y los daños en cada grupo, el lector ya puede decidir si merece la pena. Puedes repetir el cálculo con la [calculadora de NNT](../../calculadoras/calculadora-de-nnt/).

## Extensiones

| Extensión | Para qué |
|---|---|
| Ensayos por conglomerados (2012) | Cuando se aleatorizan grupos (centros de salud, colegios) y no individuos |
| No inferioridad y equivalencia (2012) | Cuando se quiere demostrar que algo no es peor |
| Ensayos pragmáticos (2008) | Ensayos en condiciones de práctica real |
| Intervenciones no farmacológicas (2017) | Cirugía, rehabilitación, educación |
| CONSORT-Harms (2022) | Comunicación de efectos adversos (integrada en parte en 2025) |
| CONSORT-Outcomes (2022) | Definición y comunicación de variables de resultado |
| CONSORT-AI (2020) | Intervenciones con inteligencia artificial |
| Ensayos piloto y de viabilidad (2016) | Estudios previos a un ensayo definitivo |

Las extensiones se irán adaptando a la estructura de 2025. Para el **protocolo** de un ensayo se usa **SPIRIT 2025**; para la descripción de intervenciones, **TIDieR**.

## Cómo usarla

- **Antes de empezar**: registra el ensayo en un registro público (ClinicalTrials.gov, Registro Español de Estudios Clínicos, ISRCTN, plataforma ICTRP de la OMS) y redacta el protocolo con SPIRIT.
- **Al escribir**: rellena la lista indicando la página de cada ítem y adjúntala. La mayoría de las grandes revistas la exigen.
- **Al leer**: comprueba primero la ocultación de la asignación, el enmascaramiento, las pérdidas y si el resultado primario publicado es el registrado. Para valorar el riesgo de sesgo se usa la herramienta **RoB 2** de Cochrane.
- **En revisiones sistemáticas**: la calidad de la información de los ensayos condiciona lo que puede hacer una [revisión sistemática](../../conceptos-y-metodos/revisiones-sistematicas-y-metaanalisis/) (ver [PRISMA](../prisma/)).

## Errores frecuentes

- **Cambiar el resultado primario** respecto al registrado sin decirlo (*outcome switching*).
- **Dar solo la reducción relativa** del riesgo. Un riesgo relativo sin el absoluto no informa.
- **Confundir aleatorización con ocultación**: una secuencia aleatoria que el reclutador puede prever no protege del sesgo de selección.
- **Llamar «por intención de tratar»** a un análisis que excluye participantes.
- **Dar un valor p de comparación de las características basales**: si la aleatorización es correcta, las diferencias son por azar por definición.
- **Callar los daños** o resumirlos como «bien tolerado».
- **Usar CONSORT para un estudio observacional** (para eso está [STROBE](../strobe/)).

## Enlaces oficiales

- CONSORT 2025 y SPIRIT 2025, listas y documentos: consort-spirit.org
- Red EQUATOR: [equator-network.org](https://www.equator-network.org/reporting-guidelines/consort/)

## Fuentes

1. Hopewell S, Chan AW, Collins GS, Hróbjartsson A, Moher D, Schulz KF, et al. CONSORT 2025 statement: updated guideline for reporting randomised trials. *BMJ*. 2025;389:e081123. [doi:10.1136/bmj-2024-081123](https://doi.org/10.1136/bmj-2024-081123). Publicada simultáneamente en *JAMA*, *Lancet*, *Nat Med* y *PLOS Med*.
2. Hopewell S, et al. CONSORT 2025 explanation and elaboration: updated guideline for reporting randomised trials. *BMJ*. 2025.
3. Chan AW, et al. SPIRIT 2025 statement: updated guideline for protocols of randomised trials. *BMJ*. 2025.
4. Schulz KF, Altman DG, Moher D; CONSORT Group. CONSORT 2010 statement: updated guidelines for reporting parallel group randomised trials. *BMJ*. 2010;340:c332.
5. Begg C, Cho M, Eastwood S, et al. Improving the quality of reporting of randomized controlled trials. The CONSORT statement. *JAMA*. 1996;276:637-9.
6. Campbell MK, Piaggio G, Elbourne DR, Altman DG. CONSORT 2010 statement: extension to cluster randomised trials. *BMJ*. 2012;345:e5661.
7. EQUATOR Network. [CONSORT](https://www.equator-network.org/reporting-guidelines/consort/). Consultado en noviembre de 2026.

*Fuentes revisadas y actualizadas en diciembre de 2026.*
