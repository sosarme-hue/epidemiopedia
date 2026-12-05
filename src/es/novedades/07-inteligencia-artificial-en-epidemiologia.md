---
title: Inteligencia artificial en epidemiología
desc: La inteligencia artificial ya ayuda a detectar brotes en noticias y redes, a predecir epidemias y a leer mamografías del cribado. Qué han demostrado los estudios (MASAI, PRAIM, EIOS), dónde ha fallado (Google Flu Trends, sesgos) y cómo se regula.
img: noveda-inteligencia-artificial-en-
img_alt: Gráfico de la evolución del cómputo usado para entrenar sistemas de IA
img_pie: Los algoritmos procesan grandes volúmenes de datos, pero sus resultados necesitan interpretación epidemiológica.
health: si
grupo: Avances
rel: vigilancia-y-control/vigilancia-epidemiologica, conceptos-y-metodos/modelos-epidemiologicos, prevencion-y-salud-publica/cribado-de-cancer-de-mama, conceptos-y-metodos/sesgos-en-epidemiologia, conceptos-y-metodos/sensibilidad-y-especificidad
---
**En resumen**

- **Qué es:** El uso de algoritmos que aprenden de los datos (aprendizaje automático, redes neuronales, grandes modelos de lenguaje) para tareas de salud pública: detectar señales de brotes, predecir la evolución de epidemias, leer pruebas de cribado o analizar grandes bases de datos.
- **Qué ha demostrado:** En el cribado de cáncer de mama, el ensayo sueco **MASAI** (más de 100.000 mujeres) mostró que la lectura apoyada por IA detecta más cánceres, reduce casi a la mitad el trabajo de los radiólogos y no aumenta los cánceres de intervalo (resultados finales en *The Lancet*, 2026). En vigilancia, la OMS usa IA en su sistema **EIOS 2.0** (octubre de 2025).
- **Estado actual:** Herramienta de apoyo, no sustituto. El **Reglamento europeo de IA** (2024) clasifica como de alto riesgo la mayoría de los usos sanitarios y la OMS ha publicado guías de ética y gobernanza (2021, 2024).
- **Qué falta por saber:** Si mejora resultados de salud (mortalidad, no solo detección), cómo evitar sesgos contra grupos infrarrepresentados y cómo validar modelos que cambian con el tiempo.

## Qué es

La [epidemiología](../../conceptos-y-metodos/que-es-la-epidemiologia/) siempre ha trabajado con datos, pero el volumen ha cambiado: historias clínicas electrónicas, genomas, [aguas residuales](../vigilancia-de-aguas-residuales-tras-la-covid-19/), noticias o imágenes médicas. La **inteligencia artificial (IA)** agrupa técnicas capaces de encontrar patrones en esos datos sin que una persona escriba cada regla.

Conviene distinguir tres familias:

| Tipo | Qué hace | Ejemplo en salud pública |
|---|---|---|
| **Aprendizaje automático clásico** | Predice un resultado a partir de muchas variables | Predicción de brotes de dengue con datos climáticos |
| **Aprendizaje profundo** (redes neuronales) | Reconoce patrones en imágenes, sonido o texto | Lectura de mamografías, radiografías de tórax para tuberculosis |
| **Grandes modelos de lenguaje** | Leen, resumen y generan texto | Clasificar noticias de brotes, extraer datos de informes, apoyar revisiones sistemáticas |

Para un epidemiólogo, un algoritmo es en el fondo una **prueba diagnóstica o un modelo predictivo** y se evalúa con las mismas herramientas: [sensibilidad y especificidad](../../conceptos-y-metodos/sensibilidad-y-especificidad/), [valores predictivos](../../conceptos-y-metodos/valores-predictivos-y-teorema-de-bayes/), calibración, validez externa e impacto en salud.

## Estudios y experiencias clave

### Cribado de cáncer de mama: MASAI y PRAIM

- **MASAI** (Suecia; Lång y colaboradores): primer ensayo aleatorizado de IA en un [cribado poblacional de cáncer de mama](../../prevencion-y-salud-publica/cribado-de-cancer-de-mama/), con más de 105.000 mujeres. Con IA, las mamografías de bajo riesgo las leía un radiólogo y las de alto riesgo, dos. Los primeros análisis (*Lancet Oncology*, 2023; *Lancet Digital Health*, 2025) mostraron un **29 % más de cánceres detectados** sin más falsos positivos y una **reducción del 44 % de la carga de lectura**. Los resultados finales (*The Lancet*, 2026) mostraron **1,55 cánceres de intervalo por 1.000 mujeres con IA frente a 1,76 con doble lectura estándar**: no inferior, con un 12 % menos.
- **PRAIM** (Alemania; Eisemann y colaboradores, *Nature Medicine*, 2025): estudio observacional en el programa alemán con unas **463.000 mujeres**. Los radiólogos que usaron IA detectaron un **17,6 % más de cánceres** (6,7 frente a 5,7 por 1.000) sin aumentar la tasa de rellamadas.

**Cuidado con la interpretación**: detectar más cánceres no es lo mismo que salvar vidas. Parte de los cánceres extra pueden ser lesiones que nunca habrían dado problemas, es decir, [sobrediagnóstico](../../conceptos-y-metodos/sobrediagnostico/). Por eso MASAI eligió como variable principal los cánceres de intervalo, y por eso harán falta más rondas de seguimiento.

### Tuberculosis: radiografías leídas por ordenador

Desde **2021**, la OMS recomienda la **detección asistida por ordenador** (CAD) para interpretar radiografías de tórax en el cribado de [tuberculosis](../../enfermedades/tuberculosis/) en personas de 15 años o más, como alternativa al lector humano en lugares con pocos radiólogos.

### Inteligencia epidémica: EIOS y la detección de señales

La [vigilancia epidemiológica](../../vigilancia-y-control/vigilancia-epidemiologica/) basada en eventos rastrea noticias y redes en busca de señales de brotes. El sistema **EIOS** (*Epidemic Intelligence from Open Sources*) de la OMS presentó su **versión 2.0 en octubre de 2025** en el Centro de la OMS en Berlín, con herramientas de IA para filtrar y clasificar señales, interfaz multilingüe e incluso transcripción de emisiones de radio en regiones con poca conectividad.

### Predicción de epidemias

Los [modelos epidemiológicos](../../conceptos-y-metodos/modelos-epidemiologicos/) clásicos se combinan cada vez más con aprendizaje automático. En los «hubs» de predicción de COVID-19 de Estados Unidos y Europa, el **modelo de conjunto** (la media de muchos modelos) fue más fiable que casi cualquier modelo individual (Cramer y colaboradores, *PNAS*, 2022).

### Los fracasos que enseñan

- **Google Flu Trends**: estimaba la actividad de la [gripe](../../enfermedades/gripe/) a partir de búsquedas en internet. En la temporada 2012-2013 **sobreestimó el pico aproximadamente al doble** (Lazer y colaboradores, *Science*, 2014) y se abandonó. Encontró una [correlación, no una causa](../../conceptos-y-metodos/correlacion-no-es-causalidad/): cambió el comportamiento de búsqueda y el modelo no lo sabía.
- **Sesgo algorítmico**: un algoritmo usado en Estados Unidos para asignar programas de atención a unos 200 millones de personas infravaloraba la necesidad de los pacientes negros porque usaba el **gasto sanitario** como sustituto de la enfermedad (Obermeyer y colaboradores, *Science*, 2019). Es un [sesgo](../../conceptos-y-metodos/sesgos-en-epidemiologia/) de medición clásico que amplifica [desigualdades](../../prevencion-y-salud-publica/desigualdades-sociales-en-salud/).
- **Modelo de sepsis de Epic**: al validarlo de forma externa en Michigan, su capacidad discriminativa fue mucho menor de la anunciada y no detectó dos tercios de los casos de [sepsis](../../enfermedades/sepsis/) (Wong y colaboradores, *JAMA Internal Medicine*, 2021). Un modelo que funciona en un hospital puede fallar en otro: es un problema de [validez externa](../../conceptos-y-metodos/validez-interna-y-externa/).

## Estado actual: regulación y guías

- **Unión Europea**: el **Reglamento de IA** (Reglamento (UE) 2024/1689) entró en vigor en **agosto de 2024** y sus obligaciones se aplican de forma escalonada hasta 2027; la mayoría de los sistemas de IA de uso clínico son de **alto riesgo**, con requisitos de calidad de datos, transparencia y supervisión humana. El **Espacio Europeo de Datos Sanitarios** (Reglamento (UE) 2025/327) regula el uso secundario de datos de salud para investigación y salud pública.
- **OMS**: guía de ética y gobernanza de la IA para la salud (2021) y orientaciones específicas sobre grandes modelos multimodales (enero de 2024).
- **Publicación científica**: extensiones de las guías de la red EQUATOR para estudios con IA, como **CONSORT-AI** y **SPIRIT-AI** (2020) para ensayos (ver [CONSORT](../../guias-y-recursos/consort/)) y **TRIPOD+AI** (*BMJ*, 2024) para modelos predictivos.

## Para quién

- **Servicios de salud pública y vigilancia**: para filtrar grandes volúmenes de señales, no para decidir solos.
- **Programas de cribado**: con evaluación previa en la población local y seguimiento de resultados.
- **Investigadores**: como apoyo en revisiones sistemáticas o codificación de causas de muerte, documentando el método.
- **Ciudadanos**: un *chatbot* no sustituye a la consulta; si tienes síntomas graves, llama al **112**.

## Límites y dudas

- **Basura entra, basura sale**: un algoritmo hereda los sesgos de los datos con los que se entrena.
- **Caja negra**: muchos modelos no explican por qué deciden.
- **Deriva**: los modelos pierden rendimiento cuando cambian la población, los aparatos o los hábitos.
- **Alucinaciones**: los grandes modelos de lenguaje pueden inventar referencias y cifras; hay que verificarlo todo.
- **Evidencia escasa**: la mayoría de los estudios son retrospectivos; los ensayos aleatorizados como MASAI son todavía excepcionales.

## Qué falta por saber

- Si el cribado con IA reduce la **mortalidad** por cáncer y no solo aumenta la detección.
- Qué rendimiento tienen estos sistemas en **España** y en poblaciones distintas de las de entrenamiento.
- Cómo **vigilar después de la implantación** los algoritmos, igual que se hace con los medicamentos.
- Cómo comunicar sus resultados sin generar falsa confianza (ver [comunicación de riesgos](../../vigilancia-y-control/comunicacion-de-riesgos/)).

## Fuentes

1. Lång K, Josefsson V, Larsson AM, et al. Artificial intelligence-supported screen reading versus standard double reading in the Mammography Screening with Artificial Intelligence trial (MASAI). *Lancet Oncol*. 2023;24:936-944.
2. Ensayo MASAI: resultados finales sobre cánceres de intervalo. *The Lancet*. 2026. Resumen de la Universidad de Lund, enero de 2026.
3. Eisemann N, Bunk S, Mukama T, et al. Nationwide real-world implementation of AI for cancer detection in population-based mammography screening (PRAIM). *Nat Med*. 2025.
4. Organización Mundial de la Salud (OMS). *WHO upgrades its public health intelligence system to boost global health security* (EIOS 2.0). Nota de prensa, 13 de octubre de 2025. who.int
5. OMS. *Ethics and governance of artificial intelligence for health: guidance on large multi-modal models*. Ginebra, 2024.
6. OMS. *WHO consolidated guidelines on tuberculosis. Module 2: screening*. 2021.
7. Lazer D, Kennedy R, King G, Vespignani A. The parable of Google Flu: traps in big data analysis. *Science*. 2014;343:1203-1205.
8. Obermeyer Z, Powers B, Vogeli C, Mullainathan S. Dissecting racial bias in an algorithm used to manage the health of populations. *Science*. 2019;366:447-453.
9. Wong A, Otles E, Donnelly JP, et al. External validation of a widely implemented proprietary sepsis prediction model in hospitalized patients. *JAMA Intern Med*. 2021;181:1065-1070.
10. Cramer EY, Ray EL, Lopez VK, et al. Evaluation of individual and ensemble probabilistic forecasts of COVID-19 mortality in the United States. *Proc Natl Acad Sci USA*. 2022;119:e2113561119.
11. Collins GS, Moons KGM, Dhiman P, et al. TRIPOD+AI statement. *BMJ*. 2024;385:e078378.
12. Reglamento (UE) 2024/1689 del Parlamento Europeo y del Consejo, de 13 de junio de 2024, de inteligencia artificial. *Diario Oficial de la Unión Europea*.
