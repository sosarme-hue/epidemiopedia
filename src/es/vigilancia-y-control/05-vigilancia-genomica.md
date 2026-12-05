---
title: Vigilancia genómica
desc: Secuenciar el genoma de los microorganismos que causan las infecciones para saber qué variantes circulan, cómo se relacionan los casos de un brote y cómo evolucionan las resistencias. Cómo funciona, ejemplos (variantes del SARS-CoV-2, brotes alimentarios, tuberculosis), RELECOV en España, estrategia de la OMS 2022-2032 y límites.
img: vigila-vigilancia-genomica
img_alt: Fila de secuenciadores de ADN
img_pie: La secuenciación permite leer el genoma de un patógeno y compararlo con miles de otros.
health: si
grupo: Vigilancia
rel: vigilancia-y-control/vigilancia-epidemiologica, enfermedades/covid-19, vigilancia-y-control/investigacion-de-un-brote-paso-a-paso, enfermedades/resistencia-a-los-antimicrobianos, enfermedades/listeriosis, vigilancia-y-control/una-sola-salud
---
**En resumen**

- **Qué es:** El uso sistemático de la **secuenciación del genoma** de virus, bacterias, hongos o parásitos, combinada con datos epidemiológicos, para vigilar las infecciones en una población.
- **Para qué sirve:** Detectar variantes nuevas (más transmisibles, más graves o que escapan a las vacunas), confirmar o descartar que unos casos forman un brote, rastrear la fuente de un brote alimentario, seguir genes de resistencia y actualizar vacunas y pruebas diagnósticas.
- **Cómo funciona:** Muestras positivas seleccionadas con un criterio de muestreo, secuenciación en laboratorios de referencia, análisis bioinformático (linaje, mutaciones, árbol filogenético) y puesta en común de datos en bases nacionales e internacionales como GISAID.
- **Límites:** Coste, desigualdad entre países, sesgos de muestreo, retrasos y dificultades para compartir datos de forma justa; una secuencia sin datos epidemiológicos dice poco.

## Qué es

Durante más de un siglo, la microbiología clasificó los microorganismos por su aspecto, su metabolismo o sus antígenos (serotipos). La secuenciación permite leer directamente su **genoma**: millones de «letras» que cambian un poco cada vez que el patógeno se replica. Esas pequeñas diferencias funcionan como un **código de barras**: dos casos con genomas casi idénticos probablemente forman parte de la misma cadena de transmisión; dos casos con muchas diferencias, no.

La vigilancia genómica no sustituye a la [vigilancia epidemiológica](../vigilancia-epidemiologica/): la completa. La secuencia dice *qué* es y *de qué familia* viene; la epidemiología dice *quién*, *dónde* y *cuándo*. Juntas permiten reconstruir la [cadena de transmisión](../../conceptos-y-metodos/cadena-de-transmision/) con una precisión antes imposible.

## Cómo funciona

| Paso | Qué se hace | Clave |
|---|---|---|
| 1. Selección de muestras | Muestreo aleatorio o representativo de positivos, más muestras dirigidas (casos graves, vacunados, viajeros, brotes) | Sin una estrategia, los datos están sesgados |
| 2. Secuenciación | Genoma completo o fragmentos con plataformas de lectura corta o larga | Calidad y cobertura mínima |
| 3. Bioinformática | Ensamblaje, asignación de linaje (por ejemplo, la nomenclatura Pango del SARS-CoV-2), identificación de mutaciones y genes de resistencia | Herramientas como Nextstrain o Nextclade |
| 4. Análisis filogenético | Árbol de parentesco entre secuencias; agrupamientos (*clusters*) | Interpretación con datos epidemiológicos |
| 5. Compartición | Envío a bases nacionales (en España, a través de RELECOV y la RENAVE) e internacionales (GISAID, ENA, GenBank) | Rapidez y metadatos completos |
| 6. Acción | Alertas por variantes, investigación de brotes, ajuste de vacunas | Comunicación con salud pública |

### ¿Cuántas secuencias hacen falta?

**Ejemplo (cálculo con datos inventados):** queremos detectar una variante cuando representa el **1 %** de las infecciones, con una probabilidad del **95 %** de encontrar al menos una secuencia. La probabilidad de no verla en *n* muestras es 0,99^n. Buscamos 1 − 0,99^n ≥ 0,95, es decir, 0,99^n ≤ 0,05 → n ≥ ln(0,05) / ln(0,99) = −2,996 / −0,01005 ≈ **299 secuencias**, siempre que la muestra sea aleatoria. Para detectarla al 0,1 % harían falta unas 3.000. Por eso la Comisión Europea pidió en 2021 secuenciar al menos el 5 %, y preferiblemente el 10 %, de los positivos de SARS-CoV-2.

## Ejemplos reales

### Las variantes del SARS-CoV-2

La [pandemia de COVID-19](../../brotes-y-pandemias/pandemia-de-covid-19/) fue la primera seguida en tiempo real con genomas. En diciembre de 2020, el consorcio británico COG-UK identificó la variante Alfa en el sureste de Inglaterra; en noviembre de 2021, laboratorios de Sudáfrica y Botsuana describieron Ómicron y avisaron al mundo en pocos días. En GISAID se habían compartido unos **17,6 millones de secuencias de SARS-CoV-2** de 222 países y territorios a 31 de enero de 2026.

En **España**, la **Red de Laboratorios de Secuenciación de SARS-CoV-2 (RELECOV)**, creada a comienzos de 2021 y coordinada por el Centro Nacional de Microbiología del ISCIII con el Ministerio de Sanidad, reúne laboratorios de todas las comunidades autónomas y de Ceuta y Melilla; pasó de 43 a 49 laboratorios y permitió alcanzar los porcentajes de secuenciación pedidos por la Comisión Europea. Hoy se extiende a otros virus respiratorios dentro del [SiVIRA](../vigilancia-sindromica-y-centinela/).

### Brotes alimentarios

La red **PulseNet** de los CDC, creada en 1996 para comparar «huellas» de bacterias alimentarias, pasó a la secuenciación del genoma completo en la década de 2010. En Europa, el ECDC y la EFSA comparan secuencias de *[Listeria](../../enfermedades/listeriosis/)*, *[Salmonella](../../enfermedades/salmonelosis/)* o *E. coli* productor de toxina Shiga entre países: casos dispersos en varios Estados, separados por meses, pueden revelarse como un único brote ligado a un mismo alimento. Es el salto de la [investigación de un brote](../investigacion-de-un-brote-paso-a-paso/) tradicional, que dependía de las encuestas, a una investigación guiada por el genoma.

### Tuberculosis y resistencias

En Inglaterra, la entonces Public Health England empezó en 2017 a usar de forma rutinaria la secuenciación del genoma completo para identificar y predecir la sensibilidad a fármacos de *Mycobacterium* [tuberculosis](../../enfermedades/tuberculosis/), acortando semanas de cultivo. La secuenciación también permite seguir la diseminación de clones y plásmidos de [resistencia a los antimicrobianos](../../enfermedades/resistencia-a-los-antimicrobianos/) entre hospitales, personas, animales y ambiente, el núcleo del enfoque [Una sola salud](../una-sola-salud/).

### Mpox, gripe aviar y poliovirus

La secuenciación permitió describir el clado Ib del virus de la [mpox](../../enfermedades/mpox/) en 2023-2024, seguir la adaptación a mamíferos del virus de la [gripe aviar](../../enfermedades/gripe-aviar/) H5N1 y vincular los poliovirus hallados en [aguas residuales](../vigilancia-de-aguas-residuales/) europeas en 2024 con un linaje surgido en Nigeria.

## Situación actual

- **OMS:** la *Estrategia mundial de vigilancia genómica de patógenos con potencial pandémico y epidémico 2022-2032* pide que todos los países tengan acceso a la secuenciación, directamente o mediante redes regionales. En 2023 la OMS lanzó la Red Internacional de Vigilancia de Patógenos (IPSN) desde su centro de inteligencia pandémica de Berlín.
- **Reglas de reparto:** el [Reglamento Sanitario Internacional](../reglamento-sanitario-internacional/) enmendado (en vigor desde septiembre de 2025) y el Acuerdo de la OMS sobre Pandemias (adoptado en mayo de 2025) abordan el intercambio de patógenos y secuencias; el anexo sobre acceso a patógenos y reparto de beneficios (PABS) se negociaba por separado, y el acuerdo no entra en vigor hasta que se adopte. Consulta su estado actualizado en la ficha sobre [el Acuerdo de la OMS sobre Pandemias](../../novedades/el-acuerdo-de-la-oms-sobre-pandemias/).

## Eficacia y límites

- **Sesgos de muestreo:** si solo se secuencian casos graves o de viajeros, la proporción de una variante no representa a la población.
- **Desigualdad:** durante la pandemia, unos pocos países de renta alta aportaron la mayoría de las secuencias; las variantes pueden surgir donde menos se mira.
- **Retrasos:** de la toma de muestra a la secuencia publicada pueden pasar semanas, lo que resta utilidad para decisiones inmediatas.
- **Interpretación:** una mutación no implica más gravedad; hacen falta datos clínicos y de laboratorio. Dos genomas idénticos sugieren, pero no prueban, transmisión directa.
- **Ética y privacidad:** los metadatos (fecha, lugar, edad) son necesarios pero pueden identificar a personas en poblaciones pequeñas.

## Debates y errores frecuentes

- **«Una variante nueva es siempre peor.»** La inmensa mayoría de las mutaciones no cambian nada relevante. Se clasifican como variantes «bajo vigilancia», «de interés» o «de preocupación» según la evidencia.
- **«La secuenciación diagnostica la infección.»** No: se hace sobre muestras ya positivas y su papel es de salud pública.
- **«El nombre de una variante indica su origen.»** La OMS usa letras griegas precisamente para evitar el estigma geográfico.

## Fuentes

1. Organización Mundial de la Salud. *Global genomic surveillance strategy for pathogens with pandemic and epidemic potential, 2022–2032*. Ginebra: OMS; 2022.
2. GISAID. [SARS-CoV-2 data sharing: 222 countries and territories](https://gisaid.org/fileadmin/c/gisaid/files/pdfs/222_Countries_SARS-CoV-2_data_sharing.pdf). Datos a 31 de enero de 2026.
3. Ministerio de Sanidad, ISCIII. [Integración de la secuenciación genómica en el sistema de vigilancia del SARS-CoV-2: Red de laboratorios de secuenciación](https://www.sanidad.gob.es/profesionales/saludPublica/ccayes/alertasActual/nCov/documentos/RED_VIGILANCIA_GENOMICA.pdf). Madrid: Ministerio de Sanidad.
4. Centro Nacional de Epidemiología y Centro Nacional de Microbiología (ISCIII). [Informe anual SiVIRA. Temporada 2024-2025](https://cne.isciii.es/documents/d/cne/informe_anual_sivira_2024_2025_20260312_publicar). Madrid: ISCIII; 2026.
5. Rambaut A, Holmes EC, O'Toole Á, et al. A dynamic nomenclature proposal for SARS-CoV-2 lineages to assist genomic epidemiology. *Nat Microbiol*. 2020;5(11):1403-1407.
6. [Notes from the Field: Detection of vaccine-derived poliovirus type 2 in wastewater — five European countries, September–December 2024](https://www.cdc.gov/mmwr/volumes/74/wr/mm7407a4.htm). *MMWR Morb Mortal Wkly Rep*. 2025;74(7).
7. Organización Mundial de la Salud. [Amended International Health Regulations enter into force](https://www.who.int/news/item/19-09-2025-amended-international-health-regulations-enter-into-force). Ginebra: OMS; 19 de septiembre de 2025.
