---
title: Carga mundial de enfermedad (GBD)
desc: El estudio Global Burden of Disease del IHME: qué mide (muertes, AVAD, AVP, AVD, factores de riesgo), cómo se hace, qué dicen las ediciones GBD 2021 y GBD 2023 publicadas en The Lancet, cómo consultar sus datos con GBD Compare y qué críticas y límites conviene conocer.
img: guias--carga-mundial-de-enfermedad
img_alt: Mapa mundial de la carga de enfermedad por cáncer, 2019
img_pie: El estudio GBD estima cuánta salud se pierde por cada enfermedad y factor de riesgo en todo el mundo.
health: si
grupo: Organismos y datos
rel: conceptos-y-metodos/anos-de-vida-ajustados-por-discapacidad, conceptos-y-metodos/transicion-epidemiologica-y-demografica, conceptos-y-metodos/riesgo-atribuible-y-fraccion-atribuible, prevencion-y-salud-publica/salud-global, guias-y-recursos/fuentes-de-datos-abiertos-de-salud
---
**En resumen**

- **Qué es:** El **Global Burden of Disease** (GBD) es el mayor esfuerzo sistemático para estimar cuánta salud se pierde en el mundo por cada enfermedad, lesión y factor de riesgo, por país, edad, sexo y año desde 1990. Lo coordina el **Institute for Health Metrics and Evaluation** (IHME) de la Universidad de Washington, en Seattle, con una red de miles de colaboradores.
- **Edición vigente:** **GBD 2023**, publicada en *The Lancet* en octubre de 2025: **375 enfermedades y lesiones, 88 factores de riesgo, 204 países y territorios** y 660 localizaciones subnacionales, de 1990 a 2023.
- **Qué mide:** Muertes, esperanza de vida, años de vida perdidos (AVP), años vividos con discapacidad (AVD) y su suma, los **años de vida ajustados por discapacidad (AVAD)**, además de la carga atribuible a cada factor de riesgo.
- **Límites:** Son **estimaciones modelizadas**, con intervalos de incertidumbre, que en países con pocos datos dependen mucho de los supuestos; pueden diferir de las cifras de la OMS o de las nacionales.

## Qué es y de dónde viene

El GBD nació a comienzos de los años noventa, cuando el Banco Mundial encargó a **Christopher Murray** y **Alan Lopez** cuantificar el peso de las enfermedades para su *Informe sobre el desarrollo mundial 1993: invertir en salud*. Para comparar en una sola escala una muerte infantil por diarrea con años de depresión o de ceguera, idearon una métrica nueva: los [años de vida ajustados por discapacidad](../../conceptos-y-metodos/anos-de-vida-ajustados-por-discapacidad/) (AVAD, en inglés DALY). El resultado, publicado en 1996 como *The Global Burden of Disease*, mostró algo que la mortalidad sola ocultaba: el enorme peso de los trastornos mentales, musculoesqueléticos y sensoriales.

En 2007, con financiación de la Fundación Bill y Melinda Gates, se creó el **IHME**, que desde GBD 2010 (*The Lancet*, diciembre de 2012) actualiza el estudio de forma periódica. Cada nueva edición **recalcula toda la serie desde 1990** con los datos y métodos nuevos, por lo que no se deben mezclar cifras de ediciones distintas.

## Qué contiene

| Medida | Definición | Ejemplo de uso |
|---|---|---|
| Muertes y tasas de mortalidad | Por causa, edad, sexo, país y año | Principales causas de muerte en España |
| AVP (años de vida perdidos) | Muertes × esperanza de vida restante a esa edad según una tabla de referencia | Peso de las muertes prematuras |
| AVD (años vividos con discapacidad) | Prevalencia × peso de discapacidad de cada secuela | Carga del dolor lumbar o la depresión |
| AVAD | AVP + AVD | Comparar enfermedades mortales con discapacitantes |
| Carga atribuible a factores de riesgo | Fracción de AVAD que desaparecería si la exposición fuera la mínima teórica | Cuánta carga se debe a la hipertensión o al tabaco |
| Esperanza de vida ajustada por salud | Años esperados en buena salud | Comparar países más allá de la [esperanza de vida](../../conceptos-y-metodos/esperanza-de-vida/) |

**Ejemplo (inventado):** en un país, una enfermedad causa 1.000 muertes a una edad media en la que la esperanza de vida restante es de 30 años (30.000 AVP) y deja a 20.000 personas viviendo con secuelas de peso 0,1 (2.000 AVD). Su carga es de **32.000 AVAD**: el 94 % se debe a la mortalidad prematura.

La carga atribuible a factores de riesgo usa el método de **evaluación comparativa del riesgo**, que combina la prevalencia de la exposición con los riesgos relativos de la literatura para calcular una [fracción atribuible](../../conceptos-y-metodos/riesgo-atribuible-y-fraccion-atribuible/) poblacional.

## Qué dicen las ediciones recientes

**GBD 2021** (serie de artículos en *The Lancet*, 2024) cuantificó el golpe de la [COVID-19](../../enfermedades/covid-19/): la esperanza de vida mundial cayó entre 2019 y 2021, por primera vez en décadas, antes de recuperarse.

**GBD 2023** (*The Lancet*, octubre de 2025) aporta los datos más recientes:

- Los AVAD mundiales pasaron de 2.640 millones en 2010 a **2.800 millones en 2023**, por el crecimiento y el envejecimiento de la población, pero la **tasa estandarizada por edad bajó un 12,6 %** (ver [estandarización de tasas](../../conceptos-y-metodos/estandarizacion-de-tasas/)).
- Las enfermedades transmisibles, maternas, neonatales y nutricionales bajaron de 874 a 681 millones de AVAD; las **no transmisibles subieron a 1.800 millones**, encabezadas por la [cardiopatía isquémica](../../enfermedades/cardiopatia-isquemica/), el [ictus](../../enfermedades/ictus/) y la diabetes. Es la [transición epidemiológica](../../conceptos-y-metodos/transicion-epidemiologica-y-demografica/) en cifras.
- Casi **la mitad de los AVAD** son atribuibles a los 88 factores de riesgo analizados. Los cinco primeros: **presión arterial sistólica elevada**, contaminación por partículas ([contaminación del aire](../../enfermedades/contaminacion-del-aire/)), glucemia en ayunas elevada, [tabaquismo](../../enfermedades/tabaquismo/) y bajo peso al nacer con gestación corta.
- Solo los riesgos **metabólicos** (hipertensión, glucemia, índice de masa corporal, colesterol, función renal) aumentaron su carga atribuible entre 2010 y 2023, un 30,7 %.
- Los autores advierten de que los recortes de la ayuda internacional al desarrollo en salud pueden revertir los avances en los países de renta baja.

**Cuidado con la interpretación:** «la carga aumentó» y «la tasa bajó» pueden ser ciertas a la vez. Los números absolutos sirven para planificar recursos; las tasas estandarizadas, para saber si la salud de cada persona mejora.

## Cómo usarlo

1. **GBD Compare** (vizhub.healthdata.org/gbd-compare): visualizaciones interactivas por causa, riesgo, país y año. Ideal para clases y para hacerse una idea rápida.
2. **GBD Results Tool**: descarga de tablas con estimaciones e **intervalos de incertidumbre del 95 %**. Es gratuita para uso no comercial con registro.
3. **GHDx** (Global Health Data Exchange): catálogo de las fuentes de datos que alimentan el modelo, útil para saber de dónde sale una cifra.
4. **Artículos de capítulo**: además de los artículos generales, hay análisis por enfermedad (cáncer, salud mental, enfermedad renal) y por país, incluidos varios sobre España.
5. **Al citar**: indica la edición (GBD 2021 o GBD 2023), el año de los datos, la métrica y el intervalo de incertidumbre.

## Críticas y límites

- **Modelos donde faltan datos.** En muchos países de renta baja hay pocos registros de mortalidad con causa; las estimaciones dependen de modelos (CODEm, DisMod-MR) y de supuestos. El intervalo de incertidumbre lo refleja, pero a menudo no se cita.
- **Diferencias con otras fuentes.** La OMS publica sus propias *Global Health Estimates*, que no siempre coinciden con el GBD; las estadísticas nacionales (INE, registros) pueden diferir. Ninguna es «la verdadera»: miden con métodos distintos.
- **Pesos de discapacidad.** Se obtienen de encuestas a población general y han sido discutidos por colectivos de personas con discapacidad.
- **Concentración institucional.** Que una única institución, muy financiada por una fundación privada, produzca las cifras de referencia ha suscitado debates sobre transparencia y gobernanza, aunque el código y muchos datos de entrada son públicos.
- **Correlación no es causalidad.** La carga atribuible a un factor se basa en riesgos relativos de estudios observacionales y supone que la relación es causal ([correlación no es causalidad](../../conceptos-y-metodos/correlacion-no-es-causalidad/)).

## Enlaces oficiales

- IHME y GBD: [healthdata.org](https://www.healthdata.org/)
- GBD Compare: [vizhub.healthdata.org/gbd-compare](https://vizhub.healthdata.org/gbd-compare/)
- Serie GBD en *The Lancet*: [thelancet.com/gbd](https://www.thelancet.com/gbd)

## Fuentes

1. GBD 2023 Disease and Injury and Risk Factor Collaborators. Burden of 375 diseases and injuries, risk-attributable burden of 88 risk factors, and healthy life expectancy in 204 countries and territories, including 660 subnational locations, 1990–2023: a systematic analysis for the Global Burden of Disease Study 2023. *Lancet*. 2025;406(10513):1873-922.
2. GBD 2023 Causes of Death Collaborators. Global burden of death from 1990 to 2023: a systematic analysis for the Global Burden of Disease Study 2023. *Lancet*. 2025.
3. GBD 2021 Diseases and Injuries Collaborators. Global incidence, prevalence, years lived with disability (YLDs), disability-adjusted life-years (DALYs), and healthy life expectancy (HALE) for 371 diseases and injuries in 204 countries and territories and 811 subnational locations, 1990–2021. *Lancet*. 2024;403:2133-61.
4. GBD 2021 Risk Factors Collaborators. Global burden and strength of evidence for 88 risk factors in 204 countries and 811 subnational locations, 1990–2021. *Lancet*. 2024;403:2162-203.
5. World Bank. *World Development Report 1993: Investing in Health*. Nueva York: Oxford University Press; 1993.
6. Murray CJL, Lopez AD, eds. *The Global Burden of Disease*. Cambridge (MA): Harvard School of Public Health; 1996.
7. World Health Organization. *Global Health Estimates 2021: deaths and DALYs by cause, age, sex, by country and by region, 2000–2021*. Ginebra: OMS; 2024.

*Fuentes revisadas en diciembre de 2026.*
