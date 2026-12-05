---
title: Estudios ecológicos
desc: En un estudio ecológico la unidad de análisis no es la persona, sino el grupo: países, provincias, barrios o años. Son rápidos y baratos, y muy útiles para efectos poblacionales, pero esconden la trampa de la falacia ecológica. Fórmulas, ejemplo resuelto y errores típicos.
img: concep-estudios-ecologicos
img_alt: Mapa mundial de casos confirmados de una epidemia por país
img_pie: Los estudios ecológicos comparan tasas de grupos de población, no datos de personas concretas.
health: si
grupo: Diseños de estudio
rel: conceptos-y-metodos/correlacion-no-es-causalidad, conceptos-y-metodos/estudios-transversales, conceptos-y-metodos/confusion-y-modificacion-del-efecto, prevencion-y-salud-publica/paradoja-de-la-prevencion-de-rose, guias-y-recursos/fuentes-de-datos-abiertos-de-salud
---
**En resumen**

- **Qué mide:** La relación entre la frecuencia de una exposición y la de una enfermedad **en grupos de población** (países, comunidades autónomas, municipios, periodos), usando datos agregados: porcentajes, medias y tasas.
- **Cómo se calcula:** Con coeficientes de **correlación** (r de Pearson o de Spearman), **regresión ecológica** (pendiente) o razones de tasas entre grupos o periodos.
- **Cómo se interpreta:** Informa de diferencias **entre poblaciones** y del efecto de políticas o entornos; sirve para generar hipótesis. No permite concluir nada sobre las **personas** que forman esos grupos.
- **Errores frecuentes:** La **falacia ecológica** (atribuir a los individuos lo que se observa en los grupos), la confusión por variables de grupo no medidas y las correlaciones espurias entre tendencias temporales.

## Qué es un estudio ecológico

Un **estudio ecológico** (también «de correlación» o «de datos agregados») es un diseño **observacional** en el que la **unidad de observación es un grupo**, no un individuo. Para cada grupo se conoce, por ejemplo, el porcentaje de fumadores y la tasa de mortalidad por cáncer de pulmón, pero **no se sabe si quienes mueren son precisamente quienes fuman**.

El término «ecológico» no tiene que ver con el medio ambiente, sino con estudiar las poblaciones en su conjunto, como hace la ecología con las especies. La exposición puede ser de tres tipos:

| Tipo de variable | Qué es | Ejemplo |
|---|---|---|
| **Agregada** | Resumen de datos individuales | % de fumadores, renta media, cobertura de vacunación |
| **Ambiental** | Característica física del lugar, que tiene un equivalente individual pero no se mide en cada persona | Partículas PM2,5 en el aire, flúor en el agua, horas de sol |
| **Global o contextual** | Propiedad del grupo sin equivalente individual | Una ley antitabaco, la densidad de población, el modelo sanitario |

Las variables **globales** son la gran razón de ser del diseño: el efecto de una ley o de un impuesto **solo existe a escala de población**.

## Tipos de estudio ecológico

- **Comparación de múltiples grupos**: varios países o provincias en un mismo periodo (por ejemplo, consumo de sal medio y mortalidad por ictus en distintos países).
- **Tendencias temporales**: un mismo territorio a lo largo del tiempo (por ejemplo, ingresos por infarto antes y después de las leyes antitabaco españolas de 2006 y 2011). Su versión más sólida es la **serie temporal interrumpida**, que modela la tendencia previa y busca un cambio de nivel o de pendiente.
- **Mixtos**: varios grupos a lo largo del tiempo, lo que permite comparar territorios que adoptaron una política con otros que no.

Son también estudios ecológicos los **análisis geográficos** de mortalidad por municipios o secciones censales, los atlas de mortalidad y muchos análisis de la [carga mundial de enfermedad](../../guias-y-recursos/carga-mundial-de-enfermedad/), que trabajan con datos agregados de países.

## Para qué sirve

1. **Generar hipótesis baratas y rápidas** con datos que ya existen: registros de mortalidad del INE, encuestas, datos de calidad del aire (ver [fuentes de datos abiertos de salud](../../guias-y-recursos/fuentes-de-datos-abiertos-de-salud/)).
2. **Estudiar exposiciones difíciles de medir en cada persona**, como la [contaminación del aire](../../enfermedades/contaminacion-del-aire/) o el clima.
3. **Evaluar políticas y determinantes estructurales**: impuestos sobre bebidas azucaradas, leyes de tráfico, [salud en todas las políticas](../../prevencion-y-salud-publica/salud-en-todas-las-politicas/).
4. **Estudiar diferencias entre poblaciones**, que según Geoffrey Rose pueden tener causas distintas de las diferencias entre individuos. La pregunta «¿por qué esta población tiene más hipertensión que aquella?» es ecológica por naturaleza (ver la [paradoja de la prevención de Rose](../../prevencion-y-salud-publica/paradoja-de-la-prevencion-de-rose/) y a [Geoffrey Rose](../../personajes/geoffrey-rose/)).

## Cómo se calcula

### Correlación y regresión ecológica

Para *n* grupos, con exposición media *x* y tasa *y*:

- Pendiente de la regresión: `b = Σ[(x − x̄)(y − ȳ)] / Σ(x − x̄)²`
- Correlación de Pearson: `r = Σ[(x − x̄)(y − ȳ)] / √[Σ(x − x̄)² × Σ(y − ȳ)²]`

La *r* va de −1 a +1 y mide **cuánto se alinean los puntos**, no la magnitud del efecto. La pendiente dice cuánto cambia la tasa por cada unidad de exposición.

### Ejemplo resuelto (ejemplo, datos inventados)

Cuatro comarcas, con el porcentaje de población que vive cerca de una vía de tráfico intenso (*x*) y la tasa de ingresos por asma infantil por 10.000 niños (*y*):

| Comarca | x (%) | y (por 10.000) | x − x̄ | y − ȳ |
|---|---|---|---|---|
| A | 10 | 15 | −15 | −15 |
| B | 20 | 25 | −5 | −5 |
| C | 30 | 30 | 5 | 0 |
| D | 40 | 50 | 15 | 20 |

1. Medias: x̄ = 25; ȳ = 30.
2. Σ(x − x̄)(y − ȳ) = 225 + 25 + 0 + 300 = 550.
3. Σ(x − x̄)² = 225 + 25 + 25 + 225 = 500.
4. Σ(y − ȳ)² = 225 + 25 + 0 + 400 = 650.
5. b = 550 / 500 = **1,1**: por cada punto porcentual más de población expuesta, la tasa sube 1,1 ingresos por 10.000.
6. r = 550 / √(500 × 650) = 550 / 570,1 = **0,96**.

Una correlación de 0,96 parece aplastante, pero con solo cuatro puntos es muy inestable y **no dice qué niños ingresan**. Las comarcas con más tráfico pueden ser también las más urbanas, con más acceso al hospital o más pobreza: confusión a escala de grupo.

## La falacia ecológica

**Cuidado con la interpretación**: la **falacia ecológica** consiste en suponer que una asociación entre grupos se cumple en los individuos. El sociólogo William S. Robinson la describió en 1950: en Estados Unidos, por estados, la proporción de población nacida en el extranjero se correlacionaba **negativamente** con el analfabetismo, mientras que a escala individual los inmigrantes tenían **más** probabilidad de ser analfabetos. La explicación: los inmigrantes se asentaban en estados con mejores escuelas.

### Ejemplo de falacia (ejemplo, datos inventados)

| Ciudad | Población | % expuestos | Riesgo en expuestos | Riesgo en no expuestos | Tasa total |
|---|---|---|---|---|---|
| Norte | 1.000 | 80 % | 5 % | 5 % | 5 % |
| Sur | 1.000 | 20 % | 1 % | 1 % | 1 % |

En el análisis ecológico, la ciudad con cuatro veces más expuestos tiene cinco veces más enfermedad: parece una asociación fortísima. Pero dentro de cada ciudad el riesgo es **igual** en expuestos y no expuestos (riesgo relativo individual = 1). Algo propio de la ciudad Norte (el agua, la contaminación, la pobreza) explica la diferencia. La [confusión](../confusion-y-modificacion-del-efecto/) aquí opera a escala de grupo y no se puede corregir sin datos individuales.

Lo contrario también es un error (falacia **atomista** o individualista): suponer que lo que vale para individuos explica las diferencias entre poblaciones.

## Ejemplos históricos y reales

- **Émile Durkheim (1897)** comparó tasas de [suicidio](../../enfermedades/suicidio/) entre regiones protestantes y católicas de Europa: un análisis ecológico clásico, discutido precisamente por su riesgo de falacia.
- **John Snow (1854-1855)** comparó la mortalidad por cólera en los distritos de Londres abastecidos por dos compañías de agua; su gran aportación fue bajar al nivel de cada casa, lo que convirtió la comparación en un experimento natural (ver [John Snow](../../personajes/john-snow/) y [el cólera de Broad Street](../../brotes-y-pandemias/el-colera-de-broad-street-1854/)).
- **Armstrong y Doll (1975)** correlacionaron la dieta de 32 países con sus tasas de [cáncer](../../enfermedades/cancer/): la grasa de la dieta se asociaba fuertemente con el cáncer de mama. Los estudios de cohortes posteriores encontraron asociaciones individuales mucho más débiles o inconsistentes.
- **Chocolate y premios Nobel.** En 2012, Messerli publicó en el *NEJM*, medio en broma, una correlación de 0,79 entre el consumo de chocolate per cápita de cada país y sus premios Nobel por habitante. Es el ejemplo favorito para enseñar que [correlación no es causalidad](../correlacion-no-es-causalidad/): la riqueza del país explica ambas cosas.

## Ventajas y limitaciones

| Ventajas | Limitaciones |
|---|---|
| Rápidos y baratos, con datos existentes | Falacia ecológica |
| Permiten estudiar exposiciones ambientales y políticas | Confusión por variables de grupo difíciles de medir |
| Gran variación de exposición entre países | Datos de calidad desigual entre territorios (codificación de causas de muerte, registros) |
| Útiles para efectos contextuales | Ambigüedad temporal y migración entre grupos |
| Buenos para vigilancia y planificación | Colinealidad: muchas variables de grupo van juntas (renta, educación, urbanización) |

Para comparar tasas entre territorios con estructuras de edad distintas, primero hay que [estandarizar las tasas](../estandarizacion-de-tasas/); comparar tasas brutas de una provincia envejecida y otra joven es una fuente clásica de error.

## Relación con otros diseños

El estudio ecológico se sitúa en la base de la [pirámide de la evidencia](../piramide-de-la-evidencia-y-grade/) para preguntas sobre individuos, pero puede ser el diseño **adecuado** cuando la pregunta es poblacional. Si se dispone de datos individuales de una encuesta, se pasa a un [estudio transversal](../estudios-transversales/); el análisis **multinivel** combina datos individuales y de grupo y permite separar el efecto del contexto del efecto de la composición.

## Errores frecuentes, también en prensa

- «**Los países que más X consumen viven más, luego X alarga la vida**»: falacia ecológica con confusión por la renta.
- **Correlaciones entre tendencias**: dos variables que crecen con el tiempo (uso de móviles y casos de cualquier cosa) se correlacionarán siempre.
- **Mapas sin intervalos**: en municipios pequeños, un solo caso dispara la tasa; por eso los atlas usan suavizado.
- **Olvidar la estandarización** por edad al comparar territorios.

## Preguntas de examen típicas

**1. ¿Cuál es la unidad de análisis en un estudio ecológico?** El grupo de población (país, región, periodo), no el individuo.

**2. Un estudio encuentra que los países con mayor consumo de sal tienen más mortalidad por ictus. ¿Puede concluirse que las personas que toman más sal tienen más ictus?** No directamente: sería incurrir en la falacia ecológica. Hace falta confirmarlo con estudios de base individual (cohortes, ensayos).

**3. ¿Para qué pregunta es especialmente apropiado un estudio ecológico?** Para evaluar el efecto de exposiciones o intervenciones que actúan sobre la población entera, como una ley o un impuesto.

## Fuentes

1. Celentano DD, Szklo M, Farag YMK. *Gordis Epidemiology*. 7.ª ed. Filadelfia: Elsevier; 2024.
2. GBD 2021 Risk Factors Collaborators. Global burden and strength of evidence for 88 risk factors in 204 countries and 811 subnational locations, 1990-2021: a systematic analysis for the Global Burden of Disease Study 2021. *Lancet*. 2024;403(10440):2162-2203.
3. Instituto Nacional de Estadística. [Defunciones según la causa de muerte. Año 2024](https://www.ine.es/). Madrid: INE; 2025.
4. Rothman KJ, Greenland S, Lash TL, et al. *Modern Epidemiology*. 4.ª ed. Filadelfia: Wolters Kluwer; 2021.
5. Robinson WS. Ecological correlations and the behavior of individuals. *Am Sociol Rev*. 1950;15(3):351-357.
6. Armstrong B, Doll R. Environmental factors and cancer incidence and mortality in different countries, with special reference to dietary practices. *Int J Cancer*. 1975;15(4):617-631.
7. Messerli FH. Chocolate consumption, cognitive function, and Nobel laureates. *N Engl J Med*. 2012;367(16):1562-1564.
8. Rose G. Sick individuals and sick populations. *Int J Epidemiol*. 1985;14(1):32-38.
