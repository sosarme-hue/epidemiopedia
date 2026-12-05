---
title: Número necesario a tratar (NNT)
desc: A cuántas personas hay que tratar, vacunar o cribar para evitar un evento. Cómo se calcula el NNT a partir de la reducción absoluta del riesgo, por qué depende del riesgo basal y del plazo, el NNH de los daños y los errores típicos al leer un ensayo.
img: concep-numero-necesario-a-tratar
img_alt: Frasco de pastillas volcado
img_pie: El NNT traduce el beneficio de una intervención a personas: cuántas hay que tratar para que una se beneficie.
health: si
grupo: Medir la asociación
rel: conceptos-y-metodos/riesgo-atribuible-y-fraccion-atribuible, conceptos-y-metodos/ensayos-clinicos-aleatorizados, conceptos-y-metodos/riesgo-relativo, calculadoras/calculadora-de-nnt, vacunas/eficacia-y-efectividad-vacunal, vigilancia-y-control/comunicacion-de-riesgos
---
**En resumen**

- **Qué mide:** Cuántas personas hay que tratar (o vacunar, o cribar) durante un tiempo determinado para evitar **un** evento adverso más que sin la intervención.
- **Cómo se calcula:** NNT = 1 / reducción absoluta del riesgo (RAR), donde RAR = riesgo en el grupo control − riesgo en el grupo tratado. Se redondea siempre hacia arriba.
- **Cómo se interpreta:** Cuanto más bajo, más eficaz. Un NNT de 40 a 5 años significa que de cada 40 personas tratadas durante 5 años, una evita el evento; las otras 39 no ganan nada en ese desenlace (o no lo habrían tenido, o lo tienen igualmente).
- **Errores frecuentes:** Darlo sin plazo ni desenlace, olvidar que depende del riesgo basal, ignorar el número necesario para dañar (NNH) y calcularlo con diferencias no significativas sin dar su intervalo de confianza.

## Qué es

El **número necesario a tratar** (*number needed to treat*, NNT) lo propusieron Andreas Laupacis, David Sackett y Robin Roberts en el *New England Journal of Medicine* en 1988. Buscaban una forma de expresar el resultado de un [ensayo clínico aleatorizado](../ensayos-clinicos-aleatorizados/) que fuera comprensible para médicos y pacientes y que, a diferencia del [riesgo relativo](../riesgo-relativo/), reflejara el **beneficio absoluto**.

Es el inverso de la diferencia de riesgos, la misma medida que en estudios de exposición se llama [riesgo atribuible](../riesgo-atribuible-y-fraccion-atribuible/). Encaja con una de las ideas centrales de esta web: **un riesgo relativo sin el riesgo absoluto no informa**.

Variantes que verás:

| Sigla | Nombre | Uso |
|---|---|---|
| **NNT** o NNTB | Número necesario a tratar para beneficiar | Tratamientos y prevención |
| **NNH** o NNTH | Número necesario para dañar | Efectos adversos (hemorragias, reacciones) |
| **NNV** | Número necesario a vacunar | Vacunas (ver [eficacia y efectividad vacunal](../../vacunas/eficacia-y-efectividad-vacunal/)) |
| **NNS** | Número necesario a cribar | Programas de cribado |

## Cómo se calcula

- Riesgo en el grupo control (*control event rate*): **RC = eventos en control / total control**
- Riesgo en el grupo tratado (*experimental event rate*): **RT = eventos en tratados / total tratados**
- **Reducción absoluta del riesgo: RAR = RC − RT**
- **Reducción relativa del riesgo: RRR = (RC − RT) / RC = 1 − RR**
- **NNT = 1 / RAR** (con RAR en proporción; si está en %, NNT = 100 / RAR %)
- Si el tratamiento aumenta un daño: **aumento absoluto del riesgo (AAR) = RT − RC** y **NNH = 1 / AAR**
- Si solo conoces el RR y el riesgo basal: **NNT = 1 / [RC × (1 − RR)]**

El NNT se redondea **hacia arriba** (12,3 → 13), para no exagerar el beneficio.

## Ejemplo resuelto paso a paso

**Ejemplo (datos inventados).** Un ensayo compara un fármaco preventivo con placebo durante 5 años en 4.000 personas con riesgo cardiovascular alto.

| Grupo | Infartos | Total | Riesgo a 5 años |
|---|---|---|---|
| Placebo | 200 | 2.000 | 10,0 % |
| Fármaco | 150 | 2.000 | 7,5 % |

1. **RR** = 7,5 / 10 = **0,75**.
2. **RRR** = 1 − 0,75 = **25 %** (el titular: «reduce los infartos un 25 %»).
3. **RAR** = 10,0 − 7,5 = **2,5 puntos porcentuales** (0,025).
4. **NNT** = 1 / 0,025 = **40**. Hay que tratar a 40 personas durante 5 años para evitar un infarto.
5. **Daños:** el fármaco produce un efecto adverso grave en el 0,5 % frente al 0,1 % con placebo. AAR = 0,4 % → **NNH** = 1 / 0,004 = **250**.

Lectura: por cada 250 personas tratadas 5 años se evitan unos 6 infartos (250 / 40) y se produce un efecto adverso grave. Puedes reproducirlo con la [calculadora de NNT](../../calculadoras/calculadora-de-nnt/).

### El mismo fármaco en personas de riesgo bajo

**Ejemplo (datos inventados).** Si el mismo fármaco (RRR 25 %) se da a personas con un riesgo basal del 2 % a 5 años, el riesgo tratado es 1,5 %, la RAR es 0,5 % y el **NNT sube a 200**. El NNH, que no depende del riesgo cardiovascular, sigue en 250: **ahora los daños se acercan a los beneficios**. Es la razón por la que las guías de prevención de la [enfermedad cardiovascular](../../enfermedades/enfermedad-cardiovascular/) recomiendan tratar según el riesgo absoluto y no según un único factor.

## Cómo se interpreta

| NNT (orientativo) | Lectura habitual | Matices |
|---|---|---|
| 2-5 | Efecto muy grande | Típico de tratamientos de infecciones o de alivio de síntomas a corto plazo |
| 10-50 | Efecto importante | Frecuente en tratamientos de enfermedad establecida (prevención secundaria) |
| 50-200 | Efecto moderado | Habitual en prevención primaria; puede valer la pena si el evento es grave y el tratamiento seguro y barato |
| Más de 500 | Efecto pequeño por persona | En vacunas y cribados puede seguir siendo muy valioso a escala de población |

No hay un NNT «bueno» universal: depende de la **gravedad del desenlace** (evitar una muerte no es evitar una cefalea), del **plazo**, de los **daños** (NNH), del **coste** y de las **preferencias** de la persona. Un NNV alto es esperable en vacunas frente a enfermedades poco frecuentes y, sin embargo, a escala poblacional evitan miles de casos: es la [paradoja de la prevención de Rose](../../prevencion-y-salud-publica/paradoja-de-la-prevencion-de-rose/).

**Cuidado con la interpretación**

Un NNT solo se puede comparar con otro si ambos se refieren al **mismo desenlace, el mismo plazo y poblaciones de riesgo basal parecido**. «NNT = 40» sin decir «para evitar un infarto en 5 años en personas con un riesgo del 10 %» no significa nada.

## Intervalo de confianza del NNT

El NNT es una estimación con incertidumbre. Su [intervalo de confianza](../intervalos-de-confianza-y-valor-p/) se obtiene invirtiendo los límites del intervalo de la RAR (Altman, *BMJ*, 1998).

**Ejemplo (datos inventados).** RAR = 2,5 % (IC 95 %: 0,7 % a 4,3 %). NNT = 40 (IC 95 %: 1/0,043 = 23,3 → **24** a 1/0,007 = 142,9 → **143**).

Si el intervalo de la RAR **cruza el cero** (por ejemplo, −0,5 % a 5,5 %), el del NNT va de un NNT de beneficio de 19 al **infinito** y vuelve desde un NNH de 200: se escribe «NNTB 19 a ∞ a NNTH 200». Significa que los datos son compatibles con beneficio, con ningún efecto y con daño.

## Errores frecuentes (también en prensa)

1. **Dar solo la reducción relativa.** «Reduce el riesgo a la mitad» puede ser pasar de 2 a 1 por 10.000 (NNT 10.000). Gigerenzer y cols. (2007) mostraron que los formatos relativos llevan a sobrestimar el beneficio, también entre profesionales. Ver [comunicación de riesgos](../../vigilancia-y-control/comunicacion-de-riesgos/) y [¿qué significa que un riesgo se duplique?](../../preguntas-frecuentes/que-significa-que-un-riesgo-se-duplique/).
2. **Omitir el plazo.** Un NNT de 50 en 1 año no equivale a uno de 50 en 10 años.
3. **Trasladar el NNT de un ensayo a otra población** con distinto riesgo basal.
4. **Combinar NNT en metaanálisis sumando eventos** de estudios con riesgos basales distintos; lo correcto es combinar el RR o la RAR y aplicar después el riesgo basal de la población de interés (ver [revisiones sistemáticas y metaanálisis](../revisiones-sistematicas-y-metaanalisis/)).
5. **Ignorar los daños** y el [sobrediagnóstico](../sobrediagnostico/) en los cribados: el NNS de un cribado debe acompañarse del número de falsos positivos y de casos sobrediagnosticados (ver [cribado de cáncer de mama](../../prevencion-y-salud-publica/cribado-de-cancer-de-mama/)).
6. **Usarlo con desenlaces de tiempo hasta el evento** sin ajustar: con seguimientos desiguales hay que calcularlo a partir de las curvas de supervivencia en un tiempo fijo (ver [hazard ratio y análisis de supervivencia](../hazard-ratio-y-analisis-de-supervivencia/)).

## Un ejemplo histórico: ISIS-2

El ensayo **ISIS-2** (*Lancet*, 1988) aleatorizó a más de 17.000 personas con sospecha de infarto agudo. La mortalidad vascular a 5 semanas fue del **9,4 % con aspirina frente al 11,8 % con placebo**. RAR = 2,4 puntos → **NNT ≈ 42**: tratar con aspirina a 42 personas con infarto evitaba una muerte en las primeras 5 semanas, con un fármaco barato y seguro a corto plazo. Es un ejemplo clásico de que un efecto relativo modesto (en torno a un 20-25 %) puede tener un gran impacto cuando el riesgo basal es alto.

La declaración **CONSORT 2025** para la publicación de ensayos recomienda presentar, en desenlaces binarios, tanto el efecto **absoluto** como el **relativo**, lo que facilita calcular el NNT (ver [CONSORT](../../guias-y-recursos/consort/)).

## Relación con otras medidas

- NNT = 1 / RAR; NNH = 1 / AAR.
- RAR = RC × RRR: con la misma RRR, el NNT es inversamente proporcional al riesgo basal.
- A partir de una [odds ratio](../odds-ratio/) también se puede estimar, si se conoce el riesgo basal del grupo control.
- En vacunas: NNV = 1 / (riesgo en no vacunados × eficacia vacunal).

## Preguntas de examen típicas

**1. En un ensayo, la mortalidad es del 20 % con placebo y del 15 % con el tratamiento. ¿Cuál es el NNT?**
RAR = 5 % → NNT = 1 / 0,05 = **20**.

**2. Un fármaco reduce el riesgo relativo un 50 %. ¿Cuál será su NNT en una población con riesgo basal del 1 %?**
RAR = 0,01 × 0,5 = 0,005 → NNT = **200**.

**3. ¿Qué significa un intervalo del NNT «NNTB 10 a ∞ a NNTH 50»?**
Que el intervalo de confianza de la diferencia de riesgos incluye el cero: el resultado no es concluyente y es compatible con beneficio, con ausencia de efecto y con daño.

## Fuentes

1. Laupacis A, Sackett DL, Roberts RS. An assessment of clinically useful measures of the consequences of treatment. *N Engl J Med*. 1988;318(26):1728-1733.
2. Cook RJ, Sackett DL. The number needed to treat: a clinically useful measure of treatment effect. *BMJ*. 1995;310(6977):452-454.
3. Altman DG. Confidence intervals for the number needed to treat. *BMJ*. 1998;317(7168):1309-1312.
4. ISIS-2 (Second International Study of Infarct Survival) Collaborative Group. Randomised trial of intravenous streptokinase, oral aspirin, both, or neither among 17,187 cases of suspected acute myocardial infarction: ISIS-2. *Lancet*. 1988;2(8607):349-360.
5. Gigerenzer G, Gaissmaier W, Kurz-Milcke E, Schwartz LM, Woloshin S. Helping doctors and patients make sense of health statistics. *Psychol Sci Public Interest*. 2007;8(2):53-96.
6. Hopewell S, Chan AW, Collins GS, et al. CONSORT 2025 statement: updated guideline for reporting randomised trials. *BMJ*. 2025;389:e081123.
7. Celentano DD, Szklo M, Farag YMK. *Gordis Epidemiology*. 7.ª ed. Filadelfia: Elsevier; 2024.
8. Hernán MA, Robins JM. *Causal Inference: What If*. Boca Raton: Chapman & Hall/CRC; 2025 (versión en línea revisada, 2024).
