# Guía de redacción de Epidemiopedia

Epidemiopedia (epidemiopedia.com) es una enciclopedia divulgativa de **epidemiología y salud pública**: los conceptos y métodos para medir la salud y la enfermedad en poblaciones, las grandes enfermedades transmisibles y no transmisibles vistas desde la población (quién enferma, cuánto, dónde, cómo se transmite, cómo se previene y cómo se controla), los brotes y pandemias de la historia, la vigilancia, las vacunas, la prevención y los cribados, las calculadoras, las guías y los organismos, las novedades y los personajes. Es gemela de Rheumatopedia, Microbiolopedia, Gastroenteropedia, Pulmonopedia, Cardiolopedia, Neurolopedia y Hormonapedia. Autor: **Alejandro Rosàs, médico de familia y especialista en Medicina Preventiva y Salud Pública** (es su especialidad: escribe con la voz de un salubrista con experiencia clínica). Público: estudiantes de medicina, enfermería y ciencias de la salud, residentes (MIR/EIR de Medicina Preventiva y Medicina Familiar), profesionales de atención primaria, periodistas y ciudadanos curiosos; lenguaje claro pero riguroso, sin infantilizar. Castellano de España. Hoy es **3 de diciembre de 2026**.

Lema: «Contar bien para proteger a todos.» Ideas que la web repite y que las fichas deben respetar: **correlación no es causalidad**; **un riesgo relativo sin el riesgo absoluto no informa**; **una prueba positiva en una población de baja prevalencia es a menudo un falso positivo**; **la prevención que funciona a escala poblacional casi nunca se ve en el individuo** (paradoja de Rose); los datos llevan siempre su **año, su fuente y su denominador**; las cifras de una epidemia en curso cambian y hay que consultar la fuente oficial.

**Textos propios.** Redacta de cero; no copies ni parafrasees textos de ninguna web.

El catálogo completo de fichas (sección, número, slugs, títulos, grupos e imagen) está en `/home/user/work/epi/CATALOGO.txt`. Úsalo para los enlaces internos: **solo enlaza a fichas que estén en el catálogo**.

Modelos reales del formato, de la web gemela Pulmonopedia (léelos antes de empezar: el tono, la densidad de datos y la estructura son el modelo; el contenido debe ser nuevo, de epidemiología):
- Enfermedad: `/home/user/work/epi/tools/EJEMPLO-pulmo-enfermedad.md` (y su versión inglesa `EJEMPLO-pulmo-enfermedad-EN.md`)
- Concepto o método (equivale a la «prueba diagnóstica» de las gemelas): `tools/EJEMPLO-pulmo-prueba.md`
- Guía: `tools/EJEMPLO-pulmo-guia.md`
- Novedad: `tools/EJEMPLO-pulmo-novedad.md`
- Personaje: `tools/EJEMPLO-pulmo-personaje.md`

## Secciones

| ES | EN | Qué contiene |
|---|---|---|
| conceptos-y-metodos | methods | Medidas de frecuencia y asociación, diseños de estudio, sesgos, causalidad, cribado, dinámica de las infecciones |
| enfermedades | diseases | 58 enfermedades y problemas de salud pública, **vistos desde la epidemiología** |
| brotes-y-pandemias | outbreaks | Brotes y pandemias históricas: qué pasó, cómo se investigó, qué cambió |
| vigilancia-y-control | surveillance | Sistemas de vigilancia, investigación de brotes, medidas de control, organización internacional |
| vacunas | vaccines | Cómo funcionan, calendarios, vacunas concretas, reticencia |
| prevencion-y-salud-publica | prevention | Niveles de prevención, cribados poblacionales, desigualdades, políticas |
| calculadoras | calculators | Explicación del cálculo + calculadora interactiva (la parte interactiva la añade el generador) |
| guias-y-recursos | guidelines | Guías de publicación (STROBE, CONSORT…) y organismos/fuentes de datos |
| novedades | advances | Avances recientes con sus estudios |
| ia-en-epidemiologia | ai-in-epidemiology | Uso de la inteligencia artificial en los estudios epidemiológicos y en salud pública |
| personajes | people | Pioneros de la epidemiología y la salud pública |
| preguntas-frecuentes | faq | Dudas habituales |

## Dónde se guarda cada ficha

- Castellano: `/home/user/work/epi/src/es/<sección ES>/<nº>-<slug ES>.md`
- Inglés: `/home/user/work/epi/src/en/<sección EN>/<nº>-<slug EN>.md` (mismo número que la española: así se emparejan).

Ejemplo: `src/es/enfermedades/01-gripe.md` y `src/en/diseases/01-influenza.md`.

Crea las carpetas si no existen. No toques ningún otro archivo. No ejecutes el generador (`build.py`) ni uses `/mnt/project-files`.

## Cabecera (front matter)

Exactamente así, una clave por línea, sin comillas, sin líneas en blanco dentro (el valor puede contener «:»):

```
---
title: Gripe
desc: Una o dos frases (máx. ~260 caracteres) que resumen la ficha; salen en las tarjetas, en Google y en el buscador.
img: enferm-gripe
img_alt: Texto alternativo breve de la imagen
img_pie: Pie de foto de una frase, genérico.
health: si
grupo: Respiratorias y de transmisión aérea
rel: vacunas/vacuna-de-la-gripe, conceptos-y-metodos/exceso-de-mortalidad, brotes-y-pandemias/gripe-de-1918, vigilancia-y-control/vigilancia-sindromica-y-centinela
---
```

- `title`: el del catálogo (puedes acortarlo ligeramente si es muy largo).
- `img`: la clave de imagen del catálogo, tal cual.
- `img_pie` y `img_alt`: genéricos y prudentes.
- `health: si` en todas las fichas, salvo personajes.
- `grupo`: el del catálogo, en el idioma de la ficha.
- `rel`: 3 a 6 fichas relacionadas, siempre con la **ruta española** `sección-es/slug-es`, también en las fichas inglesas.
- Personajes: en vez de `img_alt`/`img_pie`/`health`, usan `vida` (p. ej. `1813–1858`), `pais`, `campo`, `aporte` (una frase corta), `premio` (o `—`) e `img`. Mira el ejemplo de personaje.

## Recuadro «En resumen» (obligatorio en enfermedades, brotes y novedades; recomendable en el resto)

Justo después de la cabecera, antes del primer `##`:

```
**En resumen**

- **Qué es:** …
- **Cuánto pesa:** … (cifra clave con año y fuente)
- **Cómo se transmite / factores de riesgo:** …
- **Cómo se previene y controla:** …
```

En inglés: `**In brief**` con `What it is`, `How big the problem is`, `How it spreads / risk factors`, `How it is prevented and controlled`. En conceptos y métodos: Qué mide · Cómo se calcula · Cómo se interpreta · Errores frecuentes. En brotes: Qué pasó · Cuándo y dónde · Cómo se investigó · Qué cambió. En vigilancia, vacunas y prevención: Qué es · Para qué sirve · Cómo funciona · Límites. En novedades: Qué es · Qué ha demostrado · Estado actual · Qué falta por saber. En calculadoras: Para qué sirve · Qué datos necesitas · Cómo leer el resultado · Cuidado con.

## Enlaces internos

- Dentro del cuerpo, enlaza con rutas relativas a la **versión española**, también en las fichas inglesas (el generador las convierte):
  - a otra ficha de la misma sección: `[hepatitis C](../hepatitis-c/)`
  - a otra sección: `[odds ratio](../../conceptos-y-metodos/odds-ratio/)`
- Pon entre 8 y 18 enlaces internos por ficha, en el texto, donde ayuden al lector. Nunca a fichas que no existan en el catálogo.
- Conecta siempre: **enfermedad ↔ concepto/método ↔ brote histórico ↔ vigilancia ↔ vacuna/prevención ↔ calculadora ↔ personaje**. Por ejemplo, la ficha de cólera enlaza a John Snow, al brote de Broad Street, a la curva epidémica y a la investigación de un brote; la de riesgo relativo enlaza a la calculadora 2×2 y a la ficha de tabaquismo (Doll y Hill).
- **No** pongas enlaces a Medicapedia, Microbiolopedia ni Farmacos.ai: el generador añade esos recuadros solo.
- Enlaces externos solo a fuentes fiables: OMS/WHO, ECDC, CDC, Ministerio de Sanidad, Centro Nacional de Epidemiología (ISCIII) y RENAVE, INE, Our World in Data, IHME/GBD, UNAIDS, Gavi, EMA, AEMPS, NICE, UKHSA, Cochrane, PubMed, DOI, EQUATOR Network, CDC MMWR, Eurosurveillance, BMJ, Lancet, NEJM.

## Estructura y extensión

Usa `##` para secciones y `###` para subsecciones. Tablas en Markdown cuando ayuden (cifras por región y año, comparaciones de diseños, fórmulas con ejemplo numérico, calendarios, cronologías). Negritas para las ideas clave. La última sección es siempre `## Fuentes` (en inglés `## Sources`), una lista numerada.

Cajas destacadas: un párrafo que empiece por `**Señales de alarma**`, `**Acude a urgencias**`, `**Importante**` o `**Cuidado con la interpretación**` (en inglés `**Warning signs**`, `**Act immediately**`, `**Important**`) se muestra como recuadro de aviso. En enfermedades, incluye cuándo consultar y cuándo llamar al **112** si hay urgencias reales (dificultad para respirar, rigidez de nuca con fiebre, manchas que no desaparecen al presionar, fiebre tras viajar a zona de malaria, deshidratación grave).

**Fórmulas y ejemplos numéricos.** En conceptos, métodos y calculadoras, explica cada medida con su fórmula en texto plano o tabla (por ejemplo `RR = [a/(a+b)] / [c/(c+d)]`) y **un ejemplo numérico inventado, marcado como «ejemplo»**, resuelto paso a paso. No uses LaTeX.

Alex quiere el contenido **amplio y profundo**. Extensión de la ficha española (la inglesa, equivalente y completa, no un resumen):

- **Enfermedades: 1.600-2.400 palabras.** En resumen · Qué es (breve: agente o causa, clínica en dos párrafos, sin convertirlo en ficha clínica) · En cifras (**mundo, Europa y España**, con año y fuente: OMS, ECDC, CNE/RENAVE, INE, GBD) · Cómo se transmite o factores de riesgo (cadena epidemiológica: agente, reservorio, puerta de salida, transmisión, puerta de entrada, huésped; o factores de riesgo con su riesgo relativo) · Quién enferma más (edad, sexo, desigualdades, territorios) · Vigilancia (si es de declaración obligatoria en España, definición de caso, cómo se notifica) · Prevención y control (vacunas, medidas, cribado, políticas) con su eficacia · Brotes y epidemias destacadas · Tendencias y retos actuales · Señales de alarma / cuándo consultar · Mitos y realidades · Fuentes.
- **Conceptos y métodos: 1.300-2.100 palabras.** Muy didácticos: definición, fórmula, **ejemplo numérico resuelto**, cómo se interpreta (tabla), errores frecuentes de interpretación (también en prensa), relación con otras medidas, ejemplo histórico o real con su fuente, preguntas de examen típicas (2-3, con respuesta).
- **Brotes y pandemias: 1.300-2.100 palabras.** En resumen · Contexto · Cronología (tabla) · Cifras (casos, muertes, con la incertidumbre de las estimaciones) · Cómo se investigó (hipótesis, estudio, hallazgo) · Respuesta y medidas · Qué cambió en salud pública · Lecciones para hoy · Mitos · Fuentes.
- **Vigilancia, vacunas y prevención: 1.100-1.900 palabras.** Qué es · Cómo funciona (pasos, tabla) · Ejemplos reales en España y en el mundo · Eficacia y límites (con cifras) · Situación actual (calendarios del Consejo Interterritorial 2026 cuando aplique) · Debates y errores frecuentes · Fuentes.
- **Calculadoras: 700-1.100 palabras.** Para qué sirve · Fórmulas · Datos que necesitas · Ejemplo resuelto · Cómo leer el resultado · Limitaciones. No escribas código: el generador añade el widget.
- **Guías y recursos: 900-1.500 palabras.** Qué es, quién lo publica, edición vigente y año, qué contiene (lista de ítems principales en tabla cuando sea una guía de publicación), cómo usarlo, enlaces oficiales.
- **Novedades: 1.000-1.600 palabras.** Qué es · Estudios clave (nombre, año, revista, población, resultado con cifras) · Estado actual (aprobaciones, recomendaciones de la OMS/ECDC/Ministerio) **solo con lo que sepas con seguridad**, con mes y año · Para quién · Límites y dudas · Qué falta por saber · Fuentes.
- **IA en epidemiología: 1.400-2.100 palabras.** Pedida por Alex el 5/12/2026. En resumen (Qué es · Para qué sirve en epidemiología · Ejemplo real · Límites) · Qué es y cómo funciona, explicado sin jerga para un epidemiólogo o estudiante sin formación en informática (con un ejemplo concreto y, si ayuda, una tabla comparativa) · Estudios y aplicaciones reales (nombre del estudio o sistema, año, revista u organismo, población, resultado con cifras) · Ventajas frente a los métodos clásicos · Límites, sesgos y errores frecuentes (sobreajuste, fuga de datos, falta de validación externa, opacidad, desplazamiento de los datos) · Cómo leer críticamente un estudio que usa IA (lista de comprobación) · Situación en España y Europa cuando aplique (Reglamento europeo de IA, Espacio Europeo de Datos Sanitarios, AEMPS, ISCIII) · Qué falta por saber · 2-3 preguntas de examen con respuesta · Fuentes. Nada de promesas exageradas: distingue lo demostrado en estudios prospectivos de lo que solo se ha probado en datos retrospectivos.
- **Personajes: 700-1.100 palabras.** Quién fue · Su gran aportación (contexto científico) · Otras aportaciones · Anécdotas verificadas (y mitos desmontados, p. ej. la manivela de la bomba de Broad Street) · Su legado hoy (enlazando a las fichas) · Fuentes.
- **Preguntas frecuentes: 600-1.000 palabras**, empezando por la respuesta corta.

## Rigor: fuentes actuales (2024-2026)

**Cada ficha (salvo personajes) debe citar al menos dos fuentes de 2024, 2025 o 2026.** Usa la búsqueda web con moderación (unas 3-6 búsquedas por ficha como máximo) para comprobar cifras recientes (informes de la OMS, ECDC, CNE/RENAVE) y lo que dudes. Si no puedes comprobar algo, no lo inventes: cítalo de forma menos detallada o quítalo.

Referencias de partida (comprueba la edición vigente):
- **Métodos:** Rothman, Greenland y Lash, *Modern Epidemiology* (4.ª ed., 2021); Gordis *Epidemiology* (7.ª ed., Celentano y Szklo, 2024); *A Dictionary of Epidemiology* (Porta, 6.ª ed., 2014); Hernán y Robins, *Causal Inference: What If* (2020/2024); manual de epidemiología de campo del ECDC (Field Epidemiology Manual, wiki) y CDC *Principles of Epidemiology in Public Health Practice*; GRADE Handbook.
- **Datos mundiales:** OMS (World Health Statistics 2025, Global TB Report 2025, World Malaria Report 2025, informes de VIH), UNAIDS 2025, GBD 2021/2023 (Lancet 2024-2025), Our World in Data.
- **Europa:** ECDC (Annual Epidemiological Reports, Communicable Disease Threats Reports, informes de resistencias EARS-Net), Eurosurveillance.
- **España:** Centro Nacional de Epidemiología (ISCIII) y RENAVE (informes anuales de EDO, SiVIRA para gripe, COVID-19 y VRS), Ministerio de Sanidad (calendario común de vacunación a lo largo de toda la vida 2026, Ponencia de Programa y Registro de Vacunaciones), INE (defunciones según causa de muerte, 2024 publicada en 2025), Plan Nacional frente a la Resistencia a los Antibióticos (PRAN), Estrategia de Salud Pública 2022.
- **Reglamento:** Reglamento Sanitario Internacional (2005) y enmiendas de 2024 (en vigor desde septiembre de 2025); Acuerdo de la OMS sobre Pandemias (adoptado en la Asamblea Mundial de la Salud de mayo de 2025; comprueba su estado).
- Cifras con su fuente y año en el propio texto. No inventes cifras, estudios, DOI ni URL. Si no estás seguro del DOI, cita sin DOI. Es preferible una cita menos detallada que una inventada.
- Distingue claramente lo establecido, lo que está en investigación y lo que es desinformación (antivacunas, «curas» milagro, conspiraciones).
- Nunca des consejo médico individual. Emergencias: **112** en España (en inglés: «112 in Europe, or your local emergency number»).
- Lenguaje respetuoso y sin estigma: «persona con VIH», «persona que se inyecta drogas», evita «víctima», «portador» cuando no proceda, «grupo de riesgo» (prefiere «conductas o situaciones de riesgo»).
- Términos: OMS (WHO), ECDC, CDC, CNE, RENAVE, EDO (notifiable disease), RR, OR, HR, IC 95 % (95% CI), AVAD (DALY), AVP, VPP/VPN (PPV/NPV), R0 y Rt.
- Inglés: británico (oedema, haemorrhage, anaemia, paediatric, tumour, centre, immunisation, programme), mismo contenido y profundidad que la española, adaptando lo que sea solo de España (menciona la cifra española y añade, si la sabes, la del Reino Unido, con UKHSA/NHS/ONS).

## Imágenes

No hace falta buscar imágenes. Deja `img_alt` e `img_pie` genéricos.

## Al terminar

Ejecuta `python3 /home/user/work/epi/tools/check.py <tus archivos .md>`: comprueba la pareja ES/EN, la cabecera, que todos los enlaces `../` apuntan a slugs del catálogo, el recuadro «En resumen» y que la ficha termina con `## Fuentes` / `## Sources`, y cuenta las palabras. Corrige lo que señale. Responde con una lista breve de los archivos creados, el número de palabras de cada ficha española y cualquier dato que no pudiste verificar.

## Nota de Alex (5 de diciembre de 2026)

Alex pide que las fichas de enfermedades sean **muy amplias y científicas**, con **fuentes recientes, fiables y contrastadas** (OMS, ECDC, CDC, CNE/RENAVE, INE, GBD, REDECAN/SEOM para cáncer, revistas revisadas por pares). Apunta a la parte alta del rango de extensión (2.000-2.400 palabras en enfermedades).
