---
title: Calculadora de tamaño muestral
desc: Calcula cuántas personas necesita un estudio para estimar una prevalencia con la precisión deseada o para detectar una diferencia entre dos grupos con potencia suficiente. Fórmulas, ejemplos resueltos, pérdidas, efecto de diseño y errores frecuentes.
img: calcul-calculadora-de-tamano-muest
img_alt: Tubos de muestras en un laboratorio clínico
img_pie: El tamaño de la muestra se decide antes de empezar el estudio, no al final.
health: si
grupo: Herramientas
rel: conceptos-y-metodos/intervalos-de-confianza-y-valor-p, conceptos-y-metodos/ensayos-clinicos-aleatorizados, conceptos-y-metodos/estudios-transversales, calculadoras/calculadora-de-intervalos-de-confianza, guias-y-recursos/consort
---
**En resumen**

- **Para qué sirve:** Estima cuántos participantes hacen falta para que un estudio responda a su pregunta: estimar una cifra con precisión o detectar una diferencia real si existe.
- **Qué datos necesitas:** Nivel de confianza (habitualmente 95 %), potencia (80-90 %), la proporción o la desviación estándar esperadas y la precisión o la diferencia mínima que importa.
- **Cómo leer el resultado:** Es un **mínimo** aproximado por grupo o en total, al que hay que sumar las pérdidas previstas.
- **Cuidado con:** Las hipótesis optimistas (efectos grandes) dan muestras pequeñas y estudios sin potencia; un estudio pequeño «sin diferencias» no demuestra que no las haya.

## Para qué sirve

Un estudio demasiado pequeño no puede responder a su pregunta y expone a los participantes sin beneficio; uno demasiado grande malgasta recursos. Por eso las guías [CONSORT](../../guias-y-recursos/consort/) 2025 y SPIRIT 2025 piden explicar **cómo se calculó el tamaño muestral** en todo [ensayo clínico](../../conceptos-y-metodos/ensayos-clinicos-aleatorizados/) y en su protocolo, y [STROBE](../../guias-y-recursos/strobe/) pide justificarlo en los estudios observacionales.

## Fórmulas

Valores de Z más usados: confianza del 95 % → Zα = 1,96 (bilateral); potencia del 80 % → Zβ = 0,84; potencia del 90 % → Zβ = 1,28.

| Objetivo | Fórmula (texto plano) |
|---|---|
| Estimar una proporción (prevalencia) | n = Zα² × p × (1 − p) / e² |
| Corrección para población finita (N) | n ajustada = n / [1 + (n − 1) / N] |
| Comparar dos proporciones (por grupo) | n = [Zα × √(2 p̄ (1 − p̄)) + Zβ × √(p1(1 − p1) + p2(1 − p2))]² / (p1 − p2)², con p̄ = (p1 + p2)/2 |
| Comparar dos medias (por grupo) | n = 2 × (Zα + Zβ)² × σ² / Δ² |
| Ajuste por pérdidas (L) | n final = n / (1 − L) |
| Muestreo por conglomerados | n final = n × efecto de diseño |

p es la proporción esperada, e el margen de error (mitad del ancho del intervalo), σ la desviación estándar y Δ la diferencia mínima relevante.

## Qué datos necesitas

- **Proporción o desviación estándar esperadas:** de estudios previos, de un piloto o de la vigilancia. Si no tienes idea de una proporción, p = 0,5 da el tamaño máximo.
- **Precisión deseada** (en un estudio descriptivo) o **diferencia mínima clínicamente relevante** (en uno comparativo).
- **Error α** (normalmente 0,05) y **potencia** (1 − β, normalmente 0,80 o 0,90).
- **Pérdidas o no respuesta** previstas y, si hay conglomerados (colegios, centros de salud), el **efecto de diseño**.

## Ejemplos resueltos

**Ejemplo 1 (datos inventados): estimar una prevalencia.** Una encuesta quiere estimar la prevalencia de tabaquismo en adolescentes, que se espera en torno al 30 %, con un margen de ±5 puntos y confianza del 95 %.

1. n = 1,96² × 0,30 × 0,70 / 0,05² = 3,8416 × 0,21 / 0,0025 = **323**.
2. Si el instituto tiene solo 2.000 alumnos: 323 / [1 + 322 / 2.000] = **278**.
3. Si se espera un 20 % de no respuesta: 323 / 0,80 = **404**.
4. Si se muestrean aulas enteras con un efecto de diseño de 2: 323 × 2 = **646**.

**Ejemplo 2 (datos inventados): comparar dos proporciones.** Un ensayo espera reducir un evento del 20 % al 10 %, con α = 0,05 bilateral y potencia del 80 %.

1. p̄ = 0,15; √(2 × 0,15 × 0,85) = 0,505; √(0,16 + 0,09) = 0,50.
2. n = (1,96 × 0,505 + 0,84 × 0,50)² / 0,10² = (0,990 + 0,421)² / 0,01 = **199 por grupo**.
3. Con potencia del 90 % (Zβ = 1,28): **266 por grupo**.

**Ejemplo 3 (datos inventados): comparar dos medias.** Se quiere detectar una diferencia de 5 mmHg en presión arterial con σ = 10 mmHg, α = 0,05 y potencia del 80 %: n = 2 × 2,80² × 100 / 25 = **63 por grupo**.

## Cómo leer el resultado

| Si cambias… | El tamaño muestral… |
|---|---|
| El margen de error a la mitad | Se multiplica por 4 |
| La diferencia a detectar a la mitad | Se multiplica por 4 |
| La potencia del 80 % al 90 % | Aumenta un tercio aproximadamente |
| La confianza del 95 % al 99 % | Aumenta en torno a un 50-75 % |
| p hacia 0,5 | Aumenta (máximo en p = 0,5) |

**Cuidado con la interpretación.** Un estudio que no encuentra diferencias con una muestra pequeña es **no concluyente**, no negativo: la ausencia de evidencia no es evidencia de ausencia. Mira el [intervalo de confianza](../../conceptos-y-metodos/intervalos-de-confianza-y-valor-p/), que suele ser amplísimo, y calcúlalo con la [calculadora de intervalos de confianza](../calculadora-de-intervalos-de-confianza/).

## Limitaciones

- Las fórmulas son **aproximaciones** normales; para proporciones muy pequeñas, sucesos raros o análisis de supervivencia ([hazard ratio](../../conceptos-y-metodos/hazard-ratio-y-analisis-de-supervivencia/)) se usan métodos específicos.
- No sirven para [estudios de casos y controles](../../conceptos-y-metodos/estudios-de-casos-y-controles/) ni de [cohortes](../../conceptos-y-metodos/estudios-de-cohortes/) con fórmulas distintas (basadas en la OR o el RR esperados), ni para ensayos de no inferioridad.
- Si se analizan muchos subgrupos o desenlaces, la potencia de cada uno es menor.
- Ajustar la diferencia esperada para que «salga» un tamaño asequible es un error frecuente que produce estudios sin potencia.
- El tamaño no corrige [sesgos](../../conceptos-y-metodos/sesgos-en-epidemiologia/): una muestra enorme pero mal seleccionada da una respuesta precisa y equivocada.

En una encuesta de prevalencia ([estudio transversal](../../conceptos-y-metodos/estudios-transversales/)), la precisión importa más que la potencia; en un ensayo, al revés.

## Fuentes

1. Chan AW, Boutron I, Hopewell S, et al. SPIRIT 2025 statement: updated guideline for protocols of randomised trials. *BMJ*. 2025;389:e081477.
2. Hopewell S, Chan AW, Collins GS, et al. CONSORT 2025 statement: updated guideline for reporting randomised trials. *BMJ*. 2025;389:e081123.
3. Celentano DD, Szklo M, Farag YMK. *Gordis Epidemiology*. 7.ª ed. Filadelfia: Elsevier; 2024.
4. Lwanga SK, Lemeshow S. *Sample size determination in health studies: a practical manual*. Ginebra: OMS; 1991.
5. Fleiss JL, Levin B, Paik MC. *Statistical Methods for Rates and Proportions*. 3.ª ed. Hoboken: Wiley; 2003.
6. Altman DG, Bland JM. Absence of evidence is not evidence of absence. *BMJ*. 1995;311(7003):485.
