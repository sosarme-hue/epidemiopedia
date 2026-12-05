---
title: Exceso de mortalidad
desc: La diferencia entre las muertes observadas y las que cabría esperar sin un acontecimiento extraordinario. Cómo se calcula la línea de base, qué es el P-score, cómo se usó en la COVID-19 y en las olas de calor y qué errores se cometen al leerlo.
img: concep-exceso-de-mortalidad
img_alt: Gráfico de la mortalidad diaria observada y esperada en España, 2018-2020
img_pie: El exceso de mortalidad compara las muertes observadas con las esperadas a partir de los años anteriores.
health: si
grupo: Medir la enfermedad
rel: conceptos-y-metodos/tasas-de-mortalidad-y-letalidad, conceptos-y-metodos/esperanza-de-vida, enfermedades/calor-extremo-y-salud, brotes-y-pandemias/pandemia-de-covid-19, vigilancia-y-control/vigilancia-epidemiologica, enfermedades/gripe
---
**En resumen**

- **Qué mide:** Cuántas muertes **de más**, por cualquier causa, ha habido en un periodo respecto a las que se esperaban si no hubiera ocurrido nada extraordinario (una epidemia, una ola de calor, una guerra).
- **Cómo se calcula:** Exceso = muertes observadas − muertes esperadas. Las esperadas salen de un modelo construido con los años anteriores (tendencia, estacionalidad, población). El **P-score** lo expresa en porcentaje.
- **Cómo se interpreta:** Capta a la vez las muertes directas del suceso, las no diagnosticadas y las indirectas (por ejemplo, por retrasos en la atención), menos las que se evitaron. La OMS estimó **14,9 millones de muertes en exceso** asociadas a la pandemia de COVID-19 en 2020-2021.
- **Errores frecuentes:** Confundir el exceso con las muertes «causadas por» una enfermedad, olvidar que depende de la línea de base elegida y leer las cifras de las últimas semanas sin tener en cuenta el retraso de notificación.

## Qué es el exceso de mortalidad

El **exceso de mortalidad** es la diferencia entre el número de defunciones **observadas** en una población y periodo determinados y el número de defunciones **esperadas** en ausencia del acontecimiento que se quiere estudiar. Se calcula sobre la **mortalidad por todas las causas**, lo que lo convierte en un indicador robusto: no depende de que el médico acierte con la causa de muerte, de que haya pruebas diagnósticas ni de cómo cada país defina un «caso».

La idea es antigua. [William Farr](../../personajes/william-farr/) ya comparaba en el siglo XIX las muertes semanales de Londres durante las epidemias de gripe y de cólera con las de años normales. En 1963, Robert Serfling, de los CDC, formalizó un modelo de regresión con un término estacional para estimar las muertes por neumonía y gripe por encima de lo esperado, la base de muchos sistemas actuales de vigilancia de la [gripe](../../enfermedades/gripe/). La [gripe de 1918](../../brotes-y-pandemias/gripe-de-1918/) se ha estudiado retrospectivamente con este enfoque, y la [pandemia de COVID-19](../../brotes-y-pandemias/pandemia-de-covid-19/) lo convirtió en un indicador seguido a diario por la prensa.

## Cómo se calcula

### Fórmulas

- **Exceso absoluto** = D(observadas) − D(esperadas)
- **P-score (exceso relativo)** = [D(observadas) − D(esperadas)] / D(esperadas) × 100
- **Tasa de exceso** = exceso absoluto / población × 100.000 (permite comparar poblaciones de distinto tamaño)
- **Z-score** = [D(observadas) − D(esperadas)] / desviación típica de la línea de base (lo usa EuroMOMO para comparar países)

### La línea de base: lo esperado

Todo depende de cómo se calculan las muertes esperadas. Los métodos más usados son:

| Método | Cómo funciona | Ventajas | Inconvenientes |
|---|---|---|---|
| Media de los 5 años previos | Promedio de las muertes de la misma semana o mes en los años anteriores | Muy sencillo | Ignora el envejecimiento y el crecimiento de la población |
| Regresión con tendencia y estacionalidad (tipo Serfling) | Ajusta una tendencia lineal y ondas seno-coseno a los años previos | Recoge la tendencia y el invierno | Sensible a qué años se excluyen |
| Modelos con población y edad | Calculan tasas esperadas por edad y sexo y las aplican a la población actual | Corrige el envejecimiento | Requiere buenos datos de población |
| Modelos con temperatura | Incorporan la temperatura diaria esperada (como el sistema MoMo en verano) | Separan el efecto del calor | Más complejos y revisables |

En España, el **sistema MoMo** del Centro Nacional de Epidemiología (ISCIII) estima a diario la mortalidad esperada a partir de las defunciones de los registros civiles informatizados, y en verano calcula las muertes atribuibles a temperaturas extremas. En Europa, la red **EuroMOMO** publica semanalmente el exceso de varios países con un método común.

### Ejemplo numérico (ejemplo inventado)

En una región, durante una semana de enero, se registran **9.800 defunciones**. El modelo de línea de base, ajustado con los cinco inviernos anteriores y la población actual, esperaba **8.000** (intervalo de predicción del 95 %: 7.600-8.400). La región tiene 5 millones de habitantes.

1. **Exceso absoluto** = 9.800 − 8.000 = **1.800 muertes**.
2. **P-score** = 1.800 / 8.000 × 100 = **22,5 %**.
3. **Tasa de exceso** = 1.800 / 5.000.000 × 100.000 = **36 por 100.000 habitantes**.
4. **¿Es significativo?** Sí: 9.800 está muy por encima del límite superior del intervalo de predicción (8.400). Si se hubieran observado 8.300 muertes, el «exceso» de 300 estaría dentro de la variabilidad esperable.
5. **Rango del exceso:** usando los extremos del intervalo, entre 9.800 − 8.400 = 1.400 y 9.800 − 7.600 = 2.200 muertes.

Si en esa misma semana solo se han notificado 1.000 muertes confirmadas por gripe, las otras 800 pueden deberse a gripe no diagnosticada, a complicaciones cardiovasculares desencadenadas por la infección, a la saturación de los servicios o a otras causas (frío, otros virus).

## Cómo se interpreta

| Resultado | Lectura |
|---|---|
| Exceso positivo fuera del intervalo esperado | Algo ha aumentado la mortalidad por encima de lo habitual |
| Exceso negativo (déficit) | Han muerto menos personas de lo esperado (por ejemplo, una temporada de gripe suave, o el periodo tras un gran exceso) |
| Exceso mucho mayor que las muertes notificadas por la causa | Infradiagnóstico, efectos indirectos o ambos |
| Exceso seguido de déficit | Posible **efecto cosecha**: el suceso adelantó unas semanas la muerte de personas muy frágiles |

El exceso de mortalidad es un **saldo neto**: suma las muertes directas e indirectas y resta las evitadas. Durante los confinamientos de 2020, por ejemplo, bajaron las muertes por [lesiones de tráfico](../../enfermedades/lesiones-por-trafico/) y por algunas infecciones, lo que redujo en parte el exceso total.

## Ejemplos reales

### COVID-19

- **Mundo:** la OMS estimó unos **14,9 millones de muertes en exceso** (rango 13,3-16,6 millones) asociadas a la pandemia en 2020 y 2021, frente a 5,4 millones de muertes notificadas por [COVID-19](../../enfermedades/covid-19/): casi tres veces más (Msemburi y cols., *Nature*, 2023).
- **España:** el INE contabilizó 493.776 defunciones en 2020, un 17,9 % más que en 2019. Este aumento bruto no equivale exactamente al exceso, porque una población que envejece tiene cada año algo más de muertes esperadas; por eso los modelos dan cifras algo distintas.

### Olas de calor

- **España, verano de 2025:** MoMo estimó **3.832 muertes atribuibles al calor** entre el 16 de mayo y el 30 de septiembre, frente a 2.042 en 2024; casi el 96 % en mayores de 65 años. En el mismo periodo solo se confirmaron 25 fallecimientos por golpe de calor (Ministerio de Sanidad, octubre de 2025). La diferencia ilustra por qué el exceso es imprescindible: el calor mata sobre todo **descompensando enfermedades cardiovasculares y respiratorias**, y esas muertes se certifican con otra causa. Más detalle en [calor extremo y salud](../../enfermedades/calor-extremo-y-salud/) y en [cambio climático y salud](../../enfermedades/cambio-climatico-y-salud/).
- **Europa, verano de 2024:** un estudio liderado por ISGlobal estimó **62.775 muertes** relacionadas con el calor en 32 países europeos (IC 95 %: 36.765-84.379), 6.743 de ellas en España (Janoš y cols., *Nature Medicine*, 2025). Que esa cifra para España más que triplique la de MoMo para el mismo verano no indica que una de las dos esté mal: miden cosas distintas (todo el efecto de la temperatura frente a las muertes atribuibles a días de calor extremo) con modelos distintos. Es la mejor lección sobre la **importancia de la definición y de la línea de base**.

**Cuidado con la interpretación**: las estimaciones de exceso de las últimas semanas son siempre provisionales. Los registros tardan en llegar (retraso de notificación), así que las cifras recientes suelen **subir** al consolidarse, y los propios sistemas como MoMo advierten de que sus valores pueden revisarse.

## Errores frecuentes de interpretación

1. **«El exceso son las muertes causadas por el virus».** No. Es un balance de todas las causas; incluye efectos indirectos y descuenta muertes evitadas. Para atribuir causas hacen falta otros análisis.
2. **Comparar países con cifras absolutas.** Un país grande siempre tendrá más muertes en exceso. Hay que usar tasas por 100.000, P-scores o, mejor aún, tasas [estandarizadas por edad](../estandarizacion-de-tasas/).
3. **Ignorar la línea de base.** Dos equipos con métodos distintos pueden obtener excesos muy diferentes para el mismo país; la media simple de años previos tiende a sobrestimar el exceso en poblaciones que envejecen.
4. **Leer las últimas semanas como definitivas** (ver el retraso de notificación).
5. **Olvidar el efecto cosecha.** Un exceso seguido de un déficit no significa que el problema «no fuera para tanto»: muchas de esas personas perdieron semanas o meses de vida, no días.
6. **Confundir exceso de mortalidad con [letalidad](../tasas-de-mortalidad-y-letalidad/).** La letalidad es la proporción de casos que mueren; el exceso no necesita conocer los casos.

## Relación con otras medidas

- Es la base para estimar la carga de la gripe estacional cuando no se puede confirmar cada caso, junto con la [vigilancia sindrómica y centinela](../../vigilancia-y-control/vigilancia-sindromica-y-centinela/).
- Las muertes en exceso se traducen en pérdida de [esperanza de vida](../esperanza-de-vida/) y en [años de vida ajustados por discapacidad](../anos-de-vida-ajustados-por-discapacidad/).
- Depende de buenos [registros de mortalidad](../../vigilancia-y-control/registros-de-cancer-y-de-mortalidad/) y forma parte de la [vigilancia epidemiológica](../../vigilancia-y-control/vigilancia-epidemiologica/) que coordinan el [CNE y la RENAVE](../../guias-y-recursos/centro-nacional-de-epidemiologia-y-renave/).
- Comunicarlo bien, con su incertidumbre, es un reto de [comunicación de riesgos](../../vigilancia-y-control/comunicacion-de-riesgos/).

## Preguntas de examen típicas

**1. En un mes se observan 4.400 muertes y se esperaban 4.000. ¿Cuál es el P-score?**
(4.400 − 4.000) / 4.000 × 100 = **10 %**.

**2. ¿Por qué se usa la mortalidad por todas las causas y no solo las muertes atribuidas a la enfermedad?**
Porque no depende de la capacidad diagnóstica ni de los criterios de certificación, y capta también los efectos indirectos; así se pueden comparar países y periodos.

**3. Tras una ola de calor con exceso de mortalidad, las semanas siguientes muestran mortalidad por debajo de lo esperado. ¿Cómo se llama este fenómeno?**
Efecto cosecha (o desplazamiento de la mortalidad).

## Fuentes

1. Msemburi W, Karlinsky A, Knutson V, et al. The WHO estimates of excess mortality associated with the COVID-19 pandemic. *Nature*. 2023;613:130-137. doi:10.1038/s41586-022-05522-2.
2. World Health Organization. [14.9 million excess deaths associated with the COVID-19 pandemic in 2020 and 2021](https://www.who.int/news/item/05-05-2022-14.9-million-excess-deaths-were-associated-with-the-COVID-19-pandemic-in-2020-and-2021). Nota de prensa, 5 de mayo de 2022.
3. Ministerio de Sanidad. En 2025 la mortalidad atribuida al calor aumentó un 87 % y los episodios de calor extremo un 73 % respecto a 2024. Nota de prensa, 2 de octubre de 2025.
4. Centro Nacional de Epidemiología, ISCIII. [MoMo: vigilancia de la mortalidad diaria por todas las causas](https://momo.isciii.es/). Consultado en 2026.
5. Janoš T, et al. Heat-related mortality in Europe during 2024 and health emergency forecasting to reduce preventable deaths. *Nat Med*. 2025;31(12):4065-4074. doi:10.1038/s41591-025-03954-7.
6. Instituto Nacional de Estadística (INE). Defunciones según la causa de muerte. Año 2020. Nota de prensa, 2021.
7. Karlinsky A, Kobak D. Tracking excess mortality across countries during the COVID-19 pandemic with the World Mortality Dataset. *eLife*. 2021;10:e69336.
8. Serfling RE. Methods for current statistical analysis of excess pneumonia-influenza deaths. *Public Health Rep*. 1963;78:494-506.
9. Celentano DD, Szklo M, Farag Y. *Gordis Epidemiology*. 7.ª ed. Filadelfia: Elsevier; 2024.

*Fuentes revisadas y actualizadas en diciembre de 2026.*
