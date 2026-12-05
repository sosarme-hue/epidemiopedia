---
title: Regulación y ética de la IA en salud
desc: Qué exige el Reglamento europeo de IA a los sistemas sanitarios y cuándo, cómo encaja con el reglamento de productos sanitarios, el RGPD y el Espacio Europeo de Datos Sanitarios, qué papel tienen AESIA y AEMPS en España y qué principios éticos propone la OMS.
img: ia-regulacion-etica
img_alt: Mazo de juez junto a un circuito electrónico
img_pie: La regulación de la IA sanitaria combina normas sobre productos sanitarios, datos personales e inteligencia artificial.
health: si
grupo: Ética y regulación
rel: ia-en-epidemiologia/sesgos-equidad-y-validacion-de-algoritmos, ia-en-epidemiologia/ia-en-el-cribado-de-cancer, ia-en-epidemiologia/guias-para-publicar-estudios-con-ia, guias-y-recursos/organizacion-mundial-de-la-salud, prevencion-y-salud-publica/desigualdades-sociales-en-salud, novedades/inteligencia-artificial-en-epidemiologia
---
**En resumen**

- **Qué es:** El conjunto de normas (Reglamento europeo de IA, reglamentos de productos sanitarios, protección de datos, Espacio Europeo de Datos Sanitarios) y de principios éticos (OMS, UNESCO) que regulan cómo se desarrolla, se autoriza y se usa la inteligencia artificial en sanidad y salud pública.
- **Para qué sirve en epidemiología:** Para saber qué se puede hacer con los datos de salud de la población, qué controles debe pasar un algoritmo antes de usarse con pacientes y quién responde cuando falla.
- **Ejemplo real:** El **Reglamento (UE) 2024/1689** de IA está en vigor desde agosto de 2024; tras su modificación por el **Reglamento (UE) 2026/1744**, las obligaciones de alto riesgo se aplicarán desde el **2 de diciembre de 2027** para los sistemas del anexo III y desde el **2 de agosto de 2028** para los integrados en productos sanitarios.
- **Límites:** Las normas van por detrás de la tecnología, se solapan entre sí y no cubren bien usos como los chatbots generalistas que la población consulta sobre su salud.

## Qué es y cómo funciona

### Los principios éticos

La [Organización Mundial de la Salud](../../guias-y-recursos/organizacion-mundial-de-la-salud/) publicó en 2021 su guía de ética y gobernanza de la IA para la salud, con **seis principios**:

1. **Proteger la autonomía** de las personas: los humanos mantienen el control de las decisiones clínicas y de sus datos.
2. **Promover el bienestar, la seguridad y el interés público**: los sistemas deben cumplir requisitos de seguridad y eficacia.
3. **Transparencia, explicabilidad e inteligibilidad**: información suficiente antes del diseño y del despliegue.
4. **Responsabilidad y rendición de cuentas**: debe estar claro quién responde de los errores.
5. **Inclusividad y equidad**: la IA no debe ampliar las [desigualdades sociales en salud](../../prevencion-y-salud-publica/desigualdades-sociales-en-salud/).
6. **IA sensible y sostenible**: evaluación continua y atención al impacto ambiental y laboral.

En enero de 2024 la OMS añadió orientaciones específicas para los **grandes modelos multimodales** (como los que sustentan los chatbots), con recomendaciones para Gobiernos, desarrolladores y proveedores de servicios de salud (ver [grandes modelos de lenguaje en la investigación](../grandes-modelos-de-lenguaje-en-la-investigacion/)).

### Las capas de la regulación europea

Un algoritmo sanitario en la Unión Europea puede estar sujeto a la vez a varias normas:

| Norma | Qué regula | Relevancia para la IA en salud |
|---|---|---|
| **Reglamento de IA** (UE) 2024/1689, modificado por el 2026/1744 | Sistemas de IA según su nivel de riesgo | Requisitos de datos, documentación, transparencia, supervisión humana y vigilancia tras la comercialización |
| **Reglamentos de productos sanitarios** (UE) 2017/745 y 2017/746 | Productos sanitarios y de diagnóstico *in vitro*, incluido el software | Marcado CE, evaluación clínica, organismo notificado según la clase de riesgo |
| **RGPD** (UE) 2016/679 | Datos personales; los de salud son categoría especial | Base jurídica, evaluación de impacto, derecho a no ser objeto de decisiones solo automatizadas |
| **Espacio Europeo de Datos Sanitarios** (UE) 2025/327 | Uso primario y secundario de datos de salud electrónicos | Acceso a datos para investigación, salud pública y entrenamiento de algoritmos, con organismos de acceso |

### El Reglamento de IA: un enfoque basado en el riesgo

- **Prácticas prohibidas** (desde febrero de 2025): por ejemplo, la puntuación social o la manipulación que explota vulnerabilidades; la modificación de 2026 añadió nuevas prohibiciones.
- **Alto riesgo**: los sistemas de IA que son productos sanitarios (o parte de ellos) sujetos a evaluación por organismo notificado, y algunos usos del anexo III, como la evaluación del derecho a prestaciones sanitarias públicas o el triaje de llamadas de emergencia. Deben cumplir requisitos de gestión de riesgos, calidad y gobernanza de datos (incluido el examen de sesgos), registro, transparencia, **supervisión humana** y precisión.
- **Riesgo de transparencia**: los chatbots deben informar de que la persona habla con una IA y los contenidos generados deben poder identificarse.
- **Modelos de uso general** (desde agosto de 2025): obligaciones de documentación y, para los de riesgo sistémico, de evaluación y mitigación.

**Ejemplo** (inventado, para ver cómo se clasifica): un servicio de salud pública maneja tres herramientas. (1) Un algoritmo que lee mamografías del cribado: es un **producto sanitario** con marcado CE y un sistema de IA de **alto riesgo** (ver [IA en el cribado de cáncer](../ia-en-el-cribado-de-cancer/)). (2) Un chatbot que responde dudas de la ciudadanía sobre vacunas: tiene obligaciones de **transparencia** y, si diera recomendaciones individuales de diagnóstico o tratamiento, podría considerarse producto sanitario. (3) Un sistema que clasifica noticias para la [vigilancia epidemiológica](../../vigilancia-y-control/vigilancia-epidemiologica/) basada en eventos: no decide sobre pacientes y probablemente no es de alto riesgo, pero el RGPD se aplica si trata datos personales (ver [IA en la vigilancia y la detección de brotes](../ia-en-la-vigilancia-y-la-deteccion-de-brotes/)).

### Calendario del Reglamento de IA

| Fecha | Qué empieza a aplicarse |
|---|---|
| 1 de agosto de 2024 | Entrada en vigor |
| 2 de febrero de 2025 | Prácticas prohibidas y alfabetización en IA |
| 2 de agosto de 2025 | Obligaciones de los modelos de IA de uso general y gobernanza |
| 2 de agosto de 2026 | Obligaciones de transparencia y la mayor parte de las disposiciones generales |
| 2 de diciembre de 2027 | Sistemas de alto riesgo del anexo III (fecha aplazada por el Reglamento 2026/1744) |
| 2 de agosto de 2028 | Sistemas de alto riesgo integrados en productos regulados del anexo I, incluidos los productos sanitarios (aplazada) |

## Estudios y aplicaciones reales

- **Volumen de productos autorizados**: la FDA estadounidense había autorizado **más de 1.600 dispositivos con IA** en septiembre de 2026; alrededor de tres de cada cuatro son de radiología. Pocos cuentan con ensayos clínicos.
- **Primer entorno controlado de pruebas en la UE**: España cerró en junio de 2026 el primer *sandbox* regulatorio de IA de Europa, con 12 sistemas de 12 empresas que probaron cómo cumplir los requisitos de alto riesgo antes de su aplicación.
- **Pérdida de habilidades**: el estudio polaco en colonoscopia (*Lancet Gastroenterol Hepatol*, 2025), que observó menos detección de adenomas sin IA tras habituarse a ella, ilustra por qué la supervisión humana no es solo una formalidad legal.
- **Sesgos con consecuencias**: los casos del algoritmo de gasto sanitario (*Science*, 2019) o del modelo de sepsis de Epic (2021) muestran los daños que la exigencia de gobernanza de datos y validación quiere evitar (ver [sesgos, equidad y validación de algoritmos](../sesgos-equidad-y-validacion-de-algoritmos/)).

## Qué aporta la regulación frente a la situación anterior

- **Seguridad**: igual que la [farmacovigilancia](../../vacunas/seguridad-y-farmacovigilancia-de-vacunas/), obliga a vigilar los sistemas después de su comercialización y a notificar incidentes graves.
- **Transparencia**: documentación técnica e instrucciones de uso que dicen para qué población y en qué condiciones se validó el sistema.
- **Responsabilidad**: reparte obligaciones entre el proveedor que desarrolla el sistema y el responsable del despliegue (hospital, servicio de salud).
- **Acceso a datos**: el Espacio Europeo de Datos Sanitarios crea un cauce legal para usar datos de salud de la población en investigación y en salud pública, con garantías.

## Límites, sesgos y errores frecuentes

- **Confundir marcado CE con eficacia demostrada**: el marcado acredita seguridad y rendimiento según el uso previsto, no que el sistema mejore resultados de salud en tu población.
- **Supervisión humana nominal**: un profesional que valida cientos de resultados al día puede caer en el **sesgo de automatización**.
- **Explicabilidad limitada**: muchos modelos no pueden explicar cada decisión; la transparencia se centra en documentar datos, rendimiento y límites.
- **Lagunas**: los chatbots generalistas que la población usa para consultas de salud no están pensados como productos sanitarios.
- **Consentimiento y uso secundario**: el uso de datos de la historia clínica para entrenar algoritmos exige base jurídica, anonimización o seudonimización y, en el Espacio Europeo de Datos Sanitarios, respeta el derecho de exclusión voluntaria.
- **Fragmentación**: el solapamiento de normas pesa sobre pequeños desarrolladores y centros públicos.

## Cómo leer críticamente un estudio que usa IA (y la herramienta detrás)

1. ¿Cuál es el **uso previsto** declarado y coincide con el del estudio?
2. ¿Tiene **marcado CE** como producto sanitario y de qué clase?
3. ¿Se validó en una población parecida a la de destino, con resultados por subgrupos?
4. ¿Cómo se garantiza la **supervisión humana** y quién toma la decisión final?
5. ¿Qué base jurídica ampara el uso de los datos y se hizo una evaluación de impacto?
6. ¿Hay plan de **vigilancia tras la implantación** y de notificación de incidentes?
7. ¿Se informa a pacientes y ciudadanía de que interviene una IA?

## Situación en España y Europa

En España, la **Agencia Española de Supervisión de la Inteligencia Artificial (AESIA)**, con sede en A Coruña, es la autoridad de supervisión del Reglamento de IA y coordina el *sandbox* regulatorio. La **AEMPS** sigue siendo la autoridad competente en productos sanitarios, incluido el software con IA. El Consejo de Ministros aprobó el 26 de mayo de 2026 el **proyecto de Ley Orgánica para el buen uso y la gobernanza de la IA**, que adapta el Reglamento europeo, define las autoridades de supervisión y el régimen sancionador; en diciembre de 2026 sigue en tramitación parlamentaria. La Agencia Española de Protección de Datos supervisa el tratamiento de datos personales.

En la Unión Europea, el **Espacio Europeo de Datos Sanitarios** entró en vigor en marzo de 2025 con aplicación escalonada: la mayoría de las normas de uso secundario se aplicarán desde marzo de 2029 y el resto desde 2031. El **Convenio Marco del Consejo de Europa sobre IA y derechos humanos** (2024) es el primer tratado internacional vinculante sobre IA. Fuera de la UE, el Reino Unido regula la IA sanitaria a través de la MHRA, con su propio entorno de pruebas (*AI Airlock*).

## Qué falta por saber

- Cómo se aplicarán en la práctica los requisitos de alto riesgo a partir de 2027-2028 y cómo se coordinarán con la evaluación de productos sanitarios.
- Quién responde jurídicamente cuando un profesional sigue, o ignora, la recomendación errónea de un algoritmo.
- Cómo regular los modelos que aprenden y cambian después de su autorización.
- Si el Espacio Europeo de Datos Sanitarios mejorará la representatividad de los algoritmos.
- Cómo vigilar el impacto real en la [salud global](../../prevencion-y-salud-publica/salud-global/), incluidos los países con menos capacidad reguladora.

## Preguntas de examen

1. **Un algoritmo que lee mamografías tiene marcado CE. ¿Significa eso que reduce la mortalidad por cáncer de mama?** No. El marcado CE acredita seguridad y rendimiento técnico según el uso previsto; el impacto en salud exige estudios prospectivos y seguimiento.
2. **¿Desde cuándo se aplican las obligaciones de alto riesgo del Reglamento de IA a los productos sanitarios con IA?** Desde el 2 de agosto de 2028, tras el aplazamiento del Reglamento (UE) 2026/1744 (inicialmente, agosto de 2027).
3. **Cita tres de los seis principios éticos de la OMS para la IA en salud.** Proteger la autonomía; promover el bienestar, la seguridad y el interés público; transparencia y explicabilidad; responsabilidad; inclusividad y equidad; IA sensible y sostenible.

## Fuentes

1. Reglamento (UE) 2024/1689 del Parlamento Europeo y del Consejo, de 13 de junio de 2024, por el que se establecen normas armonizadas en materia de inteligencia artificial. *Diario Oficial de la Unión Europea*.
2. Reglamento (UE) 2026/1744 del Parlamento Europeo y del Consejo, de 8 de julio de 2026, que modifica el Reglamento (UE) 2024/1689 (ómnibus digital sobre IA). *Diario Oficial de la Unión Europea*, 24 de julio de 2026.
3. Reglamento (UE) 2025/327 del Parlamento Europeo y del Consejo, relativo al Espacio Europeo de Datos Sanitarios. *Diario Oficial de la Unión Europea*, 5 de marzo de 2025.
4. Reglamento (UE) 2017/745 sobre los productos sanitarios. *Diario Oficial de la Unión Europea*.
5. Organización Mundial de la Salud (OMS). *Ethics and governance of artificial intelligence for health: WHO guidance*. Ginebra, 2021.
6. OMS. *Ethics and governance of artificial intelligence for health: guidance on large multi-modal models*. Ginebra, 2024.
7. Ministerio para la Transformación Digital y de la Función Pública. El Gobierno aprueba el proyecto de Ley Orgánica para el buen uso y la gobernanza de la inteligencia artificial. Nota de prensa, 26 de mayo de 2026.
8. Ministerio para la Transformación Digital y de la Función Pública. El Gobierno concluye con éxito el primer *sandbox* de inteligencia artificial de Europa. Nota de prensa, junio de 2026.
9. U.S. Food and Drug Administration. Artificial Intelligence-Enabled Medical Devices (lista actualizada). fda.gov, 2026.
10. Consejo de Europa. Convenio Marco sobre inteligencia artificial y derechos humanos, democracia y Estado de derecho. 2024.
11. Budzyń K, et al. Endoscopist deskilling risk after exposure to artificial intelligence in colonoscopy. *Lancet Gastroenterol Hepatol*. 2025;10:896-903.
