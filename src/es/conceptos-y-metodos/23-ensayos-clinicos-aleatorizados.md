---
title: Ensayos clínicos aleatorizados
desc: El ensayo clínico aleatorizado reparte al azar a los participantes entre una intervención y un control para comparar sus resultados sin confusión. Es el patrón de referencia para saber si un tratamiento o una vacuna funcionan. Cómo se diseña, cómo se leen sus resultados y sus trampas.
img: concep-ensayos-clinicos-aleatoriza
img_alt: Participante de un ensayo clínico recibiendo una inyección
img_pie: En un ensayo aleatorizado, el azar decide quién recibe la intervención y quién el control.
health: si
grupo: Diseños de estudio
rel: conceptos-y-metodos/numero-necesario-a-tratar, conceptos-y-metodos/riesgo-relativo, conceptos-y-metodos/validez-interna-y-externa, guias-y-recursos/consort, personajes/james-lind, vacunas/eficacia-y-efectividad-vacunal
---
**En resumen**

- **Qué mide:** El **efecto de una intervención** (fármaco, vacuna, programa, cribado) comparando un grupo que la recibe con otro que recibe placebo, el tratamiento habitual o nada, después de **repartirlos al azar**.
- **Cómo se calcula:** Con el riesgo de cada grupo: riesgo relativo (RR), reducción relativa (RRR), reducción absoluta (RAR) y número necesario a tratar (NNT = 1/RAR); en estudios con tiempo hasta el evento, el hazard ratio (HR).
- **Cómo se interpreta:** Si la aleatorización, el ocultamiento de la asignación y el seguimiento son correctos, la diferencia entre grupos se debe a la intervención o al azar, y el azar lo cuantifica el intervalo de confianza.
- **Errores frecuentes:** Dar solo la reducción relativa; analizar «por protocolo» en vez de por intención de tratar; fiarse de subgrupos y de variables subrogadas; extrapolar a poblaciones que no se estudiaron.

## Qué es un ensayo clínico aleatorizado

Un **ensayo clínico aleatorizado (ECA)** es un estudio **experimental**: el investigador **asigna** la exposición, y lo hace **al azar**. Los participantes se reparten entre un grupo de **intervención** y un grupo **control**, se siguen durante un tiempo y se compara la frecuencia de un desenlace definido de antemano.

La gran ventaja del azar es que reparte **por igual entre los grupos todos los factores pronósticos**, tanto los que conocemos (edad, sexo, gravedad) como los que **no conocemos ni podemos medir**. Ningún ajuste estadístico de un [estudio de cohortes](../estudios-de-cohortes/) logra eso. Por eso el ECA es el diseño con mayor **validez interna** para responder a la pregunta «¿funciona esto?» y ocupa un lugar alto en la [pirámide de la evidencia](../piramide-de-la-evidencia-y-grade/).

## Un poco de historia

- **James Lind (1747)** comparó seis tratamientos en doce marineros con escorbuto a bordo del *Salisbury*; los dos que recibieron naranjas y limones mejoraron rápidamente. Fue un ensayo controlado, aunque no aleatorizado (ver [James Lind](../../personajes/james-lind/)).
- **Estreptomicina y tuberculosis (Medical Research Council, 1948).** Se considera el primer ECA moderno, con asignación mediante números aleatorios en sobres cerrados, diseñado por Austin Bradford Hill (ver [Richard Doll y Austin Bradford Hill](../../personajes/richard-doll-y-austin-bradford-hill/)). La mortalidad a los seis meses fue del 7 % con estreptomicina frente al 27 % en el grupo control.
- **Vacuna de Salk (1954).** El ensayo de campo de la vacuna inactivada de la polio implicó a más de 1,8 millones de niños, con una parte controlada con placebo y doble ciego (ver [la polio en el siglo XX](../../brotes-y-pandemias/polio-en-el-siglo-xx/)).
- **RECOVERY (2020-).** Ensayo de plataforma británico que, en plena [pandemia de COVID-19](../../brotes-y-pandemias/pandemia-de-covid-19/), demostró en pocos meses que la dexametasona reducía la mortalidad a 28 días en pacientes hospitalizados que necesitaban oxígeno (22,9 % frente a 25,7 % en el conjunto; RR 0,83), y que la hidroxicloroquina no servía.

## Elementos clave del diseño

| Elemento | Qué es | Qué protege |
|---|---|---|
| **Pregunta PICO** | Población, Intervención, Comparador, desenlace (*Outcome*) | La claridad y la aplicabilidad |
| **Aleatorización** | Asignación por un proceso al azar (simple, por bloques, estratificada) | Frente a la confusión |
| **Ocultamiento de la asignación** | Quien recluta no puede saber ni prever a qué grupo irá el siguiente paciente | Frente al sesgo de selección |
| **Enmascaramiento (ciego)** | Participantes, clínicos y evaluadores no saben qué recibe cada uno | Frente a sesgos de realización y de detección |
| **Desenlace principal predefinido** | Registrado en el protocolo antes de empezar | Frente a la publicación selectiva de resultados |
| **Seguimiento completo** | Pocas pérdidas y similares en ambos grupos | Frente al sesgo de desgaste |
| **Análisis por intención de tratar** | Cada participante se analiza en el grupo al que fue asignado | Conserva los beneficios de la aleatorización |

**Importante**: aleatorizar no es lo mismo que ocultar la asignación. Si la lista de aleatorización está a la vista, el investigador puede, consciente o inconscientemente, decidir a quién incluir; los ensayos con mal ocultamiento tienden a exagerar el efecto.

### Tipos de ensayo

- **Paralelo**: cada grupo recibe una sola intervención (el más frecuente).
- **Cruzado**: cada participante recibe ambas intervenciones en orden aleatorio, con un periodo de lavado; útil en enfermedades crónicas estables.
- **Factorial**: prueba dos intervenciones a la vez (A, B, A+B, ninguna).
- **Por conglomerados (*cluster*)**: se aleatorizan centros de salud, colegios o pueblos; típico de las intervenciones comunitarias y de [vacunas](../../vacunas/eficacia-y-efectividad-vacunal/) cuando interesa el efecto indirecto.
- **De no inferioridad**: busca demostrar que un tratamiento nuevo (más barato o cómodo) no es peor que el estándar más allá de un margen fijado.
- **Pragmático frente a explicativo**: el pragmático evalúa la intervención en condiciones reales (efectividad); el explicativo, en condiciones ideales (eficacia).
- **Adaptativo y de plataforma**: permiten añadir o retirar brazos según resultados intermedios, como RECOVERY.

### Fases de un medicamento

| Fase | Participantes | Objetivo principal |
|---|---|---|
| I | Decenas, a menudo voluntarios sanos | Seguridad, dosis, farmacocinética |
| II | Cientos de pacientes | Actividad, dosis óptima, seguridad |
| III | Cientos a decenas de miles | Eficacia y seguridad frente a control; base de la autorización |
| IV | Población general tras la comercialización | Efectos raros, efectividad real, farmacovigilancia |

En la Unión Europea, el Reglamento (UE) 536/2014 obliga desde el 31 de enero de 2025 a que todos los ensayos con medicamentos se gestionen a través del portal único CTIS de la EMA; en España los evalúan la AEMPS y un comité de ética de la investigación con medicamentos.

## Cómo se calculan los resultados

Con los riesgos de cada grupo (Rc en el control y Ri en la intervención):

- `RR = Ri / Rc`
- `RRR = 1 − RR = (Rc − Ri) / Rc`
- `RAR = Rc − Ri`
- `NNT = 1 / RAR`

### Ejemplo resuelto (ejemplo, datos inventados)

Un ensayo aleatoriza a 4.000 personas mayores con riesgo de caídas: 2.000 a un programa de ejercicio y 2.000 a la atención habitual. Al año sufren una fractura 150 del grupo de ejercicio y 200 del grupo control.

1. Ri = 150 / 2.000 = 0,075 (7,5 %).
2. Rc = 200 / 2.000 = 0,10 (10 %).
3. RR = 0,075 / 0,10 = **0,75**.
4. RRR = 1 − 0,75 = **25 %**.
5. RAR = 0,10 − 0,075 = 0,025 = **2,5 puntos porcentuales**.
6. NNT = 1 / 0,025 = **40**: hay que incluir a 40 personas en el programa durante un año para evitar una fractura.
7. Intervalo de confianza del 95 % de la RAR: error estándar = √[(0,075 × 0,925 / 2.000) + (0,10 × 0,90 / 2.000)] = √0,0000797 ≈ 0,0089; IC 95 % = 0,025 ± 1,96 × 0,0089 = **0,8 a 4,2 puntos**. El NNT, por tanto, oscila entre unos 24 y unos 130.

El mismo resultado puede venderse como «reduce las fracturas un 25 %» o como «evita una fractura por cada 40 personas tratadas». Ambos son ciertos, pero **solo el segundo informa del beneficio real**. Más en [riesgo relativo](../riesgo-relativo/), [número necesario a tratar](../numero-necesario-a-tratar/) y la [calculadora de NNT](../../calculadoras/calculadora-de-nnt/). Para planificar cuántos participantes hacen falta, ver la [calculadora de tamaño muestral](../../calculadoras/calculadora-de-tamano-muestral/).

## Cómo se interpreta

| Resultado | Lectura |
|---|---|
| RR < 1 con IC 95 % que no incluye el 1 | La intervención reduce el desenlace; el azar es una explicación poco probable |
| IC 95 % que incluye el 1 | Compatible con beneficio, con ausencia de efecto y a veces con perjuicio; **no demuestra que «no funcione»** |
| Beneficio en un desenlace subrogado (colesterol, carga viral) | No garantiza beneficio en desenlaces que importan (infartos, muertes) |
| Efecto solo en un subgrupo | Sospechoso si no estaba previsto; requiere confirmación |
| Ensayo detenido precozmente por beneficio | Tiende a sobrestimar el efecto |

La interpretación del intervalo se detalla en [intervalos de confianza y valor p](../intervalos-de-confianza-y-valor-p/).

## Límites del ensayo clínico

- **Validez externa limitada.** Los participantes suelen ser más jóvenes, con menos enfermedades y más cumplidores que los pacientes reales; las mujeres, las personas mayores y las minorías han estado históricamente infrarrepresentadas (ver [validez interna y externa](../validez-interna-y-externa/)).
- **Tamaño y duración.** Detectan bien efectos frecuentes y a corto plazo, pero no efectos adversos raros o tardíos: para eso está la farmacovigilancia (fase IV).
- **Ética.** Solo es ético aleatorizar si existe **incertidumbre genuina** (equipoise) sobre qué opción es mejor. No se puede aleatorizar a fumar o a la pobreza: muchas preguntas de salud pública solo se responden con estudios observacionales. La Declaración de Helsinki, revisada por la Asociación Médica Mundial en octubre de 2024, fija los principios.
- **Financiación y publicación.** Los ensayos con resultados negativos se publican menos; por eso es obligatorio registrarlos antes de empezar.

## Errores frecuentes, también en prensa

- **Solo el relativo**: «reduce el riesgo un 50 %» puede ser pasar de 2 a 1 por 1.000.
- **Análisis por protocolo** presentado como principal: excluir a quienes abandonaron rompe la aleatorización y suele inflar el beneficio.
- **«No significativo» = «no funciona»**: un ensayo pequeño puede no tener potencia para detectar un efecto real.
- **Confundir eficacia con efectividad**: lo que funciona en un ensayo puede funcionar menos en la práctica, por adherencia o por diferencias en la población.
- **Grupo control inadecuado**: comparar con placebo cuando existe un tratamiento eficaz, o con una dosis baja del comparador.

La guía para publicar y leer críticamente un ECA es [CONSORT](../../guias-y-recursos/consort/), actualizada en abril de 2025 (CONSORT 2025, con 30 ítems y una nueva sección de ciencia abierta). Los ensayos individuales se combinan en [revisiones sistemáticas y metaanálisis](../revisiones-sistematicas-y-metaanalisis/), y su riesgo de sesgo se valora con la herramienta RoB 2 de Cochrane (ver [sesgos en epidemiología](../sesgos-en-epidemiologia/)).

## Preguntas de examen típicas

**1. ¿Qué ventaja principal aporta la aleatorización?** Distribuye por igual entre los grupos los factores de confusión, tanto conocidos como desconocidos, de modo que las diferencias se puedan atribuir a la intervención o al azar.

**2. En un ensayo, la mortalidad es del 4 % con el tratamiento y del 6 % con placebo. ¿Cuánto vale el NNT?** RAR = 0,06 − 0,04 = 0,02; NNT = 1 / 0,02 = 50.

**3. ¿Qué es el análisis por intención de tratar?** Analizar a cada participante en el grupo al que fue asignado, lo haya recibido o no; preserva la comparabilidad creada por el azar y refleja el efecto de ofrecer la intervención.

## Fuentes

1. Hopewell S, Chan AW, Collins GS, et al. CONSORT 2025 statement: updated guideline for reporting randomised trials. *BMJ*. 2025;389:e081123.
2. Celentano DD, Szklo M, Farag YMK. *Gordis Epidemiology*. 7.ª ed. Filadelfia: Elsevier; 2024.
3. Asociación Médica Mundial. Declaración de Helsinki: principios éticos para la investigación médica con participantes humanos. Revisión de octubre de 2024.
4. Reglamento (UE) n.º 536/2014 del Parlamento Europeo y del Consejo, de 16 de abril de 2014, sobre los ensayos clínicos de medicamentos de uso humano. *Diario Oficial de la Unión Europea*. 2014;L158:1-76.
5. Medical Research Council. Streptomycin treatment of pulmonary tuberculosis. *Br Med J*. 1948;2(4582):769-782.
6. RECOVERY Collaborative Group; Horby P, Lim WS, Emberson JR, et al. Dexamethasone in hospitalized patients with Covid-19. *N Engl J Med*. 2021;384(8):693-704.
7. Sterne JAC, Savović J, Page MJ, et al. RoB 2: a revised tool for assessing risk of bias in randomised trials. *BMJ*. 2019;366:l4898.
8. Higgins JPT, Thomas J, Chandler J, et al., eds. [*Cochrane Handbook for Systematic Reviews of Interventions*, versión 6.5](https://www.cochrane.org/authors/handbooks-and-manuals/handbook/current). Cochrane; 2024.
