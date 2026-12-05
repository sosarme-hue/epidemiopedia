---
title: Incidencia y prevalencia
desc: Las dos medidas básicas de frecuencia de una enfermedad: la incidencia cuenta los casos nuevos (el riesgo de enfermar) y la prevalencia los casos existentes (la carga). Fórmulas, ejemplo resuelto, la relación P ≈ I × D y los errores más habituales.
img: concep-incidencia-y-prevalencia
img_alt: Gráfico de la incidencia de malaria en Nigeria entre 2000 y 2020
img_pie: La bañera es una metáfora clásica: el grifo es la incidencia y el agua acumulada, la prevalencia.
health: si
grupo: Medir la enfermedad
rel: conceptos-y-metodos/tasas-de-mortalidad-y-letalidad, conceptos-y-metodos/estudios-transversales, conceptos-y-metodos/estudios-de-cohortes, conceptos-y-metodos/riesgo-relativo, conceptos-y-metodos/historia-natural-de-la-enfermedad
---
**En resumen**

- **Qué mide:** La **incidencia** mide los **casos nuevos** que aparecen en un periodo (la velocidad a la que la gente enferma); la **prevalencia**, los **casos existentes** en un momento o periodo (cuánta enfermedad hay).
- **Cómo se calcula:** Incidencia acumulada = casos nuevos / población en riesgo al inicio; tasa de incidencia = casos nuevos / personas-tiempo en riesgo; prevalencia = casos existentes / población total.
- **Cómo se interpreta:** La incidencia sirve para estudiar causas y riesgos; la prevalencia, para planificar servicios. En situación estable, prevalencia ≈ incidencia × duración.
- **Errores frecuentes:** Dar una incidencia sin periodo de tiempo, confundir ambas medidas o pensar que una prevalencia creciente significa siempre que la enfermedad empeora.

## Qué son

Toda la epidemiología empieza por contar. Pero contar casos no basta: 100 casos de [tuberculosis](../../enfermedades/tuberculosis/) no significan lo mismo en un pueblo de 2.000 habitantes que en una ciudad de 2 millones. Por eso las medidas de frecuencia son siempre **un numerador (casos) sobre un denominador (población)** y, cuando procede, **un periodo de tiempo**.

- La **incidencia** responde a: ¿**cuántas personas sanas enferman** en un tiempo dado? Mira el **flujo** de casos nuevos.
- La **prevalencia** responde a: ¿**cuántas personas tienen la enfermedad** ahora? Mira el **stock** de casos acumulados.

La metáfora clásica es la de una **bañera**: el grifo es la incidencia (casos nuevos que entran), el agua acumulada es la prevalencia y el desagüe son las salidas (curación o muerte). Si el grifo sigue igual y el desagüe se cierra (por ejemplo, porque un tratamiento evita la muerte sin curar), la bañera se llena.

## Las fórmulas

| Medida | Fórmula (texto plano) | Unidades | Rango |
|---|---|---|---|
| **Incidencia acumulada** (riesgo, proporción de incidencia) | casos nuevos en el periodo / personas en riesgo al inicio del periodo | Proporción, siempre con el periodo («a 5 años») | 0 a 1 |
| **Tasa de incidencia** (densidad de incidencia) | casos nuevos / suma de personas-tiempo en riesgo | Casos por persona-año (o por 100.000 personas-año) | 0 a infinito |
| **Prevalencia puntual** | casos existentes en un momento / población total en ese momento | Proporción | 0 a 1 |
| **Prevalencia de periodo** | casos existentes en algún momento del periodo / población media del periodo | Proporción | 0 a 1 |
| **Tasa de ataque** | casos / personas expuestas durante un brote | Proporción (es una incidencia acumulada) | 0 a 1 |

Detalles importantes:

- El denominador de la incidencia es la **población en riesgo**: no incluye a quien ya tiene la enfermedad ni a quien no puede tenerla (por ejemplo, mujeres histerectomizadas para el cáncer de útero, o personas inmunes en el caso del sarampión).
- Las **personas-tiempo** suman el tiempo que cada persona estuvo en observación y en riesgo. Permiten usar cohortes donde la gente entra y sale (pérdidas de seguimiento, muertes, llegada tarde).
- La **tasa de ataque** se usa en la [investigación de brotes](../../vigilancia-y-control/investigacion-de-un-brote-paso-a-paso/); la «tasa de ataque secundaria» cuenta los casos entre los contactos de un caso.

## Ejemplo numérico resuelto (ejemplo inventado)

Se sigue durante 2 años a 1.000 personas de 50 años sin diabetes en un centro de salud.

- En el **primer año** aparecen 20 casos nuevos de [diabetes tipo 2](../../enfermedades/diabetes-tipo-2/), a mitad de año de media.
- En el **segundo año** aparecen 30 casos nuevos más, también a mitad de año de media.
- Nadie se pierde de seguimiento ni muere.

**1. Incidencia acumulada a 2 años**

IA = (20 + 30) / 1.000 = 50 / 1.000 = **0,05 = 5 % en 2 años**.

**2. Tasa de incidencia**

Personas-año: las 950 que no enfermaron aportan 2 años cada una = 1.900. Las 20 del primer año aportan 0,5 años = 10. Las 30 del segundo año aportan 1,5 años = 45. Total = 1.955 personas-año.

TI = 50 / 1.955 = **0,0256 casos por persona-año ≈ 25,6 por 1.000 personas-año**.

**3. Prevalencia**

Al inicio del estudio, en la misma población de referencia había otras 120 personas de 50 años ya diagnosticadas (de un total de 1.120). Prevalencia puntual inicial = 120 / 1.120 = **10,7 %**. Al final, si nadie ha muerto ni se ha curado, hay 170 casos en 1.120 personas: **15,2 %**.

Interpretación del ejemplo: cada año enferma algo más del 2,5 % de las personas sanas; como la diabetes no se cura y no hubo muertes, la prevalencia sube.

## La relación entre ambas: P ≈ I × D

Cuando la población está en **situación estable** (incidencia y duración constantes) y la enfermedad es **poco frecuente**, se cumple aproximadamente:

**Prevalencia ≈ tasa de incidencia × duración media de la enfermedad**

La forma exacta es P / (1 − P) = I × D, que se aproxima a P ≈ I × D cuando P es menor del 10 % aproximadamente.

**Ejemplo (inventado):** si la tasa de incidencia de una enfermedad crónica es de 2 por 1.000 personas-año y la duración media es de 15 años, P ≈ 0,002 × 15 = 0,03 = **3 %**.

Consecuencias:

| Situación | Incidencia | Duración | Prevalencia |
|---|---|---|---|
| Enfermedad aguda y breve (gripe, gastroenteritis) | Alta | Muy corta | Baja, salvo en plena onda epidémica |
| Enfermedad crónica que no se cura (diabetes, VIH tratado) | Moderada | Muy larga | Alta |
| Un tratamiento que **prolonga la vida sin curar** | Igual | Aumenta | **Sube** |
| Un tratamiento que **cura deprisa** | Igual | Disminuye | Baja |
| Una enfermedad muy letal (rabia, ébola) | La que sea | Muy corta | Muy baja |
| Una **prevención eficaz** | Baja | Igual | Baja (con retraso) |

## Ejemplos reales

**VIH: la prevalencia sube mientras la incidencia baja.** Según ONUSIDA (*Global AIDS Update 2025*), en 2024 vivían con el [VIH](../../enfermedades/vih-y-sida/) **40,8 millones** de personas y hubo **1,3 millones** de infecciones nuevas, un 40 % menos que en 2010. La prevalencia no baja porque el tratamiento antirretroviral ha convertido una infección mortal en una enfermedad crónica: la duración aumenta. Es una buena noticia, no un fracaso.

**Diabetes: mucha prevalencia oculta.** El **Atlas de la Diabetes de la FID (11.ª ed., 2025)** estima **589 millones** de adultos de 20 a 79 años con diabetes en 2024, el **11,1 %**, de los que unos **252 millones no lo saben**. Muchas prevalencias se miden con [estudios transversales](../estudios-transversales/) que incluyen análisis, porque con los diagnósticos registrados se pierde la parte oculta.

**Brotes: la tasa de ataque.** En la investigación clásica de un brote alimentario se calcula la tasa de ataque entre quienes comieron y no comieron cada plato. Así, comparando incidencias, se obtiene un [riesgo relativo](../riesgo-relativo/) que señala el alimento sospechoso. La [curva epidémica](../../vigilancia-y-control/la-curva-epidemica/) muestra cómo se reparte esa incidencia en el tiempo.

**Vigilancia en España.** La Red Nacional de Vigilancia Epidemiológica ([RENAVE](../../guias-y-recursos/centro-nacional-de-epidemiologia-y-renave/)) publica las [enfermedades de declaración obligatoria](../../vigilancia-y-control/enfermedades-de-declaracion-obligatoria/) como **tasas de incidencia por 100.000 habitantes** y año, y las [redes de gripe](../../enfermedades/gripe/) dan tasas semanales por 100.000. Son incidencias **notificadas**: dependen de que la gente consulte, se haga la prueba y el caso se declare.

## Cómo se interpreta

| Medida | Para qué sirve sobre todo | Diseño que la mide |
|---|---|---|
| Incidencia acumulada | Riesgo individual en un plazo; comparar grupos (RR) | [Cohortes](../estudios-de-cohortes/), ensayos |
| Tasa de incidencia | Velocidad de aparición con seguimientos desiguales | Cohortes, registros, vigilancia |
| Prevalencia | Carga de enfermedad, planificar camas, fármacos, consultas | Transversales, encuestas de salud |
| Tasa de ataque | Investigar brotes | Estudio de cohortes retrospectivo del brote |

**Cuidado con la interpretación:** la incidencia es la medida adecuada para estudiar **causas**. La prevalencia mezcla la probabilidad de enfermar con la duración: un factor que alarga la supervivencia (por ejemplo, un buen tratamiento) aparecerá «asociado» a la enfermedad en un estudio de prevalencia aunque no la cause. Es el **sesgo de prevalencia-incidencia** o sesgo de Neyman, uno de los [sesgos](../sesgos-en-epidemiologia/) clásicos.

## Errores frecuentes de interpretación (también en prensa)

- **«La incidencia es del 5 %».** ¿En cuánto tiempo? Un 5 % en un año y un 5 % en toda la vida son mundos distintos.
- **Usar «incidencia» y «prevalencia» como sinónimos.** «La prevalencia de COVID-19 ha bajado a 50 casos por 100.000» suele ser en realidad una incidencia acumulada de 14 días.
- **Leer la subida de la prevalencia como un fracaso.** Puede reflejar más supervivencia o más diagnóstico.
- **Olvidar el efecto del cribado.** Buscar más casos (cribados, pruebas más sensibles) aumenta la incidencia **registrada** sin que aumente la enfermedad real; a veces es [sobrediagnóstico](../sobrediagnostico/).
- **Denominadores equivocados.** Calcular la incidencia de cáncer de próstata sobre toda la población, incluidas las mujeres, o la de sarampión incluyendo a los vacunados como «en riesgo» igual que los no vacunados.
- **Contar episodios como si fueran personas.** Diez gripes en una misma persona no son diez personas enfermas.

## Relación con otras medidas

- Con la incidencia en expuestos y no expuestos se calculan el [riesgo relativo](../riesgo-relativo/), el [riesgo atribuible](../riesgo-atribuible-y-fraccion-atribuible/) y el [NNT](../numero-necesario-a-tratar/).
- La [tasa de mortalidad](../tasas-de-mortalidad-y-letalidad/) es una tasa de incidencia de muerte; la letalidad es la proporción de casos que mueren.
- La prevalencia de la enfermedad condiciona los [valores predictivos](../valores-predictivos-y-teorema-de-bayes/) de una prueba: un positivo en una población de baja prevalencia es a menudo un falso positivo.
- La prevalencia por la gravedad se usa para calcular los años vividos con discapacidad de los [AVAD](../anos-de-vida-ajustados-por-discapacidad/).

## Preguntas de examen típicas

**1. Aparece un fármaco que reduce la mortalidad de una enfermedad crónica pero no la cura. ¿Qué pasa con la incidencia y la prevalencia?**
La incidencia no cambia; la prevalencia aumenta, porque aumenta la duración.

**2. ¿Qué diseño permite calcular directamente la incidencia?**
El estudio de cohortes (y el ensayo clínico). El estudio transversal mide prevalencia; el de casos y controles no permite calcular ninguna de las dos directamente.

**3. En un banquete con 80 asistentes, 30 enferman. ¿Cómo se llama 30/80 = 37,5 %?**
Tasa de ataque, que es una incidencia acumulada en el periodo del brote.

## Fuentes

1. Celentano DD, Szklo M. *Gordis Epidemiology*. 7.ª ed. Filadelfia: Elsevier; 2024.
2. Rothman KJ, Lash TL, VanderWeele TJ, Haneuse S. *Modern Epidemiology*. 4.ª ed. Filadelfia: Wolters Kluwer; 2021.
3. Porta M, ed. *A Dictionary of Epidemiology*. 6.ª ed. Nueva York: Oxford University Press; 2014.
4. Centers for Disease Control and Prevention. *Principles of Epidemiology in Public Health Practice*. 3.ª ed. Lección 3: Measures of Risk. Atlanta: CDC; 2012.
5. ONUSIDA. [AIDS, crisis and the power to transform: UNAIDS Global AIDS Update 2025](https://www.unaids.org/en/UNAIDS-global-AIDS-update-2025). Ginebra: ONUSIDA; 2025.
6. International Diabetes Federation. [IDF Diabetes Atlas, 11th edition](https://diabetesatlas.org/). Bruselas: FID; 2025.
7. Centro Nacional de Epidemiología, ISCIII. [Resultados de la vigilancia epidemiológica de las enfermedades transmisibles. Informes anuales RENAVE](https://www.isciii.es/). Madrid: ISCIII; 2024-2025.
