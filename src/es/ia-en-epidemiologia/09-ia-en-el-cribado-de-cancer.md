---
title: IA en el cribado de cáncer
desc: La inteligencia artificial ya lee mamografías, señala pólipos en la colonoscopia y analiza TC de pulmón. Qué han demostrado los ensayos (MASAI, ScreenTrustCAD, PRAIM), qué no se sabe aún (mortalidad, sobrediagnóstico) y cómo evaluarla como epidemiólogo.
img: ia-cribado-cancer
img_alt: Mamografía que muestra una pequeña lesión cancerosa y calcificaciones vasculares
img_pie: Los sistemas de IA marcan zonas sospechosas, pero la decisión de rellamar a una persona sigue siendo humana.
health: si
grupo: Aplicaciones
rel: prevencion-y-salud-publica/cribado-de-cancer-de-mama, conceptos-y-metodos/criterios-de-un-buen-cribado, conceptos-y-metodos/sobrediagnostico, conceptos-y-metodos/valores-predictivos-y-teorema-de-bayes, ia-en-epidemiologia/sesgos-equidad-y-validacion-de-algoritmos, novedades/inteligencia-artificial-en-epidemiologia
---
**En resumen**

- **Qué es:** El uso de algoritmos, casi siempre redes neuronales entrenadas con imágenes, para ayudar a leer las pruebas de los programas de cribado de cáncer: mamografías, colonoscopias, TC de baja dosis de pulmón y citologías o imágenes del cuello uterino.
- **Para qué sirve en epidemiología:** Para repartir mejor el trabajo de los lectores, detectar más cánceres en fase temprana y, en teoría, reducir los cánceres de intervalo. Para el epidemiólogo, un algoritmo es una prueba más que se evalúa con sensibilidad, especificidad, valores predictivos e impacto en resultados de salud.
- **Ejemplo real:** En el ensayo aleatorizado sueco **MASAI** (unas 106.000 mujeres), la lectura apoyada por IA redujo un 44 % el trabajo de los radiólogos y dejó **1,55 cánceres de intervalo por 1.000 mujeres frente a 1,76** con la doble lectura habitual (*The Lancet*, 2026).
- **Límites:** Detectar más no equivale a salvar vidas: aún no hay datos de mortalidad, parte de los cánceres extra pueden ser sobrediagnóstico y el rendimiento cambia de una población y un aparato a otro.

## Qué es y cómo funciona

Un programa de cribado poblacional examina a miles de personas sin síntomas para encontrar a las pocas que tienen un cáncer en fase precoz. Cumple los [criterios de un buen cribado](../../conceptos-y-metodos/criterios-de-un-buen-cribado/) solo si la detección temprana reduce la mortalidad y los daños (falsos positivos, [sobrediagnóstico](../../conceptos-y-metodos/sobrediagnostico/)) son aceptables. La IA entra en la fase más laboriosa: **leer las pruebas**.

Los sistemas actuales son casi siempre **redes neuronales convolucionales**: se entrenan con decenas o cientos de miles de imágenes etiquetadas (cáncer confirmado o no) y aprenden a asignar a cada imagen una **puntuación de sospecha**. No «ven» un tumor como un radiólogo; detectan patrones de píxeles asociados a los casos positivos del entrenamiento. Por eso funcionan bien en datos parecidos a aquellos con los que aprendieron y pueden fallar en otros (ver [aprendizaje automático frente a estadística clásica](../aprendizaje-automatico-frente-a-estadistica-clasica/)).

Hay cuatro formas de integrarlos:

| Modelo de uso | Cómo funciona | Ejemplo |
|---|---|---|
| **Segundo lector** | La IA sustituye a uno de los dos radiólogos de la doble lectura | ScreenTrustCAD (Suecia) |
| **Triaje por riesgo** | Las pruebas de bajo riesgo las lee un solo radiólogo y las de alto riesgo, dos | MASAI (Suecia) |
| **Ayuda en tiempo real** | El sistema marca zonas sospechosas mientras el profesional lee o explora | Detección de pólipos en colonoscopia (CADe) |
| **Red de seguridad** | La IA revisa las pruebas ya leídas como normales y avisa de las más sospechosas | Estudiado sobre todo en análisis retrospectivos |

**Ejemplo** (inventado, para entender los números): un programa criba 100.000 mujeres con una prevalencia de cáncer del 0,6 % (600 cánceres). Un lector con sensibilidad del 85 % y especificidad del 96 % detecta 510 cánceres y genera unos 3.976 falsos positivos; su valor predictivo positivo es 510 / (510 + 3.976) ≈ 11 %. Si con IA la sensibilidad sube al 90 % sin cambiar la especificidad, se detectan 540 cánceres (30 más) y el VPP sube apenas al 12 %. La lección: en una población de baja prevalencia, la mayoría de los positivos siguen siendo falsos aunque el algoritmo sea muy bueno (ver [valores predictivos y teorema de Bayes](../../conceptos-y-metodos/valores-predictivos-y-teorema-de-bayes/) y la [calculadora de sensibilidad, especificidad y valores predictivos](../../calculadoras/calculadora-de-sensibilidad-especificidad-y-valores-predictivos/)).

## Estudios y aplicaciones reales

### Cáncer de mama: la evidencia más sólida

El [cribado de cáncer de mama](../../prevencion-y-salud-publica/cribado-de-cancer-de-mama/) es el terreno donde la IA tiene más estudios prospectivos, porque la mamografía es digital, estandarizada y se lee en grandes volúmenes.

| Estudio | Diseño y población | Resultado principal |
|---|---|---|
| **MASAI** (Lång y cols., *Lancet Oncol* 2023; *The Lancet* 2026) | Ensayo aleatorizado, unas 106.000 mujeres en Suecia | 44 % menos lecturas; más cánceres detectados; 1,55 frente a 1,76 cánceres de intervalo por 1.000 (no inferior, un 12 % menos) |
| **ScreenTrustCAD** (Dembrower y cols., *Lancet Digit Health* 2023) | Prospectivo poblacional, Estocolmo | Un radiólogo más IA detectó 261 cánceres frente a 250 con dos radiólogos (no inferior) y redujo los falsos positivos |
| **PRAIM** (Eisemann y cols., *Nat Med* 2025) | Observacional en el programa alemán, unas 463.000 mujeres | 6,7 frente a 5,7 cánceres por 1.000 con IA, sin más rellamadas |
| **EDITH** (Reino Unido, iniciado en noviembre de 2026) | Ensayo aleatorizado en el NHS, unas 660.000-700.000 mujeres en unos 30 centros | Sin resultados todavía |

MASAI es importante por su **variable principal**: no midió solo cuántos cánceres se detectaban, sino los **cánceres de intervalo**, los que aparecen entre dos rondas de cribado y que en general son más agresivos. Que bajen sugiere que la IA encuentra cánceres que importan, y no solo lesiones lentas. Según la Universidad de Lund, el grupo con IA tuvo menos cánceres de intervalo grandes y de subtipos agresivos.

**Cuidado con la interpretación**: un aumento de la detección del 17-29 % puede deberse en parte a sobrediagnóstico (carcinomas *in situ* o tumores de bajo grado que nunca habrían dado síntomas). Solo el seguimiento a largo plazo, con cánceres avanzados y [mortalidad](../../conceptos-y-metodos/tasas-de-mortalidad-y-letalidad/) como resultados, dirá si el beneficio es real.

### Cáncer colorrectal: detección de pólipos en la colonoscopia

En el [cribado de cáncer colorrectal](../../prevencion-y-salud-publica/cribado-de-cancer-colorrectal/), la colonoscopia tras un test de sangre oculta positivo es el paso clave. Los sistemas de **detección asistida por ordenador (CADe)** dibujan un recuadro en la pantalla cuando ven una lesión. Decenas de ensayos aleatorizados muestran que aumentan la **tasa de detección de adenomas**, sobre todo de adenomas pequeños; el efecto sobre los adenomas avanzados, que son los que más pesan en el riesgo de cáncer, es menos claro.

Un estudio observacional en cuatro centros de Polonia (Budzyń y cols., *Lancet Gastroenterol Hepatol*, 2025) añadió una advertencia: tras unos meses de uso habitual de la IA, la tasa de detección de adenomas en las colonoscopias **sin** IA bajó del **28,4 % al 22,4 %**. Es un estudio de antes y después, con posibles factores de confusión, pero plantea el riesgo de **pérdida de habilidades** (*deskilling*) si el profesional se acostumbra a que la máquina vigile por él.

### Cáncer de pulmón y cuello uterino

En el [cribado de cáncer de pulmón](../../prevencion-y-salud-publica/cribado-de-cancer-de-pulmon/) con TC de baja dosis, los algoritmos ayudan a medir nódulos y a estimar su probabilidad de malignidad. Un modelo de aprendizaje profundo entrenado con datos del ensayo estadounidense NLST (Ardila y cols., *Nat Med*, 2019) igualó o superó a radiólogos en un conjunto de prueba retrospectivo; falta evidencia prospectiva de que reduzca la mortalidad o los falsos positivos en programas reales.

En el [cribado de cáncer de cuello uterino](../../prevencion-y-salud-publica/cribado-de-cancer-de-cuello-uterino/), donde la prueba de elección es ya la del [virus del papiloma humano](../../enfermedades/virus-del-papiloma-humano/), la IA se investiga sobre todo para clasificar a las mujeres positivas a partir de citologías digitalizadas o fotografías del cuello uterino.

## Ventajas frente a los métodos clásicos

- **Capacidad**: faltan radiólogos y endoscopistas; MASAI redujo un 44 % las lecturas sin bajar la calidad.
- **Consistencia**: el algoritmo no se cansa, aunque sí puede variar entre aparatos.
- **Estratificación**: la puntuación podría permitir adaptar el intervalo de cribado al riesgo.
- **Vigilancia**: unida a los [registros de cáncer](../../vigilancia-y-control/registros-de-cancer-y-de-mortalidad/), permite auditar los cánceres de intervalo.

## Límites, sesgos y errores frecuentes

- **Sesgo de espectro**: los estudios retrospectivos con conjuntos enriquecidos en cánceres inflan la sensibilidad.
- **Falta de validación externa**: un algoritmo entrenado con mamógrafos de un fabricante puede rendir peor con otro, o en mujeres con mamas densas o de otra etnia (ver [sesgos, equidad y validación de algoritmos](../sesgos-equidad-y-validacion-de-algoritmos/)).
- **Desplazamiento de los datos**: cambian los aparatos, el software y la población cribada; el rendimiento debe vigilarse tras la implantación.
- **Sesgo de automatización**: el lector tiende a aceptar lo que dice la máquina, y se descuida cuando la máquina calla.
- **Resultados intermedios**: detección, rellamadas o tasa de adenomas no son mortalidad. Los sesgos de [adelanto diagnóstico y de duración](../../conceptos-y-metodos/sesgos-en-epidemiologia/) pueden hacer que un cribado parezca mejor de lo que es.
- **Equidad**: si la IA se implanta primero en centros con más recursos, puede ampliar las [desigualdades sociales en salud](../../prevencion-y-salud-publica/desigualdades-sociales-en-salud/).

## Cómo leer críticamente un estudio de IA en cribado

1. ¿Es un **ensayo aleatorizado o prospectivo** en un programa real, o un estudio retrospectivo con imágenes seleccionadas?
2. ¿La población del estudio se parece a la tuya (edad, densidad mamaria, aparatos, prevalencia)?
3. ¿Cuál es la variable principal: detección, **cánceres de intervalo**, estadio o mortalidad?
4. ¿Se informan **rellamadas, falsos positivos y VPP**, no solo la sensibilidad?
5. ¿Se analizan subgrupos (edad, etnia, densidad) y se publica la calibración?
6. ¿Se siguió la guía de publicación adecuada: CONSORT-AI, STARD-AI o DECIDE-AI (ver [guías para publicar estudios con IA](../guias-para-publicar-estudios-con-ia/))?

## Situación en España y Europa

Los programas españoles de cribado de mama, colon y cuello uterino los gestionan las comunidades autónomas, y la incorporación de la IA a la lectura depende, por tanto, de cada programa autonómico. No hay todavía una recomendación nacional ni un ensayo español comparable a MASAI; toda implantación debería evaluarse con los datos del propio programa.

En la Unión Europea, los algoritmos de lectura son **productos sanitarios** (Reglamento (UE) 2017/745) y, a la vez, sistemas de IA de **alto riesgo** según el Reglamento europeo de IA; sus obligaciones específicas como alto riesgo se aplicarán desde agosto de 2028 tras el aplazamiento aprobado en 2026 (ver [regulación y ética de la IA en salud](../regulacion-y-etica-de-la-ia-en-salud/)).

## Qué falta por saber

- Si el cribado con IA reduce la **mortalidad** por cáncer y los cánceres avanzados, no solo si detecta más.
- Cuánto **sobrediagnóstico** añade y cómo comunicarlo a las personas invitadas (ver [comunicación de riesgos](../../vigilancia-y-control/comunicacion-de-riesgos/)).
- Cómo rinde en **poblaciones distintas** de las de entrenamiento y con aparatos nuevos.
- Si la dependencia de la IA **erosiona la habilidad** de los profesionales a largo plazo.
- Si permitirá un cribado **personalizado por riesgo** con mejor balance entre beneficios y daños.

## Preguntas de examen

1. **Un algoritmo de lectura de mamografías aumenta la detección de cánceres un 20 %. ¿Basta para recomendarlo?** No. Hay que saber si reduce los cánceres de intervalo, los cánceres avanzados y, en último término, la mortalidad, y cuánto aumenta el sobrediagnóstico y las rellamadas.
2. **¿Por qué el ensayo MASAI eligió los cánceres de intervalo como variable principal?** Porque son cánceres clínicamente relevantes que el cribado no detectó; reducirlos indica que la IA encuentra tumores que importan y no solo lesiones indolentes.
3. **Una IA con especificidad del 96 % se aplica a una población con prevalencia del 0,5 %. ¿Qué ocurre con el VPP?** Será bajo: la mayoría de los positivos serán falsos, porque el número de personas sanas es enorme comparado con el de enfermas.

## Fuentes

1. Lång K, Josefsson V, Larsson AM, et al. Artificial intelligence-supported screen reading versus standard double reading in the Mammography Screening with Artificial Intelligence trial (MASAI). *Lancet Oncol*. 2023;24:936-944.
2. Ensayo MASAI: resultados finales sobre cánceres de intervalo. *The Lancet*. 2026;407:505-514.
3. Dembrower K, et al. Artificial intelligence for breast cancer detection in screening mammography in Sweden: a prospective, population-based, paired-reader, non-inferiority study (ScreenTrustCAD). *Lancet Digit Health*. 2023.
4. Eisemann N, Bunk S, Mukama T, et al. Nationwide real-world implementation of AI for cancer detection in population-based mammography screening (PRAIM). *Nat Med*. 2025.
5. Budzyń K, et al. Endoscopist deskilling risk after exposure to artificial intelligence in colonoscopy: a multicentre, observational study. *Lancet Gastroenterol Hepatol*. 2025;10:896-903.
6. Ardila D, Kiraly AP, Bharadwaj S, et al. End-to-end lung cancer screening with three-dimensional deep learning on low-dose chest computed tomography. *Nat Med*. 2019;25:954-961.
7. University of Warwick / NHS England. EDITH trial: Artificial intelligence to help healthcare professionals detect cancer in the UK breast screening programme. ISRCTN81384017. 2026.
8. Sounderajah V, et al. The STARD-AI reporting guideline for diagnostic accuracy studies using artificial intelligence. *Nat Med*. 2025;31:3283-3289.
9. Reglamento (UE) 2024/1689 de inteligencia artificial, modificado por el Reglamento (UE) 2026/1744. *Diario Oficial de la Unión Europea*.
