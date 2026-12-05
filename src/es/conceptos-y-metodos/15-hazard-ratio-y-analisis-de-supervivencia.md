---
title: Hazard ratio y análisis de supervivencia
desc: Cómo se analizan los datos de «tiempo hasta el evento»: censura, curvas de Kaplan-Meier, prueba log-rank, modelo de Cox y hazard ratio. Ejemplo resuelto paso a paso, cómo leer un HR, sus trampas y por qué la supervivencia a cinco años engaña con los cribados.
img: concep-hazard-ratio-y-analisis-de-
img_alt: Curvas de supervivencia de Kaplan-Meier
img_pie: Las curvas de Kaplan-Meier muestran la proporción de personas libres del evento a lo largo del seguimiento.
health: si
grupo: Medir la asociación
rel: conceptos-y-metodos/riesgo-relativo, conceptos-y-metodos/estudios-de-cohortes, conceptos-y-metodos/ensayos-clinicos-aleatorizados, conceptos-y-metodos/sesgos-en-epidemiologia, guias-y-recursos/consort, enfermedades/cancer
---
**En resumen**

- **Qué mide:** El análisis de supervivencia estudia **cuánto tiempo** pasa hasta un evento (muerte, recaída, infección), aprovechando la información de quienes no lo han sufrido al acabar el seguimiento. El **hazard ratio (HR)** compara la velocidad instantánea a la que ocurre el evento en dos grupos.
- **Cómo se calcula:** La curva de **Kaplan-Meier** multiplica, en cada momento en que hay un evento, la proporción de supervivientes entre quienes seguían en riesgo. El HR se estima casi siempre con el **modelo de regresión de Cox**.
- **Cómo se interpreta:** HR = 1, no hay diferencia; HR = 0,7, en cada momento el evento ocurre un 30 % más despacio en el grupo tratado; HR = 2, al doble de velocidad. Siempre con su intervalo de confianza y junto a las curvas.
- **Errores frecuentes:** Leer el HR como un riesgo relativo acumulado, olvidar que supone riesgos proporcionales, ignorar la censura informativa y comparar supervivencias a cinco años entre poblaciones con y sin cribado.

## Para qué sirve el análisis de supervivencia

En muchos estudios no basta con saber **si** ocurre un evento: importa **cuándo**. Dos tratamientos pueden tener la misma mortalidad a los diez años, pero uno puede retrasar la muerte varios años. Además, en los [estudios de cohortes](../estudios-de-cohortes/) y en los [ensayos clínicos](../ensayos-clinicos-aleatorizados/) los participantes entran en momentos distintos, algunos abandonan y otros siguen vivos al final del estudio.

Esos participantes de los que solo sabemos que **seguían libres del evento hasta cierto momento** están **censurados**. No se pueden descartar (se perdería información y se sesgaría el resultado) ni contar como si hubieran sobrevivido para siempre. El análisis de supervivencia resuelve el problema: cada persona aporta información mientras está en observación. Es heredero directo de la [tabla de vida](../esperanza-de-vida/) de la demografía y del concepto de persona-tiempo que sostiene las tasas de [incidencia](../incidencia-y-prevalencia/).

**Importante**: los métodos suponen que la **censura es no informativa**, es decir, que quien sale del estudio tiene el mismo pronóstico que quien sigue. Si los pacientes abandonan porque empeoran, la supervivencia se sobrestima.

## La curva de Kaplan-Meier

Publicada por Edward Kaplan y Paul Meier en 1958, estima la probabilidad de seguir libre del evento a lo largo del tiempo. En cada momento en que ocurre al menos un evento:

- **S(t) = S(t anterior) × (1 − d / n)**, donde **d** son los eventos en ese momento y **n** las personas que seguían en riesgo justo antes.

Los censurados no cuentan como eventos, pero salen del grupo en riesgo a partir de su censura.

### Ejemplo numérico (ejemplo inventado)

Diez pacientes seguidos en meses. Tiempos: 2, 3+, 4, 5, 5, 7+, 8, 9+, 10, 12+ (el signo + indica censura: el paciente seguía vivo cuando se perdió o terminó el estudio).

| Mes | En riesgo (n) | Eventos (d) | Cálculo | S(t) |
|---|---|---|---|---|
| 2 | 10 | 1 | 1 × 9/10 | **0,900** |
| 3 | — | censura | sale 1 del grupo en riesgo | 0,900 |
| 4 | 8 | 1 | 0,900 × 7/8 | **0,788** |
| 5 | 7 | 2 | 0,788 × 5/7 | **0,563** |
| 7 | — | censura | sale 1 | 0,563 |
| 8 | 4 | 1 | 0,563 × 3/4 | **0,422** |
| 9 | — | censura | sale 1 | 0,422 |
| 10 | 2 | 1 | 0,422 × 1/2 | **0,211** |
| 12 | — | censura | sale 1 | 0,211 |

Lectura: la probabilidad estimada de seguir vivo a los 6 meses es del 56 %; la **mediana de supervivencia** (primer momento en que la curva baja del 50 %) es de **8 meses**. Si se hubieran descartado los censurados, o se hubieran contado como supervivientes, el resultado sería distinto y sesgado.

Para comparar dos curvas se usa la **prueba log-rank**, que contrasta los eventos observados y esperados en cada momento si no hubiera diferencias entre grupos.

## El hazard y el hazard ratio

El **hazard** (función de riesgo instantáneo) es la **velocidad** a la que ocurre el evento en un instante entre quienes todavía no lo han sufrido: algo así como una [tasa de incidencia](../incidencia-y-prevalencia/) en un intervalo muy corto. El **hazard ratio** es el cociente de los hazards de dos grupos:

- **HR = hazard en el grupo A / hazard en el grupo B**

En 1972, David Cox propuso el **modelo de riesgos proporcionales**, que estima el HR ajustando por otras variables (edad, sexo, gravedad) sin necesidad de especificar la forma de la curva de riesgo basal. Es, con mucho, el modelo más usado en investigación clínica y epidemiológica.

### Ejemplo numérico (ejemplo inventado)

En un ensayo, el hazard de muerte es constante: **0,02 al mes** con el fármaco y **0,04 al mes** con placebo.

1. **HR** = 0,02 / 0,04 = **0,5**: en cada momento, los tratados mueren a la mitad de velocidad.
2. Con hazard constante, la mediana de supervivencia es ln(2) / hazard: con placebo, 0,693 / 0,04 = **17,3 meses**; con el fármaco, 0,693 / 0,02 = **34,7 meses**.
3. **Proporción de muertos a los 12 meses** = 1 − exp(−hazard × 12): con placebo, 1 − exp(−0,48) = **38 %**; con el fármaco, 1 − exp(−0,24) = **21 %**.
4. El **riesgo relativo** a 12 meses es 21 / 38 = **0,56**, no 0,5: el HR y el RR acumulado se parecen, pero no son iguales, y se separan más cuanto más frecuente es el evento.

## Cómo se interpreta

| Valor del HR | Interpretación |
|---|---|
| HR = 1 | Misma velocidad de eventos en ambos grupos |
| HR < 1 | Los eventos ocurren más despacio en el grupo de interés (p. ej., HR 0,75: un 25 % menos de hazard) |
| HR > 1 | Los eventos ocurren más deprisa (p. ej., HR 1,26: un 26 % más de hazard) |
| IC 95 % que incluye el 1 | Compatible con ausencia de diferencia |

El HR de 1,26 para el cáncer de mama invasivo en el ensayo Women's Health Initiative (2002) se estimó con un modelo de Cox; su traducción absoluta fueron 38 frente a 30 casos por 10.000 mujeres y año, el ejemplo clásico de que hay que acompañar las medidas relativas de las absolutas (ver [riesgo relativo](../riesgo-relativo/)).

**Cuidado con la interpretación**: un HR resume en un único número todo el seguimiento **solo si los riesgos son proporcionales**, es decir, si el cociente se mantiene constante en el tiempo. Si las curvas se cruzan (por ejemplo, una cirugía con mortalidad inicial alta y beneficio posterior), el HR medio puede no representar a nadie.

## Errores frecuentes y trampas

1. **Leer el HR como un riesgo relativo acumulado.** Un HR de 0,5 no significa que muera «la mitad» al final del estudio; el porcentaje acumulado depende de la duración y de la frecuencia del evento.
2. **Decir que el tratamiento «duplica la supervivencia».** Solo si el hazard es constante se duplica la mediana; en general no se puede deducir.
3. **No comprobar los riesgos proporcionales** (residuos de Schoenfeld, curvas log-log). Si no se cumplen, conviene mostrar HR por periodos o usar el **tiempo medio de supervivencia restringido (RMST)**, la superficie bajo la curva hasta un tiempo dado, que se expresa en meses ganados y es más fácil de explicar.
4. **El HR está sometido a sesgo de selección incorporado.** Con el tiempo, los más frágiles del grupo con peor pronóstico van muriendo y los supervivientes de ambos grupos dejan de ser comparables; por eso Miguel Hernán advirtió de los «peligros de los hazard ratios» y recomienda presentar curvas y riesgos absolutos.
5. **Sesgo de tiempo inmortal.** En estudios observacionales, clasificar como «tratado» desde el inicio a quien empezó el tratamiento meses después atribuye a ese grupo un tiempo en que, por definición, no podía morir, y crea beneficios ficticios (ver [sesgos en epidemiología](../sesgos-en-epidemiologia/)).
6. **Riesgos competitivos.** Si se estudia la muerte por cáncer en personas mayores, la muerte por otras causas impide observar el evento; tratarla como censura sobrestima el riesgo. Hay métodos específicos (incidencia acumulada, modelo de Fine y Gray).
7. **Supervivencia a cinco años y cribados.** Un [cribado](../criterios-de-un-buen-cribado/) adelanta el diagnóstico (**sesgo de adelanto diagnóstico**) y detecta tumores lentos o que nunca darían síntomas ([sobrediagnóstico](../sobrediagnostico/)). La supervivencia a cinco años aumenta aunque nadie viva más. Para evaluar un cribado, como el [de cáncer de mama](../../prevencion-y-salud-publica/cribado-de-cancer-de-mama/), hay que mirar la **mortalidad** por esa causa en la población, no la supervivencia de los diagnosticados.

## Relación con otras medidas

- Los [registros de cáncer](../../vigilancia-y-control/registros-de-cancer-y-de-mortalidad/) publican la **supervivencia neta** de cada tumor, que corrige por la mortalidad esperada de la población general; es la base de las comparaciones internacionales sobre [cáncer](../../enfermedades/cancer/).
- A partir de las curvas se pueden calcular diferencias de riesgo a un tiempo dado y el [número necesario a tratar](../numero-necesario-a-tratar/) a ese plazo.
- La guía [CONSORT](../../guias-y-recursos/consort/), actualizada en 2025, pide que los ensayos informen, para cada desenlace, del tamaño del efecto con su precisión y, en desenlaces binarios, tanto de medidas relativas como absolutas.
- Los HR, como cualquier asociación observacional, pueden reflejar [confusión](../confusion-y-modificacion-del-efecto/); el modelo de Cox ajusta por las variables medidas, no por las desconocidas.

## Preguntas de examen típicas

**1. ¿Qué es un dato censurado y por qué no se puede eliminar del análisis?**
Una persona de la que solo se sabe que no había tenido el evento hasta su último contacto. Eliminarla desperdicia información y sesga la estimación, porque se pierden sobre todo personas con seguimientos largos sin eventos.

**2. Un ensayo da HR = 0,80 (IC 95 %: 0,68-0,94) para la mortalidad. ¿Cómo lo interpretas?**
En cada momento del seguimiento, el hazard de muerte es un 20 % menor con el tratamiento; el intervalo no incluye el 1, así que la diferencia es estadísticamente significativa. Para valorar su importancia práctica hacen falta los riesgos absolutos.

**3. Tras implantar un cribado, la supervivencia a cinco años de un cáncer sube del 60 % al 80 %, pero la mortalidad por ese cáncer no cambia. ¿Qué ha pasado?**
Probablemente, sesgo de adelanto diagnóstico y sobrediagnóstico: se diagnostica antes y se detectan tumores indolentes, sin que se eviten muertes.

## Fuentes

1. Celentano DD, Szklo M, Farag Y. *Gordis Epidemiology*. 7.ª ed. Filadelfia: Elsevier; 2024.
2. Hopewell S, Chan AW, Collins GS, et al. CONSORT 2025 statement: updated guideline for reporting randomised trials. *BMJ*. 2025;389:e081123.
3. Kaplan EL, Meier P. Nonparametric estimation from incomplete observations. *J Am Stat Assoc*. 1958;53:457-481.
4. Cox DR. Regression models and life-tables. *J R Stat Soc Series B*. 1972;34:187-220.
5. Hernán MA. The hazards of hazard ratios. *Epidemiology*. 2010;21:13-15.
6. Royston P, Parmar MK. Restricted mean survival time: an alternative to the hazard ratio for the design and analysis of randomized trials with a time-to-event outcome. *BMC Med Res Methodol*. 2013;13:152.
7. Suissa S. Immortal time bias in pharmaco-epidemiology. *Am J Epidemiol*. 2008;167:492-499.
8. Fine JP, Gray RJ. A proportional hazards model for the subdistribution of a competing risk. *J Am Stat Assoc*. 1999;94:496-509.
9. Writing Group for the Women's Health Initiative Investigators. Risks and benefits of estrogen plus progestin in healthy postmenopausal women. *JAMA*. 2002;288:321-333.

*Fuentes revisadas y actualizadas en diciembre de 2026.*
