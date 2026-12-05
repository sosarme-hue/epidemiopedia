---
title: Correlación no es causalidad
desc: Que dos cosas varíen a la vez no significa que una cause la otra. Qué es una correlación, cómo se calcula el coeficiente r, las cinco explicaciones alternativas (azar, sesgo, confusión, causalidad inversa y falacia ecológica) y cómo se llega a una conclusión causal.
img: concep-correlacion-no-es-causalida
img_alt: Nido de cigüeñas sobre un tejado
img_pie: Una nube de puntos alineada muestra que dos variables se mueven juntas, no por qué lo hacen.
health: si
grupo: Errores y validez
rel: conceptos-y-metodos/causalidad-y-criterios-de-bradford-hill, conceptos-y-metodos/confusion-y-modificacion-del-efecto, conceptos-y-metodos/estudios-ecologicos, conceptos-y-metodos/ensayos-clinicos-aleatorizados, vacunas/mitos-sobre-las-vacunas
---
**En resumen**

- **Qué mide:** Una **correlación** mide cuánto varían juntas dos variables. **No** dice si una causa la otra.
- **Cómo se calcula:** El coeficiente de Pearson, r = Σ[(x − media x)(y − media y)] / √[Σ(x − media x)² × Σ(y − media y)²], va de −1 a +1; 0 indica ausencia de relación lineal.
- **Cómo se interpreta:** Ante una asociación hay que descartar azar, sesgo, confusión y causalidad inversa antes de hablar de causa; después, valorar la evidencia en conjunto con criterios como los de Bradford Hill.
- **Errores frecuentes:** Titulares del tipo «X reduce el riesgo de Y» a partir de un estudio observacional; aplicar a personas lo que se vio comparando países; confundir una r alta con un efecto importante.

## Qué es una correlación

Dos variables están **correlacionadas** cuando, al aumentar una, la otra tiende a aumentar (correlación positiva) o a disminuir (negativa). En epidemiología hablamos más a menudo de **asociación**: que la frecuencia de un desenlace sea distinta entre expuestos y no expuestos, medida con un [riesgo relativo](../riesgo-relativo/) o una [odds ratio](../odds-ratio/). La idea es la misma: **asociación estadística no equivale a relación causal**.

Es una de las ideas que más repite esta enciclopedia. Casi todas las noticias de salud que acaban desmentidas parten de saltarse este paso.

## Cómo se calcula el coeficiente de correlación (ejemplo inventado)

Durante cuatro meses se registran las ventas de helados (en miles) y los ahogamientos en una provincia costera:

| Mes | Helados (x) | Ahogamientos (y) | x − 2,5 | y − 4,5 | Producto |
|---|---|---|---|---|---|
| Marzo | 1 | 2 | −1,5 | −2,5 | 3,75 |
| Mayo | 2 | 4 | −0,5 | −0,5 | 0,25 |
| Junio | 3 | 5 | 0,5 | 0,5 | 0,25 |
| Agosto | 4 | 7 | 1,5 | 2,5 | 3,75 |

Medias: x = 2,5; y = 4,5.

1. Suma de productos: 3,75 + 0,25 + 0,25 + 3,75 = **8**.
2. Σ(x − media)² = 2,25 + 0,25 + 0,25 + 2,25 = **5**.
3. Σ(y − media)² = 6,25 + 0,25 + 0,25 + 6,25 = **13**.
4. r = 8 / √(5 × 13) = 8 / √65 = 8 / 8,06 = **0,99**.

Una correlación casi perfecta. Y, sin embargo, prohibir los helados no evitaría ningún ahogamiento: las dos variables dependen del **calor** (más baños, más helados). Es un factor de [confusión](../confusion-y-modificacion-del-efecto/). Si comparamos solo días con la misma temperatura, la relación desaparece.

| Valor de r | Lectura habitual |
|---|---|
| 0 | Sin relación lineal (puede haber una no lineal) |
| ±0,1 a ±0,3 | Débil |
| ±0,3 a ±0,7 | Moderada |
| ±0,7 a ±1 | Fuerte |

r² (aquí 0,98) indica la proporción de la variabilidad de y «explicada» estadísticamente por x, no causada por ella.

## Las explicaciones alternativas

Ante una asociación entre A y B, antes de concluir que A causa B hay que descartar:

| Explicación | Qué ocurre | Ejemplo |
|---|---|---|
| **Azar** | La asociación aparece por casualidad, sobre todo si se prueban muchas | Si se prueban 100 relaciones inexistentes, unas 5 saldrán con p < 0,05 |
| **[Sesgo](../sesgos-en-epidemiologia/)** | Error en la selección o en la medición | Sesgo de memoria en casos y controles |
| **[Confusión](../confusion-y-modificacion-del-efecto/)** | Un tercer factor causa A y B | Calor → helados y ahogamientos |
| **Causalidad inversa** | B causa A | Las personas que dejan el alcohol por enfermedad elevan la mortalidad de los «abstemios» |
| **Falacia ecológica** | Lo que vale para grupos no vale para individuos | Países con más chocolate y más premios Nobel |
| **Regresión a la media** | Valores extremos tienden a normalizarse solos | Un fármaco «baja» la tensión de quien se midió en un mal día |

### El chocolate y los premios Nobel

En 2012, el cardiólogo Franz Messerli publicó en el *NEJM*, medio en broma, una correlación fuerte (r cercana a 0,8) entre el consumo de chocolate por habitante y los premios Nobel por habitante de distintos países. Era un ejercicio para ilustrar los peligros de los [estudios ecológicos](../estudios-ecologicos/): la riqueza de un país explica a la vez el chocolate y la investigación, y ningún dato decía si los premiados comían chocolate. En la misma línea, un artículo docente de 2000 mostró que en Europa el número de parejas de cigüeñas se correlacionaba con la natalidad.

### Cuando la causalidad va al revés

Los estudios que encontraban más mortalidad en los abstemios que en los bebedores moderados de [alcohol](../../enfermedades/alcohol/) incluían entre los abstemios a personas que habían dejado de beber **porque ya estaban enfermas** (el «abstemio enfermo»). Algo parecido pasa con el peso: la pérdida de peso por una enfermedad grave hace que la delgadez parezca más peligrosa de lo que es.

## Cuando la correlación sí resultó ser causa

Correlación no es causalidad, pero muchas veces es la **primera pista** de una causa. La de John Snow entre el agua de una compañía y el cólera ([Broad Street, 1854](../../brotes-y-pandemias/el-colera-de-broad-street-1854/)) o la de [Doll y Hill](../../personajes/richard-doll-y-austin-bradford-hill/) entre tabaco y cáncer de pulmón eran asociaciones observacionales. ¿Cómo se pasó de la asociación a la causa?

- Con **diseños mejores**: cohortes prospectivas, [ensayos clínicos aleatorizados](../ensayos-clinicos-aleatorizados/) cuando es ético, experimentos naturales.
- Con la valoración del **conjunto de la evidencia** mediante los [criterios de Bradford Hill](../causalidad-y-criterios-de-bradford-hill/) (1965): fuerza, consistencia, temporalidad, gradiente dosis-respuesta, plausibilidad, coherencia, experimento, analogía y especificidad. Solo la **temporalidad** (la causa precede al efecto) es imprescindible.
- Con métodos de **inferencia causal**: diagramas causales, emulación de ensayos diana (guía TARGET, 2025), variables instrumentales y **aleatorización mendeliana**, que usa variantes genéticas como «aleatorización natural» de una exposición.

## La lección de los ensayos

Varias asociaciones observacionales muy sólidas no se confirmaron al hacer ensayos:

| Asociación observacional | Ensayo | Resultado |
|---|---|---|
| La terapia hormonal en la menopausia protege del infarto | Women's Health Initiative (2002) | Aumentó los eventos coronarios |
| La vitamina D alta protege del cáncer y del infarto | VITAL (2019) | Los suplementos no redujeron el cáncer invasivo ni los eventos cardiovasculares mayores |
| Los betacarotenos protegen del cáncer de pulmón | ATBC (1994) y CARET (1996) | Más cáncer de pulmón en fumadores suplementados |

En todos los casos la explicación más probable es la **confusión por estilo de vida**: quien toma suplementos o tratamientos preventivos suele cuidarse más («sesgo del usuario sano»).

## El caso de la triple vírica y el autismo

El bulo de que la [vacuna triple vírica](../../vacunas/vacuna-triple-virica/) causa autismo nació de una serie de 12 niños publicada en 1998 y retractada en 2010 por fraude. Que el diagnóstico de autismo se haga a una edad cercana a la vacunación es una **coincidencia temporal**, no una causa. Grandes cohortes lo han descartado: la más amplia, con 657.461 niños daneses (Hviid y colaboradores, *Annals of Internal Medicine*, 2019), no encontró más riesgo en los vacunados (HR 0,93). Más en [mitos sobre las vacunas](../../vacunas/mitos-sobre-las-vacunas/).

**Cuidado con la interpretación**: que algo pase **después** de una vacuna, un fármaco o una exposición no prueba que lo haya causado (*post hoc ergo propter hoc*). La farmacovigilancia compara la frecuencia observada con la **esperada** en la población.

## Errores frecuentes en prensa

- «**Comer X reduce el riesgo de Y**» a partir de un estudio observacional: lo correcto es «quienes comen X tienen menos Y».
- Presentar solo el riesgo relativo, sin el absoluto.
- Usar un estudio ecológico (países, provincias) para decir algo de las personas.
- Ignorar las comparaciones múltiples: si se analizan 50 alimentos, alguno saldrá «significativo».

Ver [comunicación de riesgos](../../vigilancia-y-control/comunicacion-de-riesgos/) y [por qué un estudio dice una cosa y otro la contraria](../../preguntas-frecuentes/por-que-un-estudio-dice-una-cosa-y-otro-la-contraria/).

## Preguntas de examen típicas

**1. Un estudio ecológico muestra que los países con más consumo de grasa tienen más cáncer de colon. ¿Qué error se comete si se concluye que cada persona que come grasa tiene más riesgo?** Respuesta: la **falacia ecológica**.

**2. Una r = 0,9 entre dos variables, ¿demuestra causalidad?** Respuesta: **no**; indica una relación lineal fuerte que puede deberse a confusión, sesgo, azar o causalidad inversa.

**3. ¿Qué criterio de Bradford Hill es imprescindible?** Respuesta: la **temporalidad**.

## Fuentes

1. Celentano DD, Szklo M, Farag YMK. *Gordis Epidemiology*. 7.ª ed. Filadelfia: Elsevier; 2024.
2. Hernán MA, Robins JM. *Causal Inference: What If*. Boca Raton: Chapman & Hall/CRC; 2020 (revisión en línea de 2024).
3. Cashin AG, Hansford HJ, Hernán MA, et al. Transparent reporting of observational studies emulating a target trial: the TARGET statement. *JAMA*. 2025;334(12):1084-1093.
4. Hill AB. The environment and disease: association or causation? *Proc R Soc Med*. 1965;58(5):295-300.
5. Messerli FH. Chocolate consumption, cognitive function, and Nobel laureates. *N Engl J Med*. 2012;367(16):1562-1564.
6. Matthews R. Storks deliver babies (p = 0.008). *Teaching Statistics*. 2000;22(2):36-38.
7. Manson JE, Cook NR, Lee IM, et al. Vitamin D supplements and prevention of cancer and cardiovascular disease. *N Engl J Med*. 2019;380(1):33-44.
8. Hviid A, Hansen JV, Frisch M, Melbye M. Measles, mumps, rubella vaccination and autism: a nationwide cohort study. *Ann Intern Med*. 2019;170(8):513-520.
9. Skrivankova VW, Richmond RC, Woolf BAR, et al. Strengthening the reporting of observational studies in epidemiology using Mendelian randomization: the STROBE-MR statement. *JAMA*. 2021;326(16):1614-1621.
