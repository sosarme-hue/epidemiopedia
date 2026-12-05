---
title: La curva epidémica
desc: Un histograma de casos según la fecha de inicio de síntomas que cuenta la historia de un brote: si la fuente fue puntual, continua o de persona a persona, cuándo ocurrió la exposición y si las medidas funcionan. Cómo se construye, cómo se lee, ejemplo resuelto y errores frecuentes.
img: vigila-la-curva-epidemica
img_alt: Curva epidémica de un brote de Salmonella
img_pie: La forma de la curva epidémica orienta sobre el tipo de fuente y el momento de la exposición.
health: si
grupo: Responder a un brote
rel: vigilancia-y-control/investigacion-de-un-brote-paso-a-paso, conceptos-y-metodos/periodo-de-incubacion-e-intervalo-serial, conceptos-y-metodos/numero-reproductivo-basico-y-efectivo, brotes-y-pandemias/el-colera-de-broad-street-1854, calculadoras/simulador-sir-de-una-epidemia, conceptos-y-metodos/modelos-epidemiologicos
---
**En resumen**

- **Qué es:** Un **histograma** que representa el número de casos de un brote (eje vertical) según su **fecha u hora de inicio de síntomas** (eje horizontal). Es la herramienta descriptiva más útil de una investigación.
- **Para qué sirve:** Saber en qué momento está el brote, deducir el **tipo de fuente** (común puntual, común continua, propagada o mixta), estimar **cuándo se produjo la exposición**, detectar casos atípicos y comprobar si las medidas de control funcionan.
- **Cómo funciona:** Se cuentan los casos por intervalo de tiempo, con barras contiguas y una anchura de intervalo de aproximadamente **un cuarto a un tercio del periodo de incubación medio**; se interpreta junto con el periodo de incubación conocido de la enfermedad.
- **Límites:** Los últimos días siempre parecen bajar por el **retraso en la notificación**; las fechas de notificación o de diagnóstico distorsionan la forma; con pocos casos la forma es ambigua.

## Qué es

La curva epidémica responde a la pregunta **«¿cuándo?»** de la epidemiología descriptiva (tiempo, lugar y persona). Es el paso 6 de la [investigación de un brote](../investigacion-de-un-brote-paso-a-paso/) y suele dibujarse desde el primer día, porque su forma orienta las hipótesis antes de tener ningún resultado de laboratorio.

No es un gráfico de líneas, sino un **histograma**: cada caso ocupa un cuadrado o una porción de barra, y las barras se tocan porque el tiempo es continuo. Se pueden colorear las barras por categoría (confirmado/probable, grupo de edad, lugar, caso primario o secundario) para añadir información sin perder la forma.

## Cómo funciona

### Cómo se construye

| Paso | Qué hacer | Consejo |
|---|---|---|
| 1. Elegir la fecha | **Fecha (u hora) de inicio de síntomas** | Si no se sabe, usar la de toma de muestra o de diagnóstico y decirlo |
| 2. Elegir el intervalo | Horas, días o semanas | Aproximadamente 1/4 a 1/3 del periodo de incubación medio |
| 3. Dejar márgenes | Incluir intervalos sin casos antes y después | Permite ver casos de fondo y el final del brote |
| 4. Marcar hitos | Exposición sospechada, medidas de control, cambio de definición de caso | Con flechas o líneas verticales |
| 5. Titular y etiquetar | Qué enfermedad, dónde, cuándo, qué fecha se usa, n total | Una curva sin leyenda no informa |

Para el [norovirus](../../enfermedades/norovirus/), con incubación de 12-48 horas, se usan intervalos de 6 u 8 horas; para la [hepatitis A](../../enfermedades/hepatitis-a/), con incubación media de unas cuatro semanas, intervalos de una semana; para el [sarampión](../../enfermedades/sarampion/), de unos días.

### Cómo se lee: los patrones principales

| Patrón | Forma típica | Ejemplo |
|---|---|---|
| **Fuente común puntual** | Subida brusca y bajada algo más lenta; todos los casos dentro de **un periodo de incubación** | Comida de una boda, un banquete |
| **Fuente común continua** | Meseta irregular que dura mientras persiste la exposición y cae al eliminarla | Agua contaminada durante semanas, un lote distribuido poco a poco |
| **Fuente intermitente** | Picos irregulares separados | Fallos repetidos de cloración |
| **Propagada (persona a persona)** | Ondas sucesivas separadas por **un intervalo serial**, cada vez más altas mientras R sea mayor que 1 | [Sarampión](../../enfermedades/sarampion/) en una escuela, [tos ferina](../../enfermedades/tos-ferina/) |
| **Mixta** | Pico de fuente común seguido de casos secundarios | Norovirus en un crucero o una residencia |

Las ondas de un brote propagado se separan aproximadamente por el [intervalo serial](../../conceptos-y-metodos/periodo-de-incubacion-e-intervalo-serial/): en el sarampión, unos 11-12 días. Si la epidemia es grande, las ondas se funden y la curva toma la forma suave de los [modelos SIR](../../conceptos-y-metodos/modelos-epidemiologicos/), que puedes explorar en el [simulador SIR](../../calculadoras/simulador-sir-de-una-epidemia/).

### Ejemplo resuelto: estimar el momento de la exposición

**Ejemplo (datos inventados):** un brote de hepatitis A en una ciudad. El primer caso empezó con síntomas el **25 de mayo**, el último el **20 de junio** y el pico fue el **8 de junio**. El periodo de incubación de la hepatitis A va de **15 a 50 días**, con una media de unos **28 días**.

1. **Método del pico:** pico − incubación media = 8 de junio − 28 días = **11 de mayo**.
2. **Método de los extremos:**
   - Último caso − incubación máxima = 20 de junio − 50 días = **1 de mayo** (la exposición no pudo ser antes).
   - Primer caso − incubación mínima = 25 de mayo − 15 días = **10 de mayo** (la exposición no pudo ser después).
3. **Conclusión:** la exposición más probable ocurrió entre el **1 y el 11 de mayo**. Los investigadores preguntarán qué comieron o hicieron los casos en esas fechas (por ejemplo, un lote de frutos rojos congelados o un evento concreto).
4. Como todos los casos caben en un periodo de incubación (27 días entre el primero y el último, menos que la diferencia de 35 días entre máximo y mínimo), la curva es compatible con una **fuente común puntual**.

Si apareciera un caso el 15 de julio, más allá de la incubación máxima desde la ventana de exposición, sería probablemente un **caso secundario** (contagio de un caso primario) o un caso no relacionado.

### Ver si las medidas funcionan

En una fuente continua, la curva debería empezar a bajar **un periodo de incubación después** de retirar la fuente. Es la lógica, a menudo malinterpretada, de la bomba de Broad Street: la epidemia de cólera ya descendía cuando [John Snow](../../personajes/john-snow/) consiguió que se retirara la manivela, en buena parte porque mucha gente había huido o enfermado; la medida evitó probablemente un rebrote, pero la curva muestra que no fue la causa del descenso (ver [el cólera de Broad Street](../../brotes-y-pandemias/el-colera-de-broad-street-1854/)).

## Ejemplos reales en España y en el mundo

- **COVID-19 en España, 2020.** La RENAVE publicó curvas por fecha de inicio de síntomas y por fecha de notificación; las segundas mostraban caídas los fines de semana y picos los lunes que eran artefactos administrativos, no cambios reales en la transmisión (ver [pandemia de COVID-19](../../brotes-y-pandemias/pandemia-de-covid-19/)).
- **Gripe estacional.** Las curvas semanales de tasas de [gripe](../../enfermedades/gripe/) del SiVIRA son curvas epidémicas a escala poblacional, con umbrales de intensidad.
- **Sarampión en Europa.** El ECDC informó de **9.603 casos de sarampión** en 30 países de la UE/EEE entre noviembre de 2024 y octubre de 2025; sus informes mensuales muestran curvas por mes de inicio y por país.
- **Brotes alimentarios.** Los informes de evaluación rápida del ECDC y la EFSA incluyen curvas por semana de aislamiento cuando la fecha de síntomas no está disponible, y lo advierten.

## Eficacia y límites

| Problema | Qué produce | Solución |
|---|---|---|
| Retraso de notificación | Falsa bajada en los últimos días | Sombrear el periodo incompleto; *nowcasting* |
| Fecha equivocada | Curvas desplazadas o deformadas | Usar inicio de síntomas siempre que sea posible |
| Intervalo mal elegido | Demasiado ancho oculta la forma; demasiado estrecho la fragmenta | Regla de 1/4 a 1/3 de la incubación |
| Pocos casos | Forma ambigua | Combinar con entrevistas y laboratorio |
| Cambios en las pruebas | Más pruebas = más casos aparentes | Mirar también positividad y hospitalizaciones |

**Cuidado con la interpretación:** una curva que «baja» en los últimos días de un informe casi siempre está **incompleta**. Antes de anunciar que una epidemia ha llegado al pico, conviene esperar a que se consoliden los datos o usar métodos de *nowcasting*, que estiman los casos aún no notificados. También es engañoso comparar curvas de países con distinta capacidad de diagnóstico: lo correcto es comparar [tasas](../../conceptos-y-metodos/incidencia-y-prevalencia/), no números absolutos.

## Situación actual

Las curvas epidémicas se publican hoy en paneles interactivos que se actualizan a diario, se combinan con la [vigilancia de aguas residuales](../vigilancia-de-aguas-residuales/) (que no depende de que la gente consulte) y se estratifican por variante gracias a la [vigilancia genómica](../vigilancia-genomica/). Los métodos de *nowcasting* y la estimación del [número reproductivo efectivo (Rt)](../../conceptos-y-metodos/numero-reproductivo-basico-y-efectivo/) a partir de la curva, muy desarrollados durante la COVID-19, forman ya parte del trabajo habitual de muchos centros de salud pública.

## Debates y errores frecuentes

- **Usar barras separadas o una línea.** Con pocos casos, la línea sugiere una continuidad que no existe; el histograma es la norma.
- **Escala logarítmica sin avisar.** Útil para ver el crecimiento exponencial, pero engaña a quien no la reconoce.
- **Confundir casos acumulados con casos nuevos.** Una curva acumulada nunca baja, aunque la epidemia termine.
- **Leer la forma sin conocer la incubación.** Sin el periodo de incubación no se puede distinguir una fuente continua de una transmisión propagada.

## Fuentes

1. Centers for Disease Control and Prevention. *Principles of Epidemiology in Public Health Practice*. 3.ª ed. Atlanta: CDC; 2012. Lección 6.
2. European Centre for Disease Prevention and Control. *Field Epidemiology Manual (FEM wiki)*: epidemic curves. Estocolmo: ECDC; consultado en 2026.
3. European Centre for Disease Prevention and Control. *Measles and rubella monthly monitoring*. Estocolmo: ECDC; diciembre de 2025.
4. European Food Safety Authority, European Centre for Disease Prevention and Control. The European Union One Health 2024 Zoonoses Report. *EFSA Journal*. 2025. doi:10.2903/j.efsa.2025.9759
5. Celentano DD, Szklo M. *Gordis Epidemiology*. 7.ª ed. Filadelfia: Elsevier; 2024.
6. Rasmussen SA, Goodman RA, eds. *The CDC Field Epidemiology Manual*. Nueva York: Oxford University Press; 2019.
7. Centro Nacional de Epidemiología (ISCIII). *Informes de la Red Nacional de Vigilancia Epidemiológica sobre COVID-19*. Madrid: ISCIII; 2020-2022.
