---
title: Sensibilidad y especificidad
desc: La sensibilidad es la capacidad de una prueba para detectar a quien tiene la enfermedad; la especificidad, para descartarla en quien no la tiene. Fórmulas, tabla 2×2 resuelta, cocientes de probabilidad, curva ROC, pruebas en serie y en paralelo y por qué no bastan para saber qué significa un positivo.
img: concep-sensibilidad-y-especificida
img_alt: Prueba de diagnóstico rápido de malaria en un centro de salud
img_pie: Toda prueba diagnóstica o de cribado se equivoca a veces; la sensibilidad y la especificidad miden cuánto y en qué dirección.
health: si
grupo: Pruebas y cribado
rel: conceptos-y-metodos/valores-predictivos-y-teorema-de-bayes, conceptos-y-metodos/criterios-de-un-buen-cribado, calculadoras/calculadora-de-sensibilidad-especificidad-y-valores-predictivos, preguntas-frecuentes/un-positivo-en-un-cribado-significa-que-tengo-la-enfermedad, guias-y-recursos/stard, conceptos-y-metodos/sobrediagnostico
---
**En resumen**

- **Qué mide:** La **sensibilidad** es la proporción de personas **con** la enfermedad que dan positivo; la **especificidad**, la proporción de personas **sin** la enfermedad que dan negativo.
- **Cómo se calcula:** Con una tabla 2×2 frente a una prueba de referencia: sensibilidad = VP / (VP + FN); especificidad = VN / (VN + FP).
- **Cómo se interpreta:** Una prueba muy sensible, si da negativo, ayuda a **descartar**; una muy específica, si da positivo, ayuda a **confirmar**. Para saber qué significa un resultado en una persona concreta hacen falta los [valores predictivos](../valores-predictivos-y-teorema-de-bayes/), que dependen de la prevalencia.
- **Errores frecuentes:** Confundir sensibilidad con valor predictivo positivo («la prueba es 99 % fiable, así que mi positivo es 99 % seguro»); creer que son propiedades fijas de una prueba en cualquier población; olvidar que dependen del punto de corte.

## Qué son

Ninguna prueba diagnóstica o de [cribado](../criterios-de-un-buen-cribado/) es perfecta. Cuando se compara con una **prueba de referencia** (el «patrón oro», como la biopsia o el cultivo), cada persona cae en una de cuatro casillas:

| | Enfermedad presente | Enfermedad ausente |
|---|---|---|
| **Prueba positiva** | Verdaderos positivos (VP) | Falsos positivos (FP) |
| **Prueba negativa** | Falsos negativos (FN) | Verdaderos negativos (VN) |

- **Sensibilidad** = VP / (VP + FN): de quienes tienen la enfermedad, ¿cuántos detecta? Su complemento es la **tasa de falsos negativos**.
- **Especificidad** = VN / (VN + FP): de quienes no la tienen, ¿cuántos clasifica bien? Su complemento es la **tasa de falsos positivos**.

Los términos los introdujo en 1947 el bioestadístico Jacob Yerushalmy al estudiar las discrepancias entre radiólogos que leían radiografías de tórax para el cribado de la [tuberculosis](../../enfermedades/tuberculosis/). Hoy son el lenguaje común para describir cualquier prueba: una PCR, un test de antígenos, una mamografía o una definición de caso en [vigilancia epidemiológica](../../vigilancia-y-control/vigilancia-epidemiologica/).

## Ejemplo numérico resuelto (ejemplo inventado)

Una prueba con **sensibilidad del 90 %** y **especificidad del 95 %** se aplica a 1.000 personas con una prevalencia del 10 %.

1. Enfermos: 1.000 × 0,10 = **100**; sanos: **900**.
2. VP = 100 × 0,90 = **90**; FN = 100 − 90 = **10**.
3. VN = 900 × 0,95 = **855**; FP = 900 − 855 = **45**.

| | Enfermos | Sanos | Total |
|---|---|---|---|
| Positivos | 90 | 45 | 135 |
| Negativos | 10 | 855 | 865 |
| Total | 100 | 900 | 1.000 |

- Sensibilidad = 90 / 100 = **90 %**. Especificidad = 855 / 900 = **95 %**.
- Valor predictivo positivo (VPP) = 90 / 135 = **66,7 %**: uno de cada tres positivos es un falso positivo.
- Valor predictivo negativo (VPN) = 855 / 865 = **98,8 %**.

**Misma prueba, prevalencia del 1 %** (10.000 personas: 100 enfermos y 9.900 sanos): VP = 90, FN = 10, VN = 9.405, FP = 495. VPP = 90 / 585 = **15,4 %**. La sensibilidad y la especificidad no han cambiado, pero ahora **más de ocho de cada diez positivos son falsos**. Es la razón por la que **una prueba positiva en una población de baja prevalencia es a menudo un falso positivo**, y por la que [un positivo en un cribado no significa que tengas la enfermedad](../../preguntas-frecuentes/un-positivo-en-un-cribado-significa-que-tengo-la-enfermedad/). Puedes repetir el cálculo con la [calculadora de sensibilidad, especificidad y valores predictivos](../../calculadoras/calculadora-de-sensibilidad-especificidad-y-valores-predictivos/).

## Cómo se interpretan

| Medida | Fórmula | Pregunta que responde | Depende de la prevalencia |
|---|---|---|---|
| Sensibilidad | VP / (VP + FN) | Si tengo la enfermedad, ¿la detecta? | En principio no* |
| Especificidad | VN / (VN + FP) | Si no la tengo, ¿sale negativa? | En principio no* |
| VPP | VP / (VP + FP) | Si he dado positivo, ¿la tengo? | **Sí** |
| VPN | VN / (VN + FN) | Si he dado negativo, ¿estoy libre? | **Sí** |
| CP+ (cociente de probabilidad positivo) | Sensibilidad / (1 − especificidad) | ¿Cuánto aumenta un positivo la probabilidad de enfermedad? | No |
| CP− | (1 − sensibilidad) / especificidad | ¿Cuánto la reduce un negativo? | No |

\* Pueden variar según el **espectro** de la enfermedad: una prueba detecta mejor los casos graves que los leves, así que su sensibilidad será mayor en un hospital que en atención primaria.

En el ejemplo: CP+ = 0,90 / 0,05 = **18**; CP− = 0,10 / 0,95 = **0,11**. Un CP+ por encima de 10 o un CP− por debajo de 0,1 cambian mucho la probabilidad de enfermedad. El **índice de Youden** (sensibilidad + especificidad − 1 = 0,85) resume el rendimiento en un solo número.

Dos reglas mnemotécnicas útiles (en inglés): **SnNout** (con una prueba muy **s**e**n**sible, un **n**egativo descarta, *rules out*) y **SpPin** (con una muy es**p**ecífica, un **p**ositivo confirma, *rules in*). Son aproximaciones: el resultado depende también de la probabilidad previa.

## El punto de corte y la curva ROC

Muchas pruebas dan un valor continuo (glucosa, PSA, un nivel de anticuerpos). Al elegir dónde poner el umbral de «positivo» se gana sensibilidad a costa de especificidad, o al revés:

- **Umbral bajo:** detecta casi todos los casos (alta sensibilidad), con más falsos positivos.
- **Umbral alto:** pocos falsos positivos (alta especificidad), pero se escapan casos.

La **curva ROC** representa la sensibilidad frente a (1 − especificidad) para todos los umbrales posibles. El **área bajo la curva** (AUC) va de 0,5 (como tirar una moneda) a 1 (prueba perfecta). Elegir el umbral no es solo una decisión estadística: depende de qué cuesta más, un falso negativo (no detectar un cáncer o una [infección por VIH](../../enfermedades/vih-y-sida/)) o un falso positivo (ansiedad, pruebas invasivas, [sobrediagnóstico](../sobrediagnostico/)).

## Pruebas en serie y en paralelo

| Estrategia | Cómo | Efecto | Ejemplo |
|---|---|---|---|
| **En serie** | Solo se hace la segunda prueba si la primera es positiva; positivo si ambas lo son | Aumenta la especificidad, baja la sensibilidad | Cribado de VIH con prueba confirmatoria; [cribado colorrectal](../../prevencion-y-salud-publica/cribado-de-cancer-colorrectal/) con test de sangre oculta y colonoscopia |
| **En paralelo** | Se hacen ambas; positivo si alguna lo es | Aumenta la sensibilidad, baja la especificidad | Urgencias, cuando no se puede dejar escapar un caso |

**Ejemplo** (inventado, suponiendo pruebas independientes): prueba A con sensibilidad 0,90 y especificidad 0,95; prueba B con 0,80 y 0,90.

- En serie: sensibilidad = 0,90 × 0,80 = **0,72**; especificidad = 1 − (0,05 × 0,10) = **0,995**.
- En paralelo: sensibilidad = 1 − (0,10 × 0,20) = **0,98**; especificidad = 0,95 × 0,90 = **0,855**.

## Ejemplos reales

- **Tests rápidos de antígenos de SARS-CoV-2.** La revisión Cochrane de Dinnes y colaboradores (2022) estimó una sensibilidad media en torno al 73 % en personas con síntomas y bastante menor en asintomáticas, con especificidad superior al 99 %. Por eso un negativo en una persona con síntomas en plena ola de [COVID-19](../../enfermedades/covid-19/) no descartaba la infección, mientras que un positivo era muy fiable.
- **Tuberculosis.** La OMS revisa periódicamente la exactitud de las pruebas moleculares rápidas; su guía consolidada de diagnóstico se actualizó en 2024 y de nuevo en 2025, y recomienda pruebas moleculares rápidas como prueba inicial en lugar de la baciloscopia, por su mayor sensibilidad.
- **Cribados poblacionales.** En el [cribado de cáncer de mama](../../prevencion-y-salud-publica/cribado-de-cancer-de-mama/) y el [cribado neonatal](../../prevencion-y-salud-publica/cribado-neonatal/), la baja prevalencia hace que la mayoría de los positivos iniciales sean falsos y necesiten pruebas de confirmación.

**Cuidado con la interpretación**: un estudio de exactitud diagnóstica puede sobrestimar la sensibilidad si solo confirma con la prueba de referencia a quienes dieron positivo (**sesgo de verificación**) o si compara casos graves con personas muy sanas (**sesgo de espectro**). La guía [STARD](../../guias-y-recursos/stard/) indica cómo comunicar estos estudios y la herramienta QUADAS-2, cómo valorar su riesgo de [sesgo](../sesgos-en-epidemiologia/).

## Errores frecuentes, también en prensa

- «**La prueba tiene un 99 % de fiabilidad**»: ¿sensibilidad, especificidad o VPP? No es lo mismo.
- Aplicar a la población general una sensibilidad obtenida en pacientes hospitalizados.
- Pensar que repetir la misma prueba corrige un falso positivo: si el error es sistemático (reacción cruzada), se repetirá.
- Olvidar el intervalo de confianza: una sensibilidad del 95 % calculada con 20 enfermos es muy imprecisa (ver [intervalos de confianza](../intervalos-de-confianza-y-valor-p/)).

## Preguntas de examen típicas

**1. De 200 enfermos, 180 dan positivo; de 800 sanos, 40 dan positivo. Calcula la sensibilidad y la especificidad.** Respuesta: sensibilidad 180 / 200 = **90 %**; especificidad 760 / 800 = **95 %**.

**2. ¿Qué medida cambia si la misma prueba se aplica en una población con menor prevalencia?** Respuesta: los **valores predictivos** (baja el VPP y sube el VPN).

**3. Para un cribado en el que no se quiere dejar escapar ningún caso, ¿se prioriza la sensibilidad o la especificidad?** Respuesta: la **sensibilidad**, y los positivos se confirman después con una prueba más específica.

## Fuentes

1. Celentano DD, Szklo M, Farag YMK. *Gordis Epidemiology*. 7.ª ed. Filadelfia: Elsevier; 2024.
2. World Health Organization. WHO consolidated guidelines on tuberculosis. Module 3: diagnosis. Ginebra: OMS; 2025.
3. World Health Organization. WHO consolidated guidelines on tuberculosis. Module 3: diagnosis. Rapid diagnostics for tuberculosis detection. 3.ª ed. Ginebra: OMS; 2024.
4. Deeks JJ, Bossuyt PM, Leeflang MM, Takwoingi Y (eds.). *Cochrane Handbook for Systematic Reviews of Diagnostic Test Accuracy*. Versión 2.0. Cochrane; 2023.
5. Dinnes J, Sharma P, Berhane S, et al. Rapid, point-of-care antigen tests for diagnosis of SARS-CoV-2 infection. *Cochrane Database Syst Rev*. 2022;7:CD013705.
6. Bossuyt PM, Reitsma JB, Bruns DE, et al. STARD 2015: an updated list of essential items for reporting diagnostic accuracy studies. *BMJ*. 2015;351:h5527.
7. Whiting PF, Rutjes AWS, Westwood ME, et al. QUADAS-2: a revised tool for the quality assessment of diagnostic accuracy studies. *Ann Intern Med*. 2011;155(8):529-536.
8. Yerushalmy J. Statistical problems in assessing methods of medical diagnosis, with special reference to X-ray techniques. *Public Health Rep*. 1947;62(40):1432-1449.
