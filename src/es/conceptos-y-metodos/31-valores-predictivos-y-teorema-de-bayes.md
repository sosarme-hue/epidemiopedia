---
title: Valores predictivos y teorema de Bayes
desc: Por qué un positivo no significa lo mismo en un cribado que en la consulta: valor predictivo positivo y negativo, el papel de la prevalencia, el teorema de Bayes y los cocientes de probabilidad, con ejemplos resueltos paso a paso.
img: concep-valores-predictivos-y-teore
img_alt: Test rápido de antígenos de COVID-19 con resultado positivo
img_pie: El valor de un resultado depende tanto de la prueba como de la frecuencia de la enfermedad en quien se la hace.
health: si
grupo: Pruebas y cribado
rel: conceptos-y-metodos/sensibilidad-y-especificidad, calculadoras/calculadora-de-sensibilidad-especificidad-y-valores-predictivos, conceptos-y-metodos/criterios-de-un-buen-cribado, conceptos-y-metodos/sobrediagnostico, preguntas-frecuentes/un-positivo-en-un-cribado-significa-que-tengo-la-enfermedad
---
**En resumen**

- **Qué mide:** El valor predictivo positivo (VPP) es la probabilidad de tener la enfermedad cuando la prueba sale positiva; el valor predictivo negativo (VPN), la de no tenerla cuando sale negativa. Responden a la pregunta que de verdad se hace el paciente.
- **Cómo se calcula:** Con la tabla 2×2 (VPP = VP / todos los positivos) o con el teorema de Bayes, que combina sensibilidad, especificidad y **prevalencia** (probabilidad previa).
- **Cómo se interpreta:** La misma prueba tiene un VPP alto donde la enfermedad es frecuente y bajo donde es rara. En un cribado de baja prevalencia, **muchos positivos son falsos positivos**.
- **Errores frecuentes:** Confundir la sensibilidad con el VPP, trasladar los valores predictivos de un estudio a otra población y olvidar que un negativo en una persona con alta sospecha no descarta nada.

## Qué son los valores predictivos

La [sensibilidad y la especificidad](../sensibilidad-y-especificidad/) describen la prueba: cuántos enfermos detecta y cuántos sanos clasifica bien. Pero a quien acaba de recibir un resultado le interesa otra cosa: **«dado que he dado positivo, ¿qué probabilidad tengo de estar enfermo?»**. Esa es la pregunta que responden los valores predictivos.

- **Valor predictivo positivo (VPP):** proporción de personas con resultado positivo que realmente tienen la enfermedad.
- **Valor predictivo negativo (VPN):** proporción de personas con resultado negativo que realmente no la tienen.

La diferencia es de dirección. La sensibilidad parte de los enfermos y mira el resultado; el VPP parte del resultado y mira si hay enfermedad. Confundir una con otra es el error que los lógicos llaman **falacia de la probabilidad inversa** y que en los tribunales se conoce como «falacia del fiscal».

## Fórmulas

Con la tabla 2×2 clásica:

| | Enfermos | Sanos | Total |
|---|---|---|---|
| Prueba positiva | a (verdaderos positivos, VP) | b (falsos positivos, FP) | a + b |
| Prueba negativa | c (falsos negativos, FN) | d (verdaderos negativos, VN) | c + d |
| Total | a + c | b + d | N |

- Sensibilidad (Se) = a / (a + c)
- Especificidad (Sp) = d / (b + d)
- **VPP = a / (a + b)**
- **VPN = d / (c + d)**
- Prevalencia (P) = (a + c) / N

Cuando no tenemos la tabla, sino la sensibilidad y la especificidad de un estudio y la prevalencia de nuestra población, usamos el **teorema de Bayes**:

- **VPP = (Se × P) / [Se × P + (1 − Sp) × (1 − P)]**
- **VPN = [Sp × (1 − P)] / [Sp × (1 − P) + (1 − Se) × P]**

La [prevalencia](../incidencia-y-prevalencia/) entra en la fórmula como **probabilidad previa** (o «pretest»): lo que sabíamos antes de hacer la prueba. El resultado es la **probabilidad posterior** («posprueba»).

## Ejemplo numérico resuelto

**Ejemplo (datos inventados).** Una prueba tiene una sensibilidad del 90 % y una especificidad del 95 %. La aplicamos a 10.000 personas en dos escenarios.

### Escenario A: cribado en población general (prevalencia del 1 %)

1. Enfermos: 1 % de 10.000 = **100**. Sanos: **9.900**.
2. Verdaderos positivos: 90 % de 100 = **90**. Falsos negativos: **10**.
3. Verdaderos negativos: 95 % de 9.900 = **9.405**. Falsos positivos: 9.900 − 9.405 = **495**.
4. Positivos totales: 90 + 495 = 585. **VPP = 90 / 585 = 15,4 %**.
5. Negativos totales: 10 + 9.405 = 9.415. **VPN = 9.405 / 9.415 = 99,9 %**.

De cada 100 positivos, **solo unos 15 están enfermos**. Los otros 85 son falsos positivos que necesitarán pruebas de confirmación, con su ansiedad y su coste.

### Escenario B: consulta con síntomas (prevalencia del 30 %)

1. Enfermos: **3.000**. Sanos: **7.000**.
2. VP = 2.700; FN = 300.
3. VN = 6.650; FP = 350.
4. **VPP = 2.700 / 3.050 = 88,5 %**.
5. **VPN = 6.650 / 6.950 = 95,7 %**.

| | Prevalencia 1 % | Prevalencia 30 % |
|---|---|---|
| Sensibilidad | 90 % | 90 % |
| Especificidad | 95 % | 95 % |
| VPP | 15,4 % | 88,5 % |
| VPN | 99,9 % | 95,7 % |

**Misma prueba, mismo laboratorio, conclusiones opuestas.** Al subir la prevalencia, el VPP sube y el VPN baja. Por eso una de las ideas que repite esta web es que **una prueba positiva en una población de baja prevalencia es a menudo un falso positivo**. Puedes repetir el cálculo con tus propios números en la [calculadora de sensibilidad, especificidad y valores predictivos](../../calculadoras/calculadora-de-sensibilidad-especificidad-y-valores-predictivos/).

## Cocientes de probabilidad: Bayes en forma de odds

Los clínicos prefieren a menudo los **cocientes de probabilidad** (razones de verosimilitud, *likelihood ratios*), porque no dependen de la prevalencia y se encadenan con facilidad:

- **CP+ = Se / (1 − Sp)**: cuánto más probable es un positivo en un enfermo que en un sano.
- **CP− = (1 − Se) / Sp**: cuánto más probable es un negativo en un enfermo que en un sano.

El teorema de Bayes se escribe entonces en términos de *odds*, como en el [odds ratio](../odds-ratio/):

- Odds previa = P / (1 − P)
- **Odds posterior = odds previa × CP**
- Probabilidad posterior = odds posterior / (1 + odds posterior)

**Ejemplo (continuación).** CP+ = 0,90 / 0,05 = **18**. CP− = 0,10 / 0,95 = **0,105**. Con prevalencia del 1 %: odds previa = 0,01 / 0,99 = 0,0101; odds posterior = 0,0101 × 18 = 0,182; probabilidad = 0,182 / 1,182 = **15,4 %**, el mismo VPP que antes.

| Cociente de probabilidad | Efecto sobre la sospecha |
|---|---|
| CP+ > 10 | Cambio grande: suele confirmar si la probabilidad previa no era muy baja |
| CP+ 5-10 | Cambio moderado |
| CP+ 2-5 | Cambio pequeño |
| CP 0,5-2 | Prácticamente no cambia nada |
| CP− 0,1-0,2 | Descenso moderado |
| CP− < 0,1 | Descenso grande: suele descartar si la probabilidad previa no era alta |

El nomograma de Fagan (1975) permite hacer este cálculo con una regla sobre el papel.

## Cómo se interpreta

- **El VPP depende de la prevalencia, de la especificidad y, en menor medida, de la sensibilidad.** En enfermedades raras, incluso especificidades del 99 % generan más falsos positivos que verdaderos.
- **El VPN es casi siempre alto cuando la enfermedad es rara**, aunque la prueba no sea muy sensible: casi todo el mundo está sano antes de hacerla.
- **Pruebas en serie.** Si a los positivos se les hace una segunda prueba independiente, la probabilidad posterior de la primera pasa a ser la probabilidad previa de la segunda. Es la lógica de los algoritmos de confirmación del [VIH](../../enfermedades/vih-y-sida/) o del [cribado neonatal](../../prevencion-y-salud-publica/cribado-neonatal/): una prueba muy sensible para cribar y otra muy específica para confirmar.
- **La prevalencia no es solo la de la población**: es la probabilidad previa de *esa* persona, que depende de sus síntomas, su edad o su exposición. Un contacto estrecho de un caso no tiene la misma probabilidad previa que alguien elegido al azar.

## Un ejemplo real: los test de antígenos de la COVID-19

La revisión Cochrane actualizada en 2025 sobre test rápidos de antígenos de SARS-CoV-2 en personas **asintomáticas** estimó una sensibilidad media del **55,0 %** y una especificidad del **99,5 %**. Apliquemos Bayes (**ejemplo** de cálculo con esas cifras):

- Con una prevalencia del 0,5 % (100.000 personas): 500 infectadas → 275 positivos verdaderos; 99.500 sanas → unos 498 falsos positivos. **VPP ≈ 36 %**.
- Con una prevalencia del 5 % en pleno pico: 5.000 infectadas → 2.750 verdaderos positivos; 95.000 sanas → 475 falsos positivos. **VPP ≈ 85 %**.

Una especificidad del 99,5 % parece excelente, pero cuando casi nadie tiene la infección, ese 0,5 % de error pesa más que los verdaderos casos. Lo mismo ocurre con la mamografía en el [cribado de cáncer de mama](../../prevencion-y-salud-publica/cribado-de-cancer-de-mama/): la mayoría de las mujeres que son rellamadas tras una mamografía no tienen cáncer.

## El experimento de Harvard (1978)

Casscells, Schoenberger y Graboys preguntaron a 60 estudiantes y médicos de hospitales de Harvard: «Si una prueba para una enfermedad con prevalencia de 1/1.000 tiene una tasa de falsos positivos del 5 %, ¿qué probabilidad tiene de estar enfermo alguien con resultado positivo?». La respuesta más frecuente, casi la mitad, fue **95 %**. La correcta, suponiendo sensibilidad perfecta, es **en torno al 2 %** (1 verdadero positivo frente a unos 50 falsos positivos), y solo 11 participantes la dieron. Décadas después, Gerd Gigerenzer y su equipo mostraron que el error se reduce mucho si los datos se presentan como **frecuencias naturales** («de cada 1.000 personas…») en lugar de porcentajes condicionados: es la forma recomendada en [comunicación de riesgos](../../vigilancia-y-control/comunicacion-de-riesgos/).

## Errores frecuentes de interpretación

**Cuidado con la interpretación** cuando leas titulares del tipo «una prueba con un 99 % de precisión»: sin la prevalencia de la población donde se va a usar, ese número no dice cuántos positivos serán falsos.

- **Confundir sensibilidad con VPP.** «La prueba detecta el 90 % de los casos» no significa «el 90 % de los positivos están enfermos».
- **Trasladar valores predictivos** de un estudio hecho en hospital (alta prevalencia) a un cribado poblacional (baja prevalencia). Por eso la guía [STARD](../../guias-y-recursos/stard/) pide describir con detalle a los participantes.
- **Dar por descartada la enfermedad tras un negativo** en una persona con síntomas típicos: con probabilidad previa alta, el VPN puede ser mediocre.
- **Olvidar el espectro de la enfermedad.** La sensibilidad suele ser mayor en casos avanzados que en los leves que busca un cribado ([sesgo de espectro](../sesgos-en-epidemiologia/)).
- **Multiplicar pruebas sin pensar.** Cada prueba adicional en una persona sana añade oportunidades de falso positivo y de [sobrediagnóstico](../sobrediagnostico/).

## Relación con otras medidas

- Con la **sensibilidad y especificidad**: son las «propiedades intrínsecas» que, junto con la prevalencia, determinan los valores predictivos.
- Con los **criterios de un buen cribado**: un programa solo es aceptable si el VPP es razonable y existe una confirmación diagnóstica segura ([criterios de un buen cribado](../criterios-de-un-buen-cribado/)).
- Con la **inferencia bayesiana** en general: la misma lógica (probabilidad previa × verosimilitud) sirve para interpretar un [valor p](../intervalos-de-confianza-y-valor-p/) o un estudio aislado con resultado sorprendente.

## Preguntas de examen típicas

**1. Una prueba con Se 80 % y Sp 90 % se aplica a una población con prevalencia del 10 %. ¿Cuál es el VPP?**
Por 1.000 personas: 100 enfermos → 80 VP; 900 sanos → 90 FP. VPP = 80 / 170 = **47 %**.

**2. Si la prevalencia disminuye, ¿qué ocurre con la sensibilidad, la especificidad, el VPP y el VPN?**
Sensibilidad y especificidad no cambian (en teoría); **el VPP disminuye y el VPN aumenta**.

**3. Una prueba tiene CP+ = 10. La probabilidad previa es del 20 %. ¿Cuál es la probabilidad posterior?**
Odds previa = 0,25; odds posterior = 2,5; probabilidad = 2,5 / 3,5 = **71 %**.

## Fuentes

1. Celentano DD, Szklo M. *Gordis Epidemiology*. 7.ª ed. Filadelfia: Elsevier; 2024.
2. Rapid, point-of-care antigen tests for diagnosis of SARS-CoV-2 infection. *Cochrane Database Syst Rev*. 2025; CD013705.pub4. [Ficha en PubMed](https://pubmed.ncbi.nlm.nih.gov/41312797/).
3. Casscells W, Schoenberger A, Graboys TB. Interpretation by physicians of clinical laboratory results. *N Engl J Med*. 1978;299(18):999-1001.
4. Gigerenzer G, Gaissmaier W, Kurz-Milcke E, Schwartz LM, Woloshin S. Helping doctors and patients make sense of health statistics. *Psychol Sci Public Interest*. 2007;8(2):53-96.
5. Fagan TJ. Nomogram for Bayes's theorem. *N Engl J Med*. 1975;293(5):257.
6. US Preventive Services Task Force. Screening for breast cancer: US Preventive Services Task Force recommendation statement. *JAMA*. 2024;331(22):1918-1930.
7. Porta M, ed. *A Dictionary of Epidemiology*. 6.ª ed. Oxford University Press; 2014.
