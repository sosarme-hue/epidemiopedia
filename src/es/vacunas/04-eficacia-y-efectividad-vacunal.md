---
title: Eficacia y efectividad vacunal
desc: Cuánto protege una vacuna y cómo se mide. Diferencia entre eficacia (ensayo clínico) y efectividad (vida real), fórmulas con ejemplos resueltos (cohortes, casos y controles test-negativo, método de cribado), efectos directos e indirectos, sesgos y por qué muchos casos ocurren en vacunados.
img: vacuna-eficacia-y-efectividad-vacu
img_alt: Voluntario recibiendo una vacuna en un ensayo clínico
img_pie: La eficacia vacunal compara el riesgo de enfermar con y sin vacuna.
health: si
grupo: Cómo funcionan
rel: conceptos-y-metodos/riesgo-relativo, conceptos-y-metodos/ensayos-clinicos-aleatorizados, conceptos-y-metodos/estudios-de-casos-y-controles, vacunas/vacuna-de-la-gripe, conceptos-y-metodos/inmunidad-de-grupo, calculadoras/calculadora-de-tabla-2-2
---
**En resumen**

- **Qué es:** La **reducción proporcional del riesgo** de enfermar en los vacunados respecto a los no vacunados. Se llama **eficacia** cuando se mide en un ensayo clínico aleatorizado y **efectividad** cuando se mide en la población real, con estudios observacionales.
- **Para qué sirve:** Autorizar vacunas, elegir entre ellas, decidir a quién vacunar y con qué pauta, detectar la pérdida de protección con el tiempo y evaluar cada temporada de gripe o COVID-19.
- **Cómo funciona:** EV = 1 − RR, donde RR es el [riesgo relativo](../../conceptos-y-metodos/riesgo-relativo/) de enfermar de los vacunados frente a los no vacunados. En estudios de casos y controles, EV = 1 − OR.
- **Límites:** Depende del desenlace (infección, enfermedad, hospitalización, muerte), del tiempo desde la vacunación, de la variante o cepa y de la población; los estudios observacionales sufren sesgos que pueden inflarla o reducirla.

## Qué es

Una eficacia vacunal (EV) del 80 % **no** significa que el 20 % de los vacunados vaya a enfermar ni que la vacuna proteja «al 80 %» a cada persona. Significa que, en las condiciones del estudio, **el riesgo de enfermar de los vacunados es un 80 % menor** que el de los no vacunados.

| Término | Dónde se mide | Pregunta que responde |
|---|---|---|
| **Eficacia** | [Ensayo clínico aleatorizado](../../conceptos-y-metodos/ensayos-clinicos-aleatorizados/), condiciones controladas | ¿Puede funcionar la vacuna? |
| **Efectividad** | Población real: [cohortes](../../conceptos-y-metodos/estudios-de-cohortes/), [casos y controles](../../conceptos-y-metodos/estudios-de-casos-y-controles/), método de cribado | ¿Funciona en la práctica, con su cadena de frío, sus pautas incompletas y sus personas mayores o enfermas? |
| **Eficiencia** | Evaluación económica | ¿Compensa su coste frente a otras opciones? |
| **Impacto** | Series temporales, antes y después | ¿Cuánto ha cambiado la enfermedad en la población tras el programa? |

## Cómo se calcula

### Ensayo clínico o cohorte

EV = (TAnv − TAv) / TAnv = 1 − (TAv / TAnv) = 1 − RR

donde TA es la tasa de ataque (casos / personas) en vacunados (v) y no vacunados (nv).

**Ejemplo (inventado):** ensayo con 10.000 personas por grupo.

| Grupo | Casos | Personas | Tasa de ataque |
|---|---|---|---|
| Vacuna | 20 | 10.000 | 0,2 % |
| Placebo | 100 | 10.000 | 1,0 % |

1. RR = 0,2 / 1,0 = 0,20.
2. EV = 1 − 0,20 = **0,80 (80 %)**.
3. Reducción absoluta del riesgo = 1,0 % − 0,2 % = 0,8 puntos.
4. Número necesario a vacunar = 1 / 0,008 = **125** personas para evitar un caso durante el seguimiento.

Fíjate en el paso 4: la EV es relativa y no cambia mucho entre temporadas tranquilas y graves, pero el [número necesario a tratar](../../conceptos-y-metodos/numero-necesario-a-tratar/) (aquí, «a vacunar») depende del riesgo de base. Puedes repetir el cálculo en la [calculadora de tabla 2×2](../../calculadoras/calculadora-de-tabla-2-2/).

### Casos y controles con diseño test-negativo

Es hoy el diseño estándar para gripe, COVID-19 y VRS. Se toman personas con el **mismo síndrome** (por ejemplo, infección respiratoria aguda) a las que se les hace una prueba: los positivos son los casos y los negativos, los controles. Así se igualan, en parte, el acceso al sistema sanitario y la tendencia a consultar.

EV = 1 − [ [odds ratio](../../conceptos-y-metodos/odds-ratio/) de vacunación en casos frente a controles ]

**Ejemplo (inventado):** 1.000 pacientes con síndrome gripal.

| | Vacunados | No vacunados |
|---|---|---|
| Gripe positiva (casos) | 80 | 320 |
| Gripe negativa (controles) | 240 | 360 |

1. Odds de vacunación en casos = 80 / 320 = 0,25.
2. Odds en controles = 240 / 360 = 0,667.
3. OR = 0,25 / 0,667 = 0,375.
4. EV = 1 − 0,375 = **62,5 %** (en la práctica se ajusta por edad, semana, comorbilidad y otros factores mediante regresión logística).

### Método de cribado (*screening method*)

Útil para una estimación rápida cuando se conoce la cobertura en la población:

EV = 1 − [PCV / (1 − PCV)] × [(1 − PPV) / PPV]

donde PCV es la proporción de casos vacunados y PPV la proporción de la población vacunada.

**Ejemplo (inventado):** cobertura del 90 % (PPV = 0,90) y el 50 % de los casos están vacunados (PCV = 0,50). EV = 1 − (0,50/0,50) × (0,10/0,90) = 1 − 0,111 = **88,9 %**.

## Cómo se interpreta

| EV | Interpretación orientativa | Ejemplos |
|---|---|---|
| >90 % | Muy alta | Dos dosis de triple vírica frente al sarampión (~97 %) |
| 70-90 % | Alta | Vacunas conjugadas frente a la enfermedad invasiva por los serotipos incluidos; R21 frente a malaria clínica en zonas de transmisión estacional (~75 % a 12 meses) |
| 40-70 % | Moderada | Vacuna antigripal en muchas temporadas |
| <40 % | Baja | Gripe en temporadas de desajuste antigénico; RTS,S frente a malaria clínica a 4 años (~36 % con cuatro dosis) |

Una EV moderada aplicada a mucha gente puede evitar muchos casos: es la [paradoja de Rose](../../prevencion-y-salud-publica/paradoja-de-la-prevencion-de-rose/) aplicada a las vacunas.

### Efectos directos, indirectos, totales y globales

Halloran y colaboradores (1991) distinguieron cuatro efectos al comparar poblaciones con y sin programa de vacunación: **directo** (vacunado frente a no vacunado en la misma población), **indirecto** (no vacunado en población vacunada frente a no vacunado en población no vacunada; es la [inmunidad de grupo](../../conceptos-y-metodos/inmunidad-de-grupo/)), **total** (combinación de ambos en el vacunado) y **global** (toda la población con programa frente a sin él). La caída de la enfermedad neumocócica en adultos tras vacunar a los lactantes con vacunas conjugadas es un ejemplo clásico de efecto indirecto.

## Ejemplos reales

- **Polio, 1954:** el ensayo de campo de Thomas Francis con la vacuna inactivada de Salk incluyó a más de 1,8 millones de escolares estadounidenses y estimó una eficacia del 80-90 % frente a la polio paralítica. Fue el mayor ensayo de salud pública de su tiempo (ver [polio en el siglo XX](../../brotes-y-pandemias/polio-en-el-siglo-xx/)).
- **Gripe 2024/25 en Europa:** ocho estudios europeos (red VEBIS del ECDC y otros) estimaron en febrero de 2025 una efectividad interina frente a la gripe A del 32-53 % en atención primaria y del 33-56 % en hospital, y de al menos el 58 % frente a la gripe B. En España, el sistema SiVIRA del [Centro Nacional de Epidemiología](../../guias-y-recursos/centro-nacional-de-epidemiologia-y-renave/) participa en estas estimaciones (ver [vacuna de la gripe](../vacuna-de-la-gripe/)).
- **COVID-19:** el 95 % de eficacia de Comirnaty en el ensayo de 2020 se convirtió en efectividades frente a infección mucho menores con ómicron y con el paso de los meses, mientras la protección frente a la hospitalización se mantenía alta tras los refuerzos (ver [vacunas de ARNm](../vacunas-de-arnm/)).

## Eficacia y límites: los sesgos

| Sesgo | Qué ocurre | Efecto sobre la EV |
|---|---|---|
| **Vacunado sano** | Quien se vacuna suele cuidarse más y tener menos fragilidad | La sobrestima (se ve «protección» incluso frente a desenlaces no relacionados) |
| **Confusión por indicación** | Se vacuna antes a los más enfermos o mayores | La subestima |
| **Clasificación errónea** | Registros de vacunación o diagnósticos incompletos | Suele acercarla a cero |
| **Agotamiento de susceptibles** | Los no vacunados se infectan y quedan inmunes, y el grupo de comparación se «protege» | Simula pérdida de protección con el tiempo |
| **Infección previa** | Diferente entre grupos | Variable |

Además, la EV depende del **desenlace**: suele ser mayor frente a enfermedad grave que frente a infección. Y una vacuna puede ser **«todo o nada»** (protege por completo a una fracción de vacunados) o **«con fugas»** (*leaky*, reduce el riesgo de todos parcialmente); la distinción importa para los modelos.

## Debates y errores frecuentes

**Cuidado con la interpretación:** «La mayoría de los hospitalizados están vacunados, luego la vacuna no sirve». Ejemplo (inventado): 1.000 personas, 900 vacunadas y 100 no vacunadas; tasa de ataque del 10 % en no vacunados y del 2 % en vacunados (EV = 80 %). Hay 10 casos no vacunados y 18 vacunados: **el 64 % de los casos están vacunados** aunque la vacuna reduzca el riesgo un 80 %. Con coberturas altas es lo esperable. Lo que hay que comparar son **tasas**, no recuentos, y con su denominador (ver [mitos sobre las vacunas](../mitos-sobre-las-vacunas/)).

- **Confundir eficacia relativa y absoluta** en la prensa: ambas son correctas y se complementan.
- **Comparar eficacias de ensayos distintos** (otras cepas, otras poblaciones, otros desenlaces) como si fueran una carrera.
- **Interpretar un descenso de la EV como «la vacuna deja de funcionar»** sin considerar la variante, el agotamiento de susceptibles o el desenlace medido.

### Preguntas de examen

1. **En un ensayo, la tasa de ataque es del 4 % con placebo y del 1 % con vacuna. ¿Cuál es la eficacia?** EV = 1 − 1/4 = 75 %.
2. **¿Qué diseño se usa habitualmente para estimar cada temporada la efectividad de la vacuna antigripal?** El de casos y controles test-negativo, con EV = 1 − OR ajustada.
3. **Con una cobertura del 95 % y una EV del 90 %, ¿qué porcentaje de casos esperarías en vacunados?** Con el método de cribado despejado: PCV ≈ 0,66; es decir, unos dos tercios de los casos estarán vacunados, y es compatible con una vacuna muy eficaz.

## Fuentes

1. Halloran ME, Haber M, Longini IM Jr, Struchiner CJ. Direct and indirect effects in vaccine efficacy and effectiveness. *Am J Epidemiol*. 1991;133(4):323-331.
2. Orenstein WA, Bernier RH, Dondero TJ, et al. Field evaluation of vaccine efficacy. *Bull World Health Organ*. 1985;63(6):1055-1068.
3. Jackson ML, Nelson JC. The test-negative design for estimating influenza vaccine effectiveness. *Vaccine*. 2013;31(17):2165-2168.
4. Grupos colaboradores europeos de efectividad vacunal (VEBIS y otros). Interim 2024/25 influenza vaccine effectiveness: eight European studies, September 2024 to January 2025. *Euro Surveill*. 2025;30(7):2500102.
5. Polack FP, Thomas SJ, Kitchin N, et al. Safety and efficacy of the BNT162b2 mRNA Covid-19 vaccine. *N Engl J Med*. 2020;383(27):2603-2615.
6. Datoo MS, Dicko A, Tinto H, et al. Safety and efficacy of malaria vaccine candidate R21/Matrix-M in African children: a multicentre, double-blind, randomised, phase 3 trial. *Lancet*. 2024;403(10426):533-544.
7. Celentano DD, Szklo M. *Gordis Epidemiology*. 7.ª ed. Filadelfia: Elsevier; 2024.
8. Francis T Jr, Korns RF, Voight RB, et al. An evaluation of the 1954 poliomyelitis vaccine trials: summary report. *Am J Public Health*. 1955;45(5 Pt 2):1-63.
