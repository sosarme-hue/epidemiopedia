---
title: Fuentes de datos abiertos de salud
desc: Dónde encontrar datos de salud fiables y gratuitos (OMS, GBD, Our World in Data, ECDC, Eurostat, INE, Ministerio de Sanidad, CNE, ONS, CDC WONDER), qué ofrece cada fuente, cómo usarlos sin caer en los errores típicos de denominador, año y comparabilidad, y qué cambia con el Espacio Europeo de Datos Sanitarios.
img: guias--fuentes-de-datos-abiertos-d
img_alt: Esquema de las cinco estrellas de los datos abiertos
img_pie: Los datos abiertos permiten a cualquiera comprobar y analizar la salud de la población.
health: si
grupo: Organismos y datos
rel: guias-y-recursos/carga-mundial-de-enfermedad, guias-y-recursos/organizacion-mundial-de-la-salud, guias-y-recursos/ecdc, guias-y-recursos/centro-nacional-de-epidemiologia-y-renave, conceptos-y-metodos/estudios-ecologicos, personajes/hans-rosling
---
**En resumen**

- **Qué es:** Conjuntos de datos de salud publicados por organismos oficiales e instituciones académicas que cualquiera puede consultar, descargar y reutilizar, normalmente con una licencia abierta y gratuita.
- **Para qué sirve:** Comprobar una cifra de prensa, preparar una clase o un trabajo de fin de grado, describir la situación de una enfermedad, comparar países o comunidades y generar hipótesis.
- **Cómo funciona:** Cada fuente tiene un ámbito (mundial, europeo, nacional), una periodicidad, unas definiciones y un retraso propios. Saber cuál usar para cada pregunta es la mitad del trabajo.
- **Límites:** Son casi siempre **datos agregados**: sirven para describir poblaciones, no para inferir causas en individuos. Cambios de definición, de codificación o de población de referencia pueden fabricar tendencias que no existen.

## Qué es un dato abierto de salud

Un dato abierto es el que se publica en un formato reutilizable (una tabla descargable, no solo un gráfico), con una licencia que permite usarlo y con documentación suficiente para entenderlo. En ciencia se resumen con los principios **FAIR** (localizables, accesibles, interoperables y reutilizables), propuestos en 2016. La idea no es nueva: [John Graunt](../../personajes/john-graunt/) analizó en 1662 los boletines de mortalidad de Londres que se publicaban cada semana, y [William Farr](../../personajes/william-farr/) convirtió el registro civil británico en una máquina de estadísticas públicas. En nuestro tiempo, [Hans Rosling](../../personajes/hans-rosling/) mostró con Gapminder que los datos abiertos bien presentados cambian ideas equivocadas sobre el mundo.

## Las fuentes principales

### Mundo

| Fuente | Quién | Qué ofrece |
|---|---|---|
| **Global Health Observatory** (GHO) y *World Health Statistics 2025* | [OMS](../organizacion-mundial-de-la-salud/) | Indicadores por país: mortalidad, coberturas vacunales, enfermedades, Objetivos de Desarrollo Sostenible |
| **GBD Results / GBD Compare** | IHME | Muertes, AVAD y factores de riesgo de 375 causas, 1990-2023 (ver [carga mundial de enfermedad](../carga-mundial-de-enfermedad/)) |
| **Our World in Data** | Universidad de Oxford y Global Change Data Lab | Gráficos y datos descargables de cientos de indicadores, con licencia CC BY y la fuente original de cada serie |
| **World Population Prospects 2024** | División de Población de la ONU | Población por edad y sexo, fecundidad, esperanza de vida: los **denominadores** |
| **Global Cancer Observatory** (GLOBOCAN 2022) | Agencia Internacional de Investigación sobre el Cáncer | Incidencia y mortalidad por cáncer por país |
| **Human Mortality Database** | Consorcio académico | Tablas de vida detalladas de países con buenos registros |
| **UNAIDS** y **Gavi** | ONU y alianza público-privada | VIH y coberturas de vacunación en países de renta baja |

### Europa

| Fuente | Qué ofrece |
|---|---|
| **Surveillance Atlas** del [ECDC](../ecdc/) | Casos y tasas de enfermedades transmisibles en la UE/EEE |
| **ERVISS** (ECDC y OMS Europa) | Gripe, COVID-19 y VRS semana a semana |
| **Eurostat** | Causas de muerte, encuesta europea de salud (EHIS), gasto y recursos sanitarios |
| **EuroMOMO** | Exceso de mortalidad semanal en una veintena de países |

### España

| Fuente | Qué ofrece |
|---|---|
| **INE** | Defunciones según la causa de muerte (los datos de 2024 se publicaron en 2025), nacimientos, población, esperanza de vida |
| **Portal Estadístico del Ministerio de Sanidad** | Encuesta Nacional de Salud, altas hospitalarias (CMBD), base de datos de atención primaria (BDCAP), coberturas de vacunación |
| **CNE (ISCIII)** | Enfermedades de declaración obligatoria, SiVIRA, MoMo (ver [Centro Nacional de Epidemiología y RENAVE](../centro-nacional-de-epidemiologia-y-renave/)) |
| **datos.gob.es** | Catálogo nacional de datos abiertos, incluidos los de las comunidades autónomas |
| **Registros de cáncer** | Estimaciones de incidencia de REDECAN (ver [registros de cáncer y de mortalidad](../../vigilancia-y-control/registros-de-cancer-y-de-mortalidad/)) |

### Otros países de referencia

En el Reino Unido, la **ONS** publica la mortalidad y la esperanza de vida, y los perfiles **Fingertips** de la Oficina para la Mejora de la Salud y las Disparidades reúnen cientos de indicadores por zona. En Estados Unidos, **CDC WONDER** y el portal data.cdc.gov ofrecen mortalidad y vigilancia (ver [CDC](../cdc/)).

## Cómo usarlos: lista de comprobación

Antes de escribir una cifra, comprueba:

1. **Fuente y año de los datos** (no el de publicación): «tasa de X en 2024 según el INE».
2. **Numerador y denominador.** ¿Casos notificados o estimados? ¿Por 100.000 habitantes de qué población? Mezclar un numerador de una fuente con un denominador de otra es una fuente clásica de error (ver [incidencia y prevalencia](../../conceptos-y-metodos/incidencia-y-prevalencia/)).
3. **Tasa bruta o estandarizada.** Para comparar territorios con distinta estructura de edad, usa [tasas estandarizadas](../../conceptos-y-metodos/estandarizacion-de-tasas/) o la [calculadora de tasas estandarizadas](../../calculadoras/calculadora-de-tasas-estandarizadas/).
4. **Definiciones y codificación.** Un cambio de versión de la CIE, de definición de caso o de prueba diagnóstica puede crear un salto en la serie.
5. **Datos provisionales o definitivos.** Las cifras del último año se revisan.
6. **Números pequeños.** En municipios o enfermedades raras, una tasa puede duplicarse por un solo caso; mira los [intervalos de confianza](../../conceptos-y-metodos/intervalos-de-confianza-y-valor-p/).
7. **Licencia y cita.** Indica el organismo, el título de la tabla, el año y la fecha de consulta.

**Cuidado con la interpretación:** comparar países o comunidades con datos agregados es un [estudio ecológico](../../conceptos-y-metodos/estudios-ecologicos/). Que los países con más consumo de un alimento tengan más casos de una enfermedad no prueba que ese alimento la cause en las personas: es la **falacia ecológica**, y recuerda que [correlación no es causalidad](../../conceptos-y-metodos/correlacion-no-es-causalidad/).

**Ejemplo (inventado):** una noticia dice que una provincia tiene «el doble de muertes por cáncer» que otra. Con los datos abiertos del INE compruebas que la primera tiene el doble de población mayor de 65 años; al estandarizar por edad, las tasas son casi iguales. La diferencia era demográfica, no de riesgo.

## El Espacio Europeo de Datos Sanitarios

El **Reglamento (UE) 2025/327**, publicado en marzo de 2025, crea el **Espacio Europeo de Datos Sanitarios** (EEDS). Entró en vigor el 26 de marzo de 2025 y se aplicará por fases: las obligaciones generales desde 2027 y el **uso secundario** de datos sanitarios electrónicos (para investigación, salud pública y estadística) en su mayor parte desde 2029. Prevé organismos nacionales de acceso que concederán permisos para analizar datos seudonimizados en entornos seguros. No convierte las historias clínicas en datos abiertos, pero facilitará estudios poblacionales que hoy son muy difíciles. El uso de grandes bases de datos, también con [inteligencia artificial](../../novedades/inteligencia-artificial-en-epidemiologia/), exige las mismas cautelas metodológicas.

## Errores frecuentes

- **Citar un gráfico sin su fuente original** (por ejemplo, de una red social) en lugar de la tabla oficial.
- **Comparar cifras de distintas ediciones** del GBD o de distintas fuentes como si fueran una serie.
- **Confundir casos notificados con casos reales**, especialmente en [enfermedades de declaración obligatoria](../../vigilancia-y-control/enfermedades-de-declaracion-obligatoria/).
- **Olvidar las [desigualdades sociales en salud](../../prevencion-y-salud-publica/desigualdades-sociales-en-salud/)** ocultas en una media nacional: desagrega por sexo, edad, territorio y nivel socioeconómico cuando la fuente lo permita.

## Enlaces oficiales

- OMS, Global Health Observatory: [who.int/data/gho](https://www.who.int/data/gho)
- Our World in Data: [ourworldindata.org](https://ourworldindata.org/)
- Eurostat, salud: [ec.europa.eu/eurostat](https://ec.europa.eu/eurostat)
- INE: [ine.es](https://www.ine.es/)
- datos.gob.es: [datos.gob.es](https://datos.gob.es/)

## Fuentes

1. World Health Organization. *World Health Statistics 2025: monitoring health for the SDGs*. Ginebra: OMS; 2025.
2. United Nations, Department of Economic and Social Affairs, Population Division. *World Population Prospects 2024*. Nueva York: Naciones Unidas; 2024.
3. Reglamento (UE) 2025/327 del Parlamento Europeo y del Consejo, de 11 de febrero de 2025, relativo al Espacio Europeo de Datos de Salud. *DOUE* L, 5 de marzo de 2025.
4. Instituto Nacional de Estadística. *Estadística de defunciones según la causa de muerte. Año 2024*. Madrid: INE; 2025.
5. GBD 2023 Disease and Injury and Risk Factor Collaborators. Burden of 375 diseases and injuries, risk-attributable burden of 88 risk factors, and healthy life expectancy in 204 countries and territories, 1990–2023. *Lancet*. 2025;406:1873-922.
6. Bray F, Laversanne M, Sung H, et al. Global cancer statistics 2022: GLOBOCAN estimates of incidence and mortality worldwide for 36 cancers in 185 countries. *CA Cancer J Clin*. 2024;74:229-63.
7. Wilkinson MD, Dumontier M, Aalbersberg IJ, et al. The FAIR Guiding Principles for scientific data management and stewardship. *Sci Data*. 2016;3:160018.

*Fuentes revisadas en diciembre de 2026.*
