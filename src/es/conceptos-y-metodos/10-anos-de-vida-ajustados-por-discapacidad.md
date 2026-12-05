---
title: Años de vida ajustados por discapacidad (AVAD)
desc: El AVAD suma en una sola cifra los años de vida perdidos por muerte prematura y los años vividos con mala salud. Fórmulas (AVAD = AVP + AVD), ejemplo resuelto, qué dice el estudio GBD 2023, diferencias con los AVAC y críticas.
img: concep-anos-de-vida-ajustados-por-
img_alt: Mapa mundial de las principales causas de AVAD por país
img_pie: Los AVAD miden en años la salud que una población pierde por enfermedad, lesión o muerte prematura.
health: si
grupo: Medir la enfermedad
rel: guias-y-recursos/carga-mundial-de-enfermedad, conceptos-y-metodos/esperanza-de-vida, conceptos-y-metodos/incidencia-y-prevalencia, conceptos-y-metodos/riesgo-atribuible-y-fraccion-atribuible, prevencion-y-salud-publica/salud-global
---
**En resumen**

- **Qué mide:** La **carga de enfermedad**: cuántos años de vida sana pierde una población por muerte prematura y por vivir con enfermedad o discapacidad. Un AVAD es **un año de vida sana perdido**.
- **Cómo se calcula:** **AVAD = AVP + AVD**. Los AVP (años de vida perdidos) = muertes × esperanza de vida estándar a la edad de la muerte; los AVD (años vividos con discapacidad) = casos prevalentes × peso de discapacidad.
- **Cómo se interpreta:** Permite comparar enfermedades que matan (infarto, accidentes) con otras que apenas matan pero discapacitan mucho (depresión, dolor lumbar) y priorizar recursos.
- **Errores frecuentes:** Leerlo como una medida exacta (es una estimación con mucha incertidumbre), confundirlo con los AVAC de la evaluación económica o comparar cifras absolutas de países con distinta población y edad.

## Qué es

Durante siglos la salud de las poblaciones se midió casi solo con la **mortalidad**. Pero la mortalidad no ve la [depresión](../../enfermedades/depresion-y-salud-mental/), la artrosis, el dolor lumbar, la sordera o la migraña, que matan poco y quitan mucha calidad de vida. Tampoco distingue entre morir a los 30 o a los 90 años.

El **año de vida ajustado por discapacidad** (**AVAD**; en inglés *disability-adjusted life year*, **DALY**) resuelve las dos cosas: suma en la misma unidad, **años de vida sana perdidos**, la muerte prematura y la mala salud. Lo desarrollaron Christopher Murray y Alan Lopez para el primer estudio de **Carga Mundial de Enfermedad** (*Global Burden of Disease*, GBD), encargado por el Banco Mundial y publicado en su *Informe sobre el Desarrollo Mundial 1993: Invertir en salud*. Hoy lo calcula el estudio GBD, coordinado por el Institute for Health Metrics and Evaluation (IHME) de la Universidad de Washington (ver [carga mundial de enfermedad](../../guias-y-recursos/carga-mundial-de-enfermedad/)), y la OMS en sus Estimaciones Sanitarias Mundiales.

## Las fórmulas

**AVAD = AVP + AVD**

| Componente | Fórmula (texto plano) | Qué recoge |
|---|---|---|
| **AVP** (años de vida perdidos, *YLL*) | número de muertes × esperanza de vida estándar restante a la edad de cada muerte | La muerte prematura |
| **AVD** (años vividos con discapacidad, *YLD*) | casos prevalentes × peso de discapacidad (× tiempo, normalmente 1 año) | La mala salud no mortal |
| **Peso de discapacidad** | Valor entre 0 (salud plena) y 1 (equivalente a la muerte) | La gravedad de cada estado de salud |

Detalles importantes:

- La **esperanza de vida estándar** no es la del país, sino una **tabla de vida de referencia** común, construida con las tasas de mortalidad más bajas observadas en el mundo. Así, una muerte a la misma edad «pesa» lo mismo en Noruega que en Chad.
- Los **pesos de discapacidad** del GBD se obtienen de grandes encuestas poblacionales en varios países, en las que se pide comparar descripciones de estados de salud (Salomon y cols., 2015). Por ejemplo, una depresión grave tiene un peso mucho mayor que una anemia leve.
- Desde el GBD 2010 los AVD se calculan con la **prevalencia** (no con la incidencia) y se eliminaron la **ponderación por edad** (que valoraba más los años de la edad adulta joven) y el **descuento** del 3 % anual que usaban las primeras versiones.
- Cuando una persona tiene varias enfermedades a la vez, el GBD corrige por **comorbilidad** para no sumar más de una discapacidad total.

## Ejemplo resuelto paso a paso (ejemplo inventado)

En una comarca, durante un año:

- **Lesiones por tráfico:** 10 personas mueren a una edad media de 30 años. Supongamos que la esperanza de vida estándar a los 30 años es de 58 años más. Además, 40 personas viven con secuelas de lesiones medulares, con un peso de discapacidad de 0,3 (valor inventado para el ejemplo).
- **Depresión:** 2.000 personas viven con depresión moderada, peso de discapacidad 0,4 (valor inventado); nadie muere por ella en el año.

**Lesiones por tráfico**

- AVP = 10 × 58 = **580**
- AVD = 40 × 0,3 = **12**
- AVAD = 580 + 12 = **592**

**Depresión**

- AVP = **0**
- AVD = 2.000 × 0,4 = **800**
- AVAD = **800**

Interpretación del ejemplo: aunque la depresión no causa muertes en este año, en esta comarca produce **más carga de enfermedad** que las [lesiones por tráfico](../../enfermedades/lesiones-por-trafico/). Si solo se miraran las muertes, la depresión sería invisible. Para comparar con otra comarca habría que expresarlo como **tasa por 100.000 habitantes** y, si las edades difieren, [estandarizada por edad](../estandarizacion-de-tasas/).

## Qué dice el estudio GBD 2023

El **GBD 2023**, publicado en *The Lancet* en octubre de 2025, estima 375 enfermedades y lesiones y 88 factores de riesgo en 204 países y territorios. Algunas cifras clave:

| Indicador | Valor |
|---|---|
| AVAD totales en el mundo, 2010 | 2.640 millones |
| AVAD totales en el mundo, 2023 | **2.800 millones** |
| Cambio de la tasa de AVAD estandarizada por edad, 2010-2023 | **−12,6 %** |
| AVAD por enfermedades no transmisibles, 2010 → 2023 | 1.450 → **1.800 millones** |
| AVAD atribuibles a los 88 factores de riesgo, 2023 | Casi **50 %** (1.270 millones) |

La lectura correcta: hay **más carga total** porque la población crece y envejece, pero **el riesgo a cada edad baja**. La carga se desplaza de las infecciones y los trastornos maternos y neonatales a las enfermedades crónicas, en plena [transición epidemiológica](../transicion-epidemiologica-y-demografica/). El propio estudio advierte de que los recortes de la ayuda internacional al desarrollo sanitario pueden revertir parte de los avances.

En el GBD 2021 (*Lancet*, 2024), las cuatro primeras causas de AVAD del mundo en 2021 fueron la [COVID-19](../../enfermedades/covid-19/) (212 millones), la cardiopatía isquémica (188 millones), los trastornos neonatales (186 millones) y el ictus (160 millones). En los países ricos, como España, pesan mucho los trastornos musculoesqueléticos, los mentales, el [cáncer](../../enfermedades/cancer/), la [enfermedad cardiovascular](../../enfermedades/enfermedad-cardiovascular/), la [diabetes](../../enfermedades/diabetes-tipo-2/) y la [demencia](../../enfermedades/demencia/). La herramienta en línea GBD Compare del IHME permite consultar las cifras de cada país, y la OMS publica las suyas en sus Estimaciones Sanitarias Mundiales.

### Carga atribuible a factores de riesgo

Combinando los AVAD con la [fracción atribuible](../riesgo-atribuible-y-fraccion-atribuible/) de cada exposición, el GBD estima cuánta carga se evitaría si el factor de riesgo desapareciera. Así se ordenan en importancia la tensión arterial alta, el [tabaco](../../enfermedades/tabaquismo/), la [contaminación del aire](../../enfermedades/contaminacion-del-aire/), la glucemia alta, la [obesidad](../../enfermedades/obesidad/) o el [alcohol](../../enfermedades/alcohol/). Es la base de muchas decisiones de [salud global](../../prevencion-y-salud-publica/salud-global/).

## AVAD, AVAC y esperanza de vida en salud

| Medida | Qué cuenta | Para qué se usa |
|---|---|---|
| **AVAD** (DALY) | Años de vida **sana perdidos** (más es peor) | Carga de enfermedad en poblaciones; prioridades de salud pública |
| **AVAC** (QALY, año de vida ajustado por calidad) | Años de vida **ganados** ponderados por calidad (más es mejor) | Evaluación económica de intervenciones (coste por AVAC, por ejemplo en NICE) |
| **AVP** solos | Años perdidos por muerte prematura | Cuando solo hay datos de mortalidad |
| **Esperanza de vida en salud** (HALE, EVBS) | Años que se espera vivir con buena salud | Comparar países; complementa a la [esperanza de vida](../esperanza-de-vida/) |

AVAD y AVAC son primos, pero no intercambiables: los pesos del AVAC proceden de otras escalas (EQ-5D, por ejemplo) y se usan con fines distintos.

## Cómo se interpreta

| Resultado | Lectura |
|---|---|
| Una enfermedad con muchos AVP y pocos AVD | Mata a edades relativamente jóvenes (accidentes, infecciones infantiles, sobredosis) |
| Muchos AVD y pocos AVP | Discapacita sin matar (depresión, dolor lumbar, migraña, pérdida de audición) |
| AVAD totales que suben y tasa estandarizada que baja | Crecimiento y envejecimiento de la población, con menor riesgo a cada edad |
| Intervalo de incertidumbre amplio | Pocos datos directos: la cifra depende mucho de los modelos |

## Errores frecuentes y críticas

- **Tomarlo como una medida exacta.** Para muchos países y enfermedades no hay datos directos: el GBD modeliza, y sus cifras llevan **intervalos de incertidumbre** del 95 % que hay que citar.
- **Confundir AVAD con AVAC**, o con el coste económico de la enfermedad.
- **Comparar números absolutos** entre países de distinto tamaño y edad: hay que usar tasas estandarizadas.
- **Comparar ediciones distintas del GBD** sin más: cada ronda recalcula toda la serie histórica con nuevos datos y métodos. Hay que comparar dentro de una misma edición.
- **Crítica ética:** asignar a una discapacidad un peso cercano a la muerte puede leerse como que la vida de las personas con discapacidad vale menos. El GBD responde que el peso mide **pérdida de salud**, no el valor de la persona, pero el debate sigue abierto.
- **Crítica de equidad:** el AVAD suma años sin tener en cuenta quién los pierde; dos poblaciones con la misma carga pueden tener [desigualdades sociales](../../prevencion-y-salud-publica/desigualdades-sociales-en-salud/) muy distintas.

**Cuidado con la interpretación:** que una enfermedad tenga mucha carga no significa que haya que gastar más en ella; también cuenta si existen intervenciones eficaces y a qué coste.

## Preguntas de examen típicas

**1. ¿De qué dos componentes se compone el AVAD?**
De los años de vida perdidos por muerte prematura (AVP) y los años vividos con discapacidad (AVD).

**2. Una enfermedad causa 1.000 casos prevalentes con un peso de discapacidad de 0,2 y ninguna muerte. ¿Cuántos AVAD produce en un año?**
1.000 × 0,2 = 200 AVAD, todos AVD.

**3. ¿Por qué los AVAD totales mundiales aumentaron entre 2010 y 2023 mientras la tasa estandarizada bajó?**
Por el crecimiento y el envejecimiento de la población: hay más personas, y más personas mayores, aunque el riesgo a cada edad sea menor.

## Fuentes

1. GBD 2023 Disease and Injury and Risk Factor Collaborators. Burden of 375 diseases and injuries, risk-attributable burden of 88 risk factors, and healthy life expectancy in 204 countries and territories, 1990–2023. *Lancet*. 2025;406(10513).
2. GBD 2023 Causes of Death Collaborators. Global burden of 292 causes of death in 204 countries and territories, 1990–2023. *Lancet*. 2025;406(10513).
3. GBD 2021 Diseases and Injuries Collaborators. Global incidence, prevalence, years lived with disability (YLDs), disability-adjusted life-years (DALYs), and healthy life expectancy (HALE) for 371 diseases and injuries in 204 countries and territories and 811 subnational locations, 1990–2021. *Lancet*. 2024;403(10440):2133-2161.
4. Murray CJL, Lopez AD, eds. *The Global Burden of Disease*. Cambridge (MA): Harvard School of Public Health, Banco Mundial y OMS; 1996.
5. Banco Mundial. *World Development Report 1993: Investing in Health*. Nueva York: Oxford University Press; 1993.
6. Salomon JA, Haagsma JA, Davis A, et al. Disability weights for the Global Burden of Disease 2013 study. *Lancet Glob Health*. 2015;3(11):e712-e723.
7. Organización Mundial de la Salud. [World health statistics 2025: monitoring health for the SDGs](https://www.who.int/data/gho/publications/world-health-statistics). Ginebra: OMS; 2025.
8. Institute for Health Metrics and Evaluation. [GBD Compare](https://vizhub.healthdata.org/gbd-compare/). Seattle: IHME.
