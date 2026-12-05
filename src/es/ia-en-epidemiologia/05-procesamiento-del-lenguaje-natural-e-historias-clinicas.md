---
title: Procesamiento del lenguaje natural e historias clínicas
desc: Buena parte de lo que sabemos de cada paciente está escrito en texto libre. Cómo el procesamiento del lenguaje natural convierte esas notas en datos para la epidemiología, qué han demostrado los estudios y qué errores hay que vigilar.
img: ia-lenguaje-natural
img_alt: Ilustración de un texto clínico del que se extraen palabras clave hacia una tabla de datos
img_pie: El procesamiento del lenguaje natural transforma notas escritas en variables que se pueden contar.
health: si
grupo: Métodos
rel: ia-en-epidemiologia/grandes-modelos-de-lenguaje-en-la-investigacion, conceptos-y-metodos/sensibilidad-y-especificidad, conceptos-y-metodos/sesgos-en-epidemiologia, vigilancia-y-control/registros-de-cancer-y-de-mortalidad, ia-en-epidemiologia/sesgos-equidad-y-validacion-de-algoritmos, guias-y-recursos/fuentes-de-datos-abiertos-de-salud
---
**En resumen**

- **Qué es:** El procesamiento del lenguaje natural (PLN) es la rama de la inteligencia artificial que permite a un ordenador «leer» texto escrito por personas, como las notas de evolución, los informes de alta o los certificados de defunción, y convertirlo en variables estructuradas.
- **Para qué sirve en epidemiología:** Para identificar casos de una enfermedad que no están bien codificados, extraer factores de riesgo (tabaco, alcohol, situación social), codificar causas de muerte o diagnósticos y alimentar la vigilancia con datos más completos.
- **Ejemplo real:** Una revisión sistemática (Ford y colaboradores, *JAMIA*, 2016) encontró que añadir el texto libre a los códigos diagnósticos mejoraba la detección de casos en la mayoría de los estudios analizados, sobre todo la sensibilidad.
- **Límites:** El texto clínico está lleno de abreviaturas, negaciones («no fiebre») y copias de notas anteriores; un sistema que funciona en un hospital puede fallar en otro, y el uso de estos datos exige protección de la privacidad.

## Qué es y cómo funciona

Cuando un epidemiólogo usa la historia clínica electrónica para un estudio, casi siempre trabaja con los **datos estructurados**: códigos CIE-10, resultados de laboratorio, prescripciones, fechas. Pero gran parte de la información está en el **texto libre**: «exfumador desde hace 5 años», «vive sola, sin apoyo familiar», «se descarta tuberculosis». Los códigos solo recogen lo que alguien decidió codificar, y lo hacen con errores conocidos: infracodificación de enfermedades leves, códigos «de facturación» y diferencias entre centros. Eso introduce un [sesgo de clasificación](../../conceptos-y-metodos/sesgos-en-epidemiologia/) que el PLN puede reducir.

El PLN aplicado a la clínica ha pasado por tres generaciones:

| Generación | Cómo funciona | Ventajas | Inconvenientes |
|---|---|---|---|
| **Reglas y diccionarios** (años 90 a 2010) | Listas de términos, expresiones regulares y reglas para negación (algoritmo NegEx) | Transparente, fácil de auditar | Frágil ante sinónimos, erratas y abreviaturas; mucho trabajo manual |
| **Aprendizaje automático clásico** | Un modelo aprende a clasificar frases a partir de ejemplos anotados por expertos | Más flexible | Necesita cientos o miles de textos anotados |
| **Modelos de lenguaje** (BERT desde 2018, [grandes modelos de lenguaje](../grandes-modelos-de-lenguaje-en-la-investigacion/) desde 2022) | Modelos preentrenados con enormes cantidades de texto que se adaptan a la tarea con pocos ejemplos | Entienden contexto, sinónimos y negaciones mejor | Opacos, caros de ejecutar, pueden inventar información |

### Un ejemplo concreto (ejemplo didáctico, datos inventados)

Queremos estimar la prevalencia de tabaquismo activo en 10.000 pacientes de un centro de salud. El campo estructurado «fumador» solo está relleno en 6.000 historias. Un sistema de PLN lee las notas y clasifica a cada paciente como fumador, exfumador o no fumador.

Para saber si podemos fiarnos, se toma una **muestra de 300 historias revisada a mano** (el patrón de referencia) y se construye la tabla 2×2 habitual:

| | Fumador según revisión manual | No fumador según revisión manual |
|---|---|---|
| **PLN dice fumador** | 54 (a) | 6 (b) |
| **PLN dice no fumador** | 6 (c) | 234 (d) |

- Sensibilidad = a/(a+c) = 54/60 = **90 %**
- Especificidad = d/(b+d) = 234/240 = **97,5 %**
- Valor predictivo positivo = a/(a+b) = 54/60 = **90 %**

Es exactamente la lógica de [sensibilidad y especificidad](../../conceptos-y-metodos/sensibilidad-y-especificidad/) y de los [valores predictivos](../../conceptos-y-metodos/valores-predictivos-y-teorema-de-bayes/): un algoritmo de PLN es, para el epidemiólogo, **un instrumento de medida** que hay que validar como cualquier otro. Puedes hacer las cuentas con la [calculadora de sensibilidad, especificidad y valores predictivos](../../calculadoras/calculadora-de-sensibilidad-especificidad-y-valores-predictivos/).

**Cuidado con la interpretación**: si el PLN se usa para buscar una enfermedad **rara**, su valor predictivo positivo puede caer mucho aunque la especificidad sea alta, igual que ocurre con una prueba de cribado en población de baja prevalencia.

## Estudios y aplicaciones reales

### Identificación de casos y fenotipos

- **Revisión de Ford y colaboradores** (*JAMIA*, 2016): analizó 67 estudios que usaron el texto de la historia clínica para identificar casos. En la gran mayoría, combinar texto y códigos mejoró la detección frente a usar solo códigos, sobre todo en sensibilidad. Los autores advirtieron de que pocos estudios validaban el método fuera del centro donde se desarrolló.
- **Red eMERGE** (Estados Unidos): consorcio de biobancos que desde 2007 desarrolla «algoritmos de fenotipado» que combinan códigos, fármacos y PLN para definir casos de enfermedades (diabetes tipo 2, cataratas, hipotiroidismo) de forma reproducible entre hospitales.

### Plataformas hospitalarias: CogStack y MedCAT

En el King's College Hospital y el South London and Maudsley (Londres) se desarrolló **CogStack**, una plataforma que indexa millones de documentos clínicos, y **MedCAT** (Kraljevic y colaboradores, *Artificial Intelligence in Medicine*, 2021), una herramienta que reconoce conceptos médicos en el texto y los vincula a terminologías como SNOMED CT. Se usó, por ejemplo, para describir pacientes hospitalizados por [COVID-19](../../enfermedades/covid-19/) durante la primera ola con variables que no estaban codificadas. En salud mental, el registro CRIS del South London and Maudsley usa PLN para detectar en las notas autolesiones, síntomas o consumo de sustancias, información clave para estudiar el [suicidio](../../enfermedades/suicidio/) y la [salud mental](../../enfermedades/depresion-y-salud-mental/) en la población.

### Codificación de causas de muerte y diagnósticos

Las [estadísticas de mortalidad](../../vigilancia-y-control/registros-de-cancer-y-de-mortalidad/) dependen de traducir el texto que el médico escribe en el certificado de defunción a códigos CIE-10. Se usan desde hace años sistemas automáticos, y las competiciones CLEF eHealth (2016-2018) evaluaron métodos de PLN para codificar certificados en varias lenguas.

### PLN en castellano

El castellano clínico tiene recursos propios. En el marco del Plan de Impulso de las Tecnologías del Lenguaje, el Barcelona Supercomputing Center organizó tareas compartidas con textos clínicos en castellano, como **MEDDOCAN** (2019, anonimización de documentos clínicos), **CodiEsp** (2020, codificación automática con CIE-10) y **CANTEMIST** (2020, morfología tumoral, útil para [registros de cáncer](../../vigilancia-y-control/registros-de-cancer-y-de-mortalidad/)), y publicó modelos de lenguaje biomédicos en castellano. En 2025 el Gobierno presentó **ALIA**, una familia de modelos de lenguaje públicos y abiertos en castellano y lenguas cooficiales entrenados en el MareNostrum 5.

## Ventajas frente a los métodos clásicos

- **Más sensibilidad** para encontrar casos que nunca se codificaron.
- **Variables que no existen en campos estructurados**: situación social, consumo de alcohol, gravedad de un síntoma, motivo de no vacunarse (útil para estudiar la [reticencia vacunal](../../vacunas/reticencia-vacunal/)).
- **Rapidez** en la [vigilancia](../ia-en-la-vigilancia-y-la-deteccion-de-brotes/): los informes de urgencias o de microbiología pueden procesarse casi en tiempo real.

## Límites, sesgos y errores frecuentes

- **Negación y temporalidad**: «descartada neumonía», «antecedente de cáncer de mama en la madre» o «fumó hasta 2010» engañan a los sistemas sencillos.
- **Copiar y pegar**: las notas se arrastran de una visita a otra; el mismo dato aparece repetido y puede inflar la prevalencia o fechar mal un diagnóstico.
- **Desplazamiento de los datos**: cambian las plantillas, el programa informático, la terminología o la forma de escribir de los profesionales, y el rendimiento cae sin que nadie lo note.
- **Falta de validación externa**: el modelo se entrena y se evalúa en el mismo hospital; en otro centro, con otras abreviaturas, funciona peor (problema de [validez externa](../../conceptos-y-metodos/validez-interna-y-externa/)).
- **Sesgo de documentación**: se escribe más sobre unos pacientes que sobre otros (quien acude más, quien tiene más enfermedades, quien habla el idioma del profesional). Lo que no está escrito no se puede extraer, y eso puede agravar [desigualdades](../../prevencion-y-salud-publica/desigualdades-sociales-en-salud/). Más en [sesgos, equidad y validación de algoritmos](../sesgos-equidad-y-validacion-de-algoritmos/).
- **Fuga de datos**: si la nota que se usa para «predecir» un diagnóstico ya contiene el diagnóstico (por ejemplo, el informe de alta), el rendimiento se sobreestima.
- **Privacidad**: el texto libre contiene nombres y datos muy sensibles; la anonimización automática nunca es perfecta.

## Cómo leer críticamente un estudio que usa PLN

1. ¿Qué **patrón de referencia** se usó (revisión manual por dos personas, con acuerdo medido) y en cuántos documentos?
2. ¿Se dan **sensibilidad, especificidad y valores predictivos**, con su [intervalo de confianza](../../conceptos-y-metodos/intervalos-de-confianza-y-valor-p/), y no solo una «exactitud» global?
3. ¿Se validó en **otro centro o en otro periodo** distinto del de desarrollo?
4. ¿Cómo se manejaron la **negación**, la incertidumbre y la información del familiar?
5. ¿Se analizó si el rendimiento era **igual en subgrupos** (edad, sexo, idioma, nivel socioeconómico)?
6. ¿Se publica el código o el algoritmo para que otros puedan reproducirlo?
7. Si se usa un modelo comercial o un gran modelo de lenguaje, ¿se indica **la versión y la fecha**, y dónde se procesaron los datos?

Las guías **TRIPOD+AI** (2024) y **TRIPOD-LLM** (2025) recogen estos puntos; se explican en [guías para publicar estudios con IA](../guias-para-publicar-estudios-con-ia/).

## Situación en España y Europa

- **Espacio Europeo de Datos Sanitarios** (Reglamento (UE) 2025/327): regula el uso secundario de los datos de salud electrónicos para investigación, salud pública y estadística mediante organismos de acceso y entornos seguros de tratamiento. Su aplicación es escalonada durante los próximos años.
- **Reglamento europeo de IA** (Reglamento (UE) 2024/1689): un sistema de PLN que forma parte de un producto sanitario o que influye en decisiones clínicas puede ser de **alto riesgo**; los usos puramente de investigación tienen un tratamiento distinto. Ver [regulación y ética de la IA en salud](../regulacion-y-etica-de-la-ia-en-salud/).
- **Protección de datos**: el Reglamento General de Protección de Datos y la Ley Orgánica 3/2018 (disposición adicional decimoséptima) permiten la investigación con datos seudonimizados con garantías.
- En España, bases como **SIDIAP** (atención primaria de Cataluña) y **BIFAP** (AEMPS) se usan desde hace años en farmacoepidemiología; el aprovechamiento sistemático del texto libre en ellas está todavía en desarrollo.

## Qué falta por saber

- Si los grandes modelos de lenguaje mantienen su rendimiento **en castellano clínico real**, con abreviaturas locales, y no solo en textos de ejemplo.
- Cómo **vigilar el rendimiento** de los algoritmos una vez implantados, igual que se vigila un sistema de [vigilancia epidemiológica](../../vigilancia-y-control/vigilancia-epidemiologica/).
- Si las variables extraídas por PLN cambian realmente las estimaciones de [incidencia y prevalencia](../../conceptos-y-metodos/incidencia-y-prevalencia/) o las asociaciones que usamos para decidir.

## Preguntas de examen

**1. Un algoritmo de PLN identifica casos de insuficiencia cardiaca con una especificidad del 98 %. ¿Basta este dato para usarlo en un estudio de prevalencia?**
No. Hace falta conocer también la sensibilidad y, sobre todo, el valor predictivo positivo en la población concreta: con una prevalencia baja, incluso un 2 % de falsos positivos puede suponer una parte importante de los «casos».

**2. ¿Qué error se comete si el texto usado para predecir un diagnóstico incluye el informe de alta donde ya figura ese diagnóstico?**
Fuga de datos (*data leakage*): el modelo «ve» la respuesta y su rendimiento se sobreestima; en la práctica real fallará.

**3. ¿Por qué un algoritmo validado en un hospital puede funcionar peor en otro?**
Por falta de validez externa y desplazamiento de los datos: cambian las plantillas, las abreviaturas, la población atendida y la forma de documentar.

## Fuentes

1. Ford E, Carroll JA, Smith HE, Scott D, Cassell JA. Extracting information from the text of electronic medical records to improve case detection: a systematic review. *J Am Med Inform Assoc*. 2016;23(5):1007-1015.
2. Kraljevic Z, Searle T, Shek A, et al. Multi-domain clinical natural language processing with MedCAT: the Medical Concept Annotation Toolkit. *Artif Intell Med*. 2021;117:102083.
3. Miranda-Escalada A, Gonzalez-Agirre A, Armengol-Estapé J, Krallinger M. Overview of automatic clinical coding: annotations, guidelines, and solutions for non-English clinical cases at CodiEsp track of CLEF eHealth 2020. *CLEF Working Notes*. 2020.
4. Gallifant J, Afshar M, Ameen S, et al. The TRIPOD-LLM reporting guideline for studies using large language models. *Nat Med*. 2025;31(1):60-69.
5. Collins GS, Moons KGM, Dhiman P, et al. TRIPOD+AI statement: updated guidance for reporting clinical prediction models that use regression or machine learning methods. *BMJ*. 2024;385:e078378.
6. Reglamento (UE) 2025/327 del Parlamento Europeo y del Consejo, de 11 de febrero de 2025, relativo al Espacio Europeo de Datos de Salud. *Diario Oficial de la Unión Europea*. 2025.
7. Reglamento (UE) 2024/1689 del Parlamento Europeo y del Consejo, de 13 de junio de 2024, de inteligencia artificial. *Diario Oficial de la Unión Europea*. 2024.
8. Barcelona Supercomputing Center. [ALIA, la primera infraestructura pública, abierta y multilingüe de IA en Europa](https://www.bsc.es/). 2025.
9. Organización Mundial de la Salud. *Ethics and governance of artificial intelligence for health: guidance on large multi-modal models*. Ginebra: OMS; 2024.
