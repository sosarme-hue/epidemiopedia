---
title: IA en la vigilancia y la detección de brotes
desc: De HealthMap a EIOS y BEACON: cómo se usan los algoritmos para leer millones de noticias, informes y datos sindrómicos en busca de la primera señal de un brote, qué han logrado de verdad y por qué la última palabra sigue siendo de un epidemiólogo.
img: ia-vigilancia-brotes
img_alt: Mapa de situación del brote de ébola en Uganda con casos y defunciones por distrito, septiembre de 2022
img_pie: Los sistemas de inteligencia epidémica filtran miles de señales para que los equipos humanos verifiquen las relevantes.
health: si
grupo: Aplicaciones
rel: vigilancia-y-control/vigilancia-epidemiologica, vigilancia-y-control/vigilancia-sindromica-y-centinela, vigilancia-y-control/investigacion-de-un-brote-paso-a-paso, vigilancia-y-control/reglamento-sanitario-internacional, ia-en-epidemiologia/ia-en-los-modelos-y-pronosticos-de-epidemias
---
**En resumen**

- **Qué es:** El uso de técnicas de inteligencia artificial (clasificación automática de textos, traducción, detección de anomalías y, cada vez más, grandes modelos de lenguaje) para encontrar antes las señales de un brote entre enormes volúmenes de información.
- **Para qué sirve en epidemiología:** Sobre todo en la **vigilancia basada en eventos**: rastrear noticias, redes sociales, comunicados oficiales y foros profesionales en decenas de idiomas, eliminar duplicados y ordenar lo que debe revisar un epidemiólogo. También en la detección de aumentos inusuales en datos sindrómicos, de laboratorio o de aguas residuales.
- **Ejemplo real:** El 14 de marzo de 2014, HealthMap recogió noticias de una «fiebre hemorrágica misteriosa» en Guinea, nueve días antes de que la OMS anunciara el brote de ébola. La OMS usa su plataforma **EIOS**, cuya versión 2.0 (octubre de 2025) incorpora herramientas de IA.
- **Límites:** Las máquinas detectan señales, no brotes: generan muchos falsos positivos, dependen de lo que se publica (y en qué idioma) y necesitan verificación humana y contacto con las autoridades del país.

## Qué es y cómo funciona

La [vigilancia epidemiológica](../../vigilancia-y-control/vigilancia-epidemiologica/) tiene dos grandes vías:

- **Vigilancia basada en indicadores**: datos estructurados que llegan de forma regular, como las [enfermedades de declaración obligatoria](../../vigilancia-y-control/enfermedades-de-declaracion-obligatoria/), la [vigilancia sindrómica y centinela](../../vigilancia-y-control/vigilancia-sindromica-y-centinela/) o la [vigilancia de aguas residuales](../../vigilancia-y-control/vigilancia-de-aguas-residuales/).
- **Vigilancia basada en eventos** (inteligencia epidémica): información no estructurada sobre sucesos que pueden suponer un riesgo, como una noticia local de muertes inexplicadas, un aviso en un foro veterinario o un comunicado de un ministerio.

La IA ayuda en ambas, pero de forma distinta:

| Tarea | Técnica | Ejemplo |
|---|---|---|
| Recoger y traducir noticias de todo el mundo | Rastreo web, traducción automática | MedISys (Comisión Europea), GPHIN (Canadá) |
| Decidir si un texto habla de un brote y de qué enfermedad | Clasificación de textos, reconocimiento de entidades | HealthMap, EIOS |
| Agrupar noticias del mismo evento y quitar duplicados | Agrupamiento (*clustering*) | EIOS |
| Resumir y redactar un primer informe | Grandes modelos de lenguaje | BEACON (2025) |
| Detectar un aumento inusual en series temporales | Estadística clásica (algoritmos de Farrington, CUSUM) y aprendizaje automático | Vigilancia sindrómica, aguas residuales |

### El embudo de la inteligencia epidémica (ejemplo didáctico, datos inventados)

Un equipo de inteligencia epidémica recibe en una semana **50.000 artículos**. El sistema automático descarta los irrelevantes y agrupa el resto en **800 eventos**. Un clasificador ordena esos eventos por probabilidad de ser relevantes y los epidemiólogos revisan los **150 primeros**. De ellos, **12 se verifican** con fuentes oficiales y **2** acaban en un aviso a las autoridades.

Lo que aporta la IA es **ordenar el montón para que la aguja salga arriba**. Si el clasificador tiene una sensibilidad baja, el evento importante se queda en el puesto 600 y nadie lo ve; si tiene una especificidad baja, el equipo se ahoga en ruido. Es el mismo equilibrio que en cualquier prueba de cribado, con la misma lógica de [sensibilidad y especificidad](../../conceptos-y-metodos/sensibilidad-y-especificidad/) y de [valor predictivo](../../conceptos-y-metodos/valores-predictivos-y-teorema-de-bayes/).

## Estudios y aplicaciones reales

### Los pioneros: GPHIN, ProMED y HealthMap

- **GPHIN** (Global Public Health Intelligence Network, Canadá, 1997): rastrea noticias en varios idiomas; captó a finales de 2002 informes sobre un brote de enfermedad respiratoria en la provincia china de Cantón, lo que más tarde se reconoció como el inicio del [SARS](../../brotes-y-pandemias/sars-2003/).
- **ProMED** (1994): red de expertos que publica alertas comentadas; es un sistema humano, no automático, pero muchos sistemas automáticos se apoyan en él.
- **HealthMap** (Boston Children's Hospital, 2006): clasifica y geolocaliza automáticamente noticias de brotes. El 14 de marzo de 2014 recogió informes de una fiebre hemorrágica en el sureste de Guinea, nueve días antes del anuncio de la OMS del brote de [ébola](../../brotes-y-pandemias/ebola-en-africa-occidental-2014-2016/) (23 de marzo). **Cuidado con la interpretación**: la señal procedía de noticias que ya recogían avisos locales; el algoritmo no «descubrió» el brote, sino que lo hizo visible antes en el ámbito internacional.
- A finales de diciembre de 2019, ProMED, HealthMap y la empresa BlueDot difundieron avisos sobre un grupo de neumonías de causa desconocida en Wuhan, al inicio de la [pandemia de COVID-19](../../brotes-y-pandemias/pandemia-de-covid-19/).

### EIOS de la OMS

**EIOS** (*Epidemic Intelligence from Open Sources*) es la plataforma de la OMS y sus socios para la inteligencia epidémica, utilizada por la OMS, centros como el ECDC y numerosos países. En **octubre de 2025** se presentó la versión **EIOS 2.0** desde el Centro de Inteligencia sobre Pandemias y Epidemias de la OMS en Berlín, con más herramientas de IA para filtrar y clasificar señales (la ficha de [inteligencia artificial en epidemiología](../../novedades/inteligencia-artificial-en-epidemiologia/) resume sus novedades).

### BEACON: grandes modelos de lenguaje con revisión experta

En **abril de 2025** la Universidad de Boston lanzó **BEACON** (*Biothreats Emergence, Analysis and Communications Network*), una plataforma abierta que usa grandes modelos de lenguaje para redactar informes sobre amenazas infecciosas a partir de señales de internet (en gran parte de HealthMap). Cada informe lo revisa un experto de su red antes de publicarse. Es un buen ejemplo del modelo híbrido actual: **la máquina propone, la persona decide**. Todavía no hay evaluaciones independientes publicadas de su rendimiento.

### Redes sociales: epitweetr

El ECDC desarrolló **epitweetr**, una herramienta de código abierto que vigilaba mensajes de Twitter por tema e idioma y avisaba de aumentos inusuales usando un algoritmo estadístico de detección de anomalías. En su evaluación (Espinosa y colaboradores, *Eurosurveillance*, 2022) fue más sensible que la vigilancia manual de Twitter (**78,6 % frente a 47,9 %**) pero con menor valor predictivo positivo (**74,6 % frente a 97,9 %**), y su geolocalización acertaba el país solo en torno al 30 % de las veces: el intercambio clásico entre detectar más y generar más ruido. Hay además un problema de fondo: cuando la red social restringió en 2023 el acceso gratuito a sus datos, las herramientas de este tipo quedaron comprometidas. **Un sistema de vigilancia no puede depender de una sola plataforma privada.**

### Vigilancia sindrómica y aguas residuales

Los sistemas de [vigilancia sindrómica](../../vigilancia-y-control/vigilancia-sindromica-y-centinela/) (urgencias, llamadas a teléfonos sanitarios, ventas de fármacos) llevan décadas usando algoritmos estadísticos de detección de aberraciones, como el de Farrington, que usan el UKHSA y otros organismos europeos. El aprendizaje automático se está probando para combinar varias fuentes y para clasificar el texto libre del motivo de consulta en urgencias, aunque con frecuencia no supera claramente a los métodos clásicos bien calibrados.

## Ventajas frente a los métodos clásicos

- **Rapidez**: las noticias locales suelen aparecer antes que la notificación oficial, sobre todo donde los sistemas de salud son débiles.
- **Cobertura lingüística**: la traducción automática permite seguir fuentes en decenas de idiomas que ningún equipo podría leer.
- **Capacidad**: se procesan cientos de miles de documentos al día.
- **Visión de [Una sola salud](../../vigilancia-y-control/una-sola-salud/)**: pueden incorporarse señales de sanidad animal, medio ambiente y alimentos.

## Límites, sesgos y errores frecuentes

- **Falsos positivos y fatiga de alertas**: demasiadas señales irrelevantes hacen que los equipos dejen de prestar atención.
- **Sesgo de publicación y de idioma**: lo que no sale en medios digitales, o sale en lenguas mal cubiertas, no existe para el sistema. Las zonas con menos prensa y conectividad, que suelen ser las más vulnerables, quedan peor vigiladas.
- **Desplazamiento de los datos**: cambian los medios, las redes sociales y el vocabulario (por ejemplo, el nombre de una enfermedad nueva), y el clasificador pierde rendimiento.
- **Desinformación**: los rumores y las noticias falsas también generan señales; la verificación es imprescindible (ver [comunicación de riesgos](../../vigilancia-y-control/comunicacion-de-riesgos/)).
- **Opacidad**: si no se sabe por qué un sistema prioriza una señal, es difícil auditarlo.
- **Falta de evaluación**: hay muchas descripciones de sistemas y pocos estudios que midan, con un patrón de referencia, cuántos eventos detectan, cuántos pierden y con qué antelación.

## Cómo leer críticamente un estudio de vigilancia con IA

1. ¿Contra qué **patrón de referencia** se comparó (lista oficial de brotes, notificaciones del Reglamento Sanitario Internacional)?
2. ¿Se mide la **antelación** frente a la fuente oficial, y se distingue si la señal era independiente o una noticia sobre el anuncio oficial?
3. ¿Se informa de **cuántas alertas** tuvo que revisar el equipo por cada evento verdadero (equivalente al valor predictivo positivo)?
4. ¿Se evaluó de forma **prospectiva** o solo reconstruyendo eventos pasados (retrospectiva), donde ya se sabe qué buscar?
5. ¿Cómo funciona en **idiomas y regiones** distintas de las de desarrollo?
6. ¿Qué hace el sistema cuando cambian las fuentes de datos?
6. ¿Cómo se integra en el circuito de [investigación de un brote](../../vigilancia-y-control/investigacion-de-un-brote-paso-a-paso/) y de respuesta?

## Situación en España y Europa

- **Reglamento Sanitario Internacional**: sus enmiendas de 2024 entraron en vigor en septiembre de 2025 y refuerzan la vigilancia y la notificación de eventos (ver [Reglamento Sanitario Internacional](../../vigilancia-y-control/reglamento-sanitario-internacional/)).
- **ECDC**: realiza inteligencia epidémica diaria con fuentes abiertas, incluida EIOS, y publica semanalmente su informe de amenazas de enfermedades transmisibles (*Communicable Disease Threats Report*).
- **España**: la [RENAVE](../../guias-y-recursos/centro-nacional-de-epidemiologia-y-renave/) y el Centro de Coordinación de Alertas y Emergencias Sanitarias (CCAES) del Ministerio de Sanidad integran la vigilancia basada en indicadores y en eventos. La incorporación de herramientas de IA en estos circuitos está en fase de desarrollo y no hay, que sepamos, evaluaciones publicadas.
- **Reglamento europeo de IA**: obliga a la transparencia y a la supervisión humana de los sistemas de alto riesgo; la vigilancia de salud pública debe documentar cómo se usan los algoritmos. Ver [regulación y ética de la IA en salud](../regulacion-y-etica-de-la-ia-en-salud/).

## Qué falta por saber

- Cuánta **antelación real** aportan estos sistemas frente a la notificación oficial, medida de forma prospectiva y en distintos contextos.
- Si los grandes modelos de lenguaje **mejoran la detección** o solo el resumen de lo ya detectado.
- Cómo evitar que la vigilancia digital **deje atrás** a las regiones con menos conectividad.
- Cómo combinar señales de texto, aguas residuales y [vigilancia genómica](../../vigilancia-y-control/vigilancia-genomica/) en un solo sistema de alerta.

## Preguntas de examen

**1. ¿Qué diferencia hay entre vigilancia basada en indicadores y basada en eventos?**
La primera analiza datos estructurados que llegan de forma sistemática (casos notificados, tasas); la segunda capta información no estructurada sobre sucesos inusuales (noticias, rumores, comunicados). La IA se usa sobre todo en la segunda.

**2. Un sistema automático genera 1.000 alertas al mes y solo 10 corresponden a eventos reales. ¿Qué medida resume este problema?**
Un valor predictivo positivo del 1 %: por cada evento verdadero hay que revisar 100 alertas, con riesgo de fatiga.

**3. ¿Detectó HealthMap el brote de ébola de 2014 antes que nadie?**
No exactamente: recogió noticias de avisos locales nueve días antes del anuncio de la OMS. Su valor fue hacer visible antes la señal en el ámbito internacional, no descubrir el brote.

## Fuentes

1. Organización Mundial de la Salud. *WHO upgrades its public health intelligence system to boost global health security* (EIOS 2.0). Nota de prensa, octubre de 2025. who.int
2. Boston University Center on Emerging Infectious Diseases. [Infectious disease surveillance platform BEACON launches as a new open-source global resource](https://www.bu.edu/ceid/2025/04/23/press-release-infectious-disease-surveillance-platform-beacon-launches-as-a-new-open-source-global-resource). Abril de 2025.
3. Brownstein JS, Freifeld CC, Madoff LC. Digital disease detection: harnessing the web for public health surveillance. *N Engl J Med*. 2009;360(21):2153-2157.
4. Espinosa L, et al. Epitweetr: early warning of public health threats using Twitter data. *Euro Surveill*. 2022;27(39):2200177.
5. Noufaily A, Enki DG, Farrington P, et al. An improved algorithm for outbreak detection in multiple surveillance systems. *Stat Med*. 2013;32(7):1206-1222.
6. Organización Mundial de la Salud. *Reglamento Sanitario Internacional (2005)* y enmiendas adoptadas por la 77.ª Asamblea Mundial de la Salud (2024), en vigor desde septiembre de 2025.
7. European Centre for Disease Prevention and Control. *Communicable Disease Threats Report*. Estocolmo: ECDC; informes semanales de 2025-2026.
8. Reglamento (UE) 2024/1689 del Parlamento Europeo y del Consejo, de 13 de junio de 2024, de inteligencia artificial. *Diario Oficial de la Unión Europea*. 2024.
