---
title: Esperanza de vida
desc: Cuántos años viviría de media una persona si a lo largo de su vida se mantuvieran las tasas de mortalidad de hoy. Cómo se calcula con una tabla de vida, cómo se interpreta, por qué no es una predicción y qué errores se repiten en la prensa.
img: concep-esperanza-de-vida
img_alt: Mapa mundial de la esperanza de vida en 2020
img_pie: La esperanza de vida resume en una sola cifra la mortalidad de todas las edades de una población.
health: si
grupo: Medir la enfermedad
rel: conceptos-y-metodos/tasas-de-mortalidad-y-letalidad, conceptos-y-metodos/estandarizacion-de-tasas, conceptos-y-metodos/anos-de-vida-ajustados-por-discapacidad, conceptos-y-metodos/exceso-de-mortalidad, prevencion-y-salud-publica/desigualdades-sociales-en-salud, personajes/john-graunt
---
**En resumen**

- **Qué mide:** El número medio de años que viviría una persona de una edad dada si, durante el resto de su vida, se enfrentara a las tasas de mortalidad por edad observadas en un periodo concreto. Al nacer, resume en una cifra la mortalidad de todas las edades.
- **Cómo se calcula:** Con una **tabla de vida**: a partir de las tasas de mortalidad por edad se sigue a una cohorte ficticia (por ejemplo, 100.000 nacidos), se suman los años vividos por todos sus miembros y se dividen entre los supervivientes a cada edad.
- **Cómo se interpreta:** Es un indicador sintético de la salud de una población, que no depende de su estructura de edades. En España fue de **84,01 años en 2024** (INE, 2025).
- **Errores frecuentes:** Leerla como una predicción de cuánto vivirá un recién nacido, o creer que una esperanza de vida de 35 años significa que los adultos morían a los 35.

## Qué es la esperanza de vida

La **esperanza de vida a la edad x** (ex) es el número medio de años que le quedan por vivir a una persona que ha alcanzado esa edad, **suponiendo que las tasas de mortalidad por edad del periodo estudiado se mantienen constantes** durante el resto de su vida. La más citada es la **esperanza de vida al nacer** (e0), pero se calcula para cualquier edad: a los 65 años, por ejemplo, informa de cuántos años de jubilación cabe esperar de media.

Su origen está en las tablas de mortalidad que [John Graunt](../../personajes/john-graunt/) construyó en 1662 con los boletines de defunciones de Londres, y en la tabla de vida que el astrónomo Edmond Halley publicó en 1693 con datos de Breslau. En el siglo XIX, [William Farr](../../personajes/william-farr/) la convirtió en una herramienta rutinaria del registro civil inglés para comparar la salud de distritos ricos y pobres.

Su gran ventaja frente a la [tasa bruta de mortalidad](../tasas-de-mortalidad-y-letalidad/) es que **no depende de la estructura de edades** de la población: un país envejecido tiene una tasa bruta alta aunque su gente viva mucho, mientras que la esperanza de vida, que se construye con las tasas específicas por edad, permite comparar países y épocas sin necesidad de [estandarizar](../estandarizacion-de-tasas/).

## Cómo se calcula: la tabla de vida

### Esperanza de vida del periodo y de la cohorte

- **Esperanza de vida del periodo (o transversal):** usa las tasas de mortalidad por edad de un año (o de un trienio) y las aplica a una cohorte imaginaria. Es la que publican el INE, la OMS o la Oficina de Estadística británica (ONS). Describe la mortalidad **de ese momento**.
- **Esperanza de vida de la cohorte (o generacional):** sigue a una generación real (los nacidos en 1930, por ejemplo) hasta que muere el último. Solo puede calcularse por completo para generaciones ya extinguidas, o proyectarse con supuestos sobre la mortalidad futura.

### Columnas de una tabla de vida

| Símbolo | Significado |
|---|---|
| qx | Probabilidad de morir entre la edad x y x + n |
| lx | Supervivientes a la edad exacta x (de una cohorte inicial, a menudo 100.000) |
| dx | Defunciones entre x y x + n: dx = lx − lx+n |
| Lx | Años-persona vividos entre x y x + n (aprox. n × (lx + lx+n) / 2) |
| Tx | Años-persona que quedan por vivir desde x: suma de todos los L desde x hasta el final |
| ex | Esperanza de vida a la edad x: **ex = Tx / lx** |

Las tasas de mortalidad por edad (mx) se transforman en probabilidades (qx) y, a partir de ahí, todo es aritmética. Para el último grupo de edad, abierto (por ejemplo, 85 y más), los años vividos se estiman como lx / mx.

### Ejemplo numérico (ejemplo inventado, simplificado)

Una cohorte ficticia de **1.000 nacidos** pasa por grupos de edad de 20 años. Los supervivientes son: 1.000 al nacer, 980 a los 20, 950 a los 40, 850 a los 60 y 500 a los 80. Suponemos que quienes llegan a los 80 viven, de media, 8 años más.

| Edad | lx | Lx (años-persona) | Cálculo |
|---|---|---|---|
| 0-19 | 1.000 | 19.800 | 20 × (1.000 + 980) / 2 |
| 20-39 | 980 | 19.300 | 20 × (980 + 950) / 2 |
| 40-59 | 950 | 18.000 | 20 × (950 + 850) / 2 |
| 60-79 | 850 | 13.500 | 20 × (850 + 500) / 2 |
| 80 y más | 500 | 4.000 | 500 × 8 |

Paso a paso:

1. **T0** = 19.800 + 19.300 + 18.000 + 13.500 + 4.000 = **74.600** años-persona.
2. **e0** = 74.600 / 1.000 = **74,6 años**.
3. **T60** = 13.500 + 4.000 = 17.500; **e60** = 17.500 / 850 = **20,6 años**. Es decir, quien llega a los 60 alcanzará de media los **80,6 años**, más que la esperanza de vida al nacer.
4. **e80** = 4.000 / 500 = **8 años**.

El paso 3 muestra una propiedad clave: **la edad media esperada de muerte aumenta a medida que se sobrevive**, porque quienes llegan a una edad ya han «superado» los riesgos de las anteriores.

## Cómo se interpreta

| Situación | Qué significa |
|---|---|
| e0 sube de un año a otro | Ha bajado la mortalidad en alguna edad (o en varias) |
| e0 cae de forma brusca | Ha habido un [exceso de mortalidad](../exceso-de-mortalidad/) (epidemia, guerra, ola de calor) |
| e0 baja pero e65 se mantiene | La mortalidad ha aumentado en jóvenes o en la infancia |
| Gran diferencia entre barrios o grupos sociales | [Desigualdades sociales en salud](../../prevencion-y-salud-publica/desigualdades-sociales-en-salud/) |
| e0 alta pero esperanza de vida en buena salud baja | Se vive mucho, pero con años de enfermedad o discapacidad |

### Las cifras actuales

- **España:** la esperanza de vida al nacer fue de **84,01 años en 2024**, un máximo histórico: **81,38 en hombres y 86,53 en mujeres** (INE, nota de prensa de noviembre de 2025). Los datos provisionales de 2025 la sitúan en 84,05 años. En 2020, por la [COVID-19](../../enfermedades/covid-19/), cayó más de un año, y se recuperó en los años siguientes.
- **Reino Unido:** 79,1 años en hombres y 83,0 en mujeres en el periodo 2022-2024 (ONS, diciembre de 2025).
- **Mundo:** según la OMS (*World Health Statistics* 2024 y 2025), la esperanza de vida mundial cayó 1,8 años entre 2019 y 2021, hasta **71,4 años**, la mayor caída desde la Segunda Guerra Mundial. El estudio GBD 2023 (*Lancet*, 2025) estima que en 2023 volvió a niveles prepandémicos: **76,3 años en mujeres y 71,5 en hombres**, con unos 83 años en las regiones de renta alta frente a unos 62 en el África subsahariana.

**Cuidado con la interpretación**: las cifras de distintas fuentes no siempre coinciden (por ejemplo, la OMS y el GBD usan métodos y datos distintos). Cita siempre la fuente, el año de referencia y si se trata de datos provisionales.

## Indicadores relacionados

- **Esperanza de vida en buena salud (HALE) y años de vida libres de discapacidad:** restan de la esperanza de vida los años vividos con mala salud. Están emparentados con los [años de vida ajustados por discapacidad (AVAD)](../anos-de-vida-ajustados-por-discapacidad/), que el [estudio de Carga Mundial de Enfermedad](../../guias-y-recursos/carga-mundial-de-enfermedad/) usa para comparar enfermedades.
- **Años potenciales de vida perdidos (APVP):** suman los años que faltaban hasta una edad de referencia a cada persona fallecida antes de esa edad. Dan más peso a las muertes jóvenes (lesiones por tráfico, suicidio).
- **Tasas de mortalidad por edad:** son la materia prima de la tabla de vida; se obtienen de los [registros de mortalidad](../../vigilancia-y-control/registros-de-cancer-y-de-mortalidad/) y de las cifras de población.
- **Transición epidemiológica:** el aumento secular de la esperanza de vida es la huella de la [transición epidemiológica y demográfica](../transicion-epidemiologica-y-demografica/), con la caída de la mortalidad infantil por infecciones y el paso al predominio de las enfermedades crónicas.

## Errores frecuentes de interpretación

1. **«Un niño que nace hoy vivirá 84 años».** No necesariamente. La esperanza de vida del periodo supone que la mortalidad de hoy no cambiará. Si sigue bajando, la generación nacida hoy vivirá más; si llega una pandemia, menos. Es una **fotografía de la mortalidad actual**, no un pronóstico.
2. **«En la Edad Media la gente moría a los 35».** Falso. Una esperanza de vida al nacer baja se debía, sobre todo, a la **enorme mortalidad infantil**. Quien superaba la infancia tenía muchas probabilidades de llegar a los 50 o 60 años. En España, a comienzos del siglo XX, la esperanza de vida al nacer no llegaba a 40 años, en buena parte por las muertes de menores de cinco años.
3. **Atribuir a una sola causa los cambios.** Una caída de la esperanza de vida puede venir de muchas causas a la vez; para saber qué edades y causas la explican se usan métodos de **descomposición** (como el de Arriaga).
4. **Comparar grupos pequeños sin intervalo de confianza.** En municipios o barrios pequeños, unas pocas muertes cambian mucho el resultado; la cifra necesita su [intervalo de confianza](../intervalos-de-confianza-y-valor-p/).
5. **Olvidar el gradiente social.** La media nacional oculta diferencias de varios años entre grupos de renta, nivel de estudios o barrios de una misma ciudad, que reflejan los [determinantes de la salud](../determinantes-de-la-salud/).

## Ejemplo real: la COVID-19 en las tablas de vida

La pandemia mostró la sensibilidad del indicador. La OMS calculó que, entre 2019 y 2021, la COVID-19 borró en dos años una década de avances en la esperanza de vida mundial. En España, el INE registró en 2020 una caída superior a un año, más intensa en las comunidades con más muertes durante la primera ola. Su recuperación en 2021-2024 confirma que se trataba de un **efecto del periodo**: las tablas reflejaban la mortalidad extraordinaria de ese año, no un empeoramiento permanente de la salud. Para contarlo de forma visual son muy útiles los gráficos de [Hans Rosling](../../personajes/hans-rosling/) y los datos de [Our World in Data](https://ourworldindata.org/life-expectancy) (ver también [fuentes de datos abiertos de salud](../../guias-y-recursos/fuentes-de-datos-abiertos-de-salud/)).

## Preguntas de examen típicas

**1. La esperanza de vida al nacer de un país es de 70 años y la esperanza de vida a los 60 es de 20 años. ¿Es una contradicción?**
No. Quien llega a los 60 ha sobrevivido a los riesgos de la infancia y la juventud; su edad media esperada de muerte (80 años) es mayor que la esperanza de vida al nacer.

**2. ¿Por qué la esperanza de vida permite comparar países con estructuras de edad distintas sin estandarizar?**
Porque se construye con las tasas específicas por edad aplicadas a una cohorte ficticia común; el peso de cada edad no depende de cuántas personas de esa edad hay en la población real.

**3. Un periódico afirma: «La esperanza de vida cae: los españoles vivirán menos». ¿Qué matizarías?**
Que la esperanza de vida del periodo describe la mortalidad de un año concreto y no predice la vida de nadie; una caída puntual (por ejemplo, en 2020) puede revertirse en cuanto cesa la causa del exceso de muertes.

## Fuentes

1. Instituto Nacional de Estadística (INE). [Movimiento Natural de la Población e Indicadores Demográficos Básicos. Año 2024, datos definitivos](https://www.ine.es/dyngs/Prensa/MNP2024.htm). Nota de prensa, 19 de noviembre de 2025.
2. World Health Organization. [World health statistics 2025: monitoring health for the SDGs](https://www.who.int/publications/i/item/9789240110496). Ginebra: OMS; 2025.
3. World Health Organization. [COVID-19 eliminated a decade of progress in global level of life expectancy](https://www.who.int/news/item/24-05-2024-covid-19-eliminated-a-decade-of-progress-in-global-level-of-life-expectancy). Nota de prensa, 24 de mayo de 2024.
4. GBD 2023 Demographics Collaborators. Global age-sex-specific all-cause mortality and life expectancy estimates for 204 countries and territories and 660 subnational locations, 1950–2023. *Lancet*. 2025;406. doi:10.1016/S0140-6736(25)01330-3.
5. Office for National Statistics (ONS). National life tables – life expectancy in the UK: 2022 to 2024. Londres: ONS; diciembre de 2025.
6. Celentano DD, Szklo M, Farag Y. *Gordis Epidemiology*. 7.ª ed. Filadelfia: Elsevier; 2024.
7. Porta M, ed. *A Dictionary of Epidemiology*. 6.ª ed. Nueva York: Oxford University Press; 2014.

*Fuentes revisadas y actualizadas en diciembre de 2026.*
