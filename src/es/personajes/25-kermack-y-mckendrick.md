---
title: Kermack y McKendrick
desc: Un químico que se quedó ciego a los 26 años y un médico militar apasionado por las matemáticas que en 1927 publicaron en Edimburgo la teoría matemática de las epidemias de la que nacen el modelo SIR, el concepto de umbral epidémico y buena parte de la modelización actual.
vida: 1898-1970 / 1876-1943
pais: Reino Unido (Escocia)
campo: Epidemiología matemática, bioquímica, medicina
aporte: Formularon la teoría matemática de las epidemias, con el umbral epidémico y el modelo SIR como caso particular
premio: Kermack, miembro de la Royal Society (1944)
img: person-kermack-mckendrick
img_alt: Retrato fotográfico de Anderson Gray McKendrick hacia 1940
grupo: Pioneros
rel: conceptos-y-metodos/modelos-epidemiologicos, calculadoras/simulador-sir-de-una-epidemia, conceptos-y-metodos/numero-reproductivo-basico-y-efectivo, conceptos-y-metodos/inmunidad-de-grupo, personajes/ronald-ross, brotes-y-pandemias/pandemia-de-covid-19
---
**En resumen**

- **Quiénes fueron:** **William Ogilvy Kermack**, químico escocés, y **Anderson Gray McKendrick**, médico del Servicio Médico de la India, que trabajaron juntos en el laboratorio del Real Colegio de Médicos de Edimburgo.
- **Su gran aportación:** En **1927** publicaron *A contribution to the mathematical theory of epidemics*, que demostró que una epidemia solo despega si la densidad de susceptibles supera un **umbral**, y que termina antes de que todos se hayan infectado.
- **Por qué importan en epidemiología:** Su teoría es la base de los [modelos epidemiológicos](../../conceptos-y-metodos/modelos-epidemiologicos/) compartimentales, del [número reproductivo básico](../../conceptos-y-metodos/numero-reproductivo-basico-y-efectivo/) y de la [inmunidad de grupo](../../conceptos-y-metodos/inmunidad-de-grupo/).
- **Cuidado con:** Su modelo es más general que el SIR que se enseña hoy; el SIR es solo su caso más sencillo.

## Quiénes fueron

**Anderson Gray McKendrick** nació en **Edimburgo** el **8 de septiembre de 1876**, hijo del fisiólogo John Gray McKendrick. Estudió Medicina en Glasgow (1900) e ingresó en el **Indian Medical Service**. Trabajó con [Ronald Ross](../ronald-ross/), de quien heredó el interés por aplicar las matemáticas a la medicina, y dirigió el Instituto Pasteur de **Kasauli** (1914-1920), dedicado sobre todo a la [rabia](../../enfermedades/rabia/). Desde la India publicó modelos de crecimiento bacteriano y de procesos de nacimiento y muerte. Enfermo, volvió a Escocia en 1920 y dirigió el laboratorio del **Royal College of Physicians of Edinburgh** hasta su muerte, el **30 de mayo de 1943**, en Carrbridge.

**William Ogilvy Kermack** nació el **26 de abril de 1898** en **Kirriemuir** (Escocia). Estudió Matemáticas y Filosofía Natural en Aberdeen y se hizo químico. En 1921 entró en el laboratorio de Edimburgo. El **2 de junio de 1924**, trabajando solo, le explotó una preparación y el álcali le quemó los ojos: quedó **ciego para siempre** a los 26 años. Siguió investigando con ayuda de colaboradores que le leían y escribían, y con una memoria y un cálculo mental excepcionales. Fue catedrático de Química Biológica en Aberdeen (1949-1968) y murió el **20 de julio de 1970**, en su despacho.

## Su gran aportación: la teoría matemática de las epidemias

### El problema

¿Por qué termina una epidemia? A principios del siglo XX había dos explicaciones habituales: que se agotaban los susceptibles o que el microbio perdía virulencia. Kermack y McKendrick demostraron matemáticamente que **no hace falta ninguna de las dos**.

### El modelo

Dividieron la población en tres grupos: **susceptibles (S)**, **infectados (I)** y **retirados (R)**, por curación con inmunidad, aislamiento o muerte. En su versión más sencilla, con tasas constantes:

| Ecuación (en texto) | Qué significa |
|---|---|
| dS/dt = -β·S·I | Los susceptibles se infectan al contactar con infectados (ley de acción de masas) |
| dI/dt = β·S·I - γ·I | Los infectados aumentan por contagio y disminuyen al retirarse |
| dR/dt = γ·I | Los infectados se retiran a un ritmo γ (1/γ es la duración media de la infecciosidad) |

### Las dos grandes conclusiones

1. **El teorema del umbral.** La epidemia solo crece si el número inicial de susceptibles supera el valor γ/β. Dicho de otro modo, si β·S/γ es mayor que 1: es lo que hoy llamamos **R0** (o Rt, cuando hay inmunidad previa).
2. **El tamaño final.** La epidemia se apaga cuando los susceptibles bajan del umbral, no cuando se acaban: **siempre queda gente sin infectar**. La ecuación del tamaño final permite calcular qué proporción se infectará en total.

Su modelo original era más general: permitía que la infecciosidad y la probabilidad de retirarse **dependieran del tiempo transcurrido desde la infección**. Esa versión, olvidada durante décadas, ha vuelto a usarse en el estudio de la [COVID-19](../../brotes-y-pandemias/pandemia-de-covid-19/).

### La peste de Bombay

Como ejemplo aplicaron el modelo a las muertes semanales por peste en **Bombay en 1905-1906** y obtuvieron una curva muy parecida a la observada. Hoy se sabe que el ajuste tenía truco: la peste se transmitía sobre todo a través de ratas y pulgas, no de persona a persona.

## Otras aportaciones

- **Endemicidad (1932-1933).** En dos continuaciones del artículo estudiaron cómo una infección se mantiene endémica con la llegada de nuevos susceptibles.
- **Cohortes de mortalidad (1934).** Con P. L. McKinlay publicaron en *The Lancet* un análisis de la mortalidad de Gran Bretaña y Suecia que mostraba que cada **generación** conserva su nivel de riesgo, en paralelo a los trabajos de [Wade Hampton Frost](../wade-hampton-frost/).
- **McKendrick, matemático.** Su artículo de 1926 *Applications of mathematics to medical problems* contiene la ecuación de McKendrick-von Foerster para poblaciones estructuradas por edad.
- **Kermack, químico.** Antes de quedarse ciego colaboró con Robert Robinson en la notación de las «flechas curvas» que usan los químicos orgánicos.

## Mitos y anécdotas

- **«Inventaron el modelo SIR».** En parte. La acción de masas ya la había aplicado William Hamer al sarampión (1906), y Ross y Hudson habían escrito ecuaciones de epidemias. La aportación de Kermack y McKendrick fue el teorema del umbral y del tamaño final con una teoría general.
- **Un ciego haciendo cálculo.** Es cierto y está documentado: buena parte de su obra matemática la hizo Kermack sin poder ver, dictando y calculando de memoria.

## Su legado hoy

Cada vez que un organismo de salud pública estima Rt, calcula la cobertura de vacunación necesaria con la [calculadora de inmunidad de grupo](../../calculadoras/calculadora-de-inmunidad-de-grupo/) o proyecta escenarios de una [pandemia](../../vigilancia-y-control/preparacion-ante-pandemias/), está usando la lógica de 1927. Puedes reproducir sus curvas con el [simulador SIR](../../calculadoras/simulador-sir-de-una-epidemia/) de esta web.

**Cuidado con la interpretación:** el SIR supone una población homogénea donde todos se mezclan por igual. La realidad (edades, redes de contactos, [medidas no farmacológicas](../../vigilancia-y-control/medidas-no-farmacologicas/), cambios de conducta) exige modelos más ricos; un modelo es una herramienta para razonar, no una predicción.

## Fuentes

1. Kermack WO, McKendrick AG. A contribution to the mathematical theory of epidemics. *Proc R Soc Lond A*. 1927;115(772):700-721.
2. Kermack WO, McKendrick AG, McKinlay PL. Death-rates in Great Britain and Sweden: some general regularities and their significance. *Lancet*. 1934;223(5770):698-703.
3. Davidson JN. William Ogilvy Kermack, 1898-1970. *Biogr Mem Fellows R Soc*. 1971;17:399-429.
4. Heesterbeek JAP, Dietz K. The concept of R0 in epidemic theory. *Stat Neerl*. 1996;50(1):89-110.
5. Breda D, Diekmann O, de Graaf WF, Pugliese A, Vermiglio R. On the formulation of epidemic models (an appraisal of Kermack and McKendrick). *J Biol Dyn*. 2012;6(Suppl 2):103-117.
