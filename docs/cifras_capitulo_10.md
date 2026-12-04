# Cifras del capítulo 10

Generado por `notebooks/05_cifras_capitulo_10.py`. **No editar a mano**: se vuelve a ejecutar cuando el modelo cambia.

- Revisión del código: `d0f7b5fe6987d18655fe5c2aea752ed3741bdd0a-dirty`
- CoolProp 8.0.0
- Generado: 2026-12-03 13:32
- Secciones: compresor, malla, intercambiadores, bandas, dominio, incertidumbre

> **Aviso**: árbol de trabajo con cambios sin confirmar; estas cifras no son reproducibles tal cual (§6.12).

## compresor

### Validación del compresor por polinomios (N1)

Criterio de N1: caudal ≤ 5 %, potencia al eje ≤ 8 %, descarga ≤ 5 K, como desviación máxima. Desviación = modelo − fabricante.

#### Ajuste (no es validación: los puntos están consumidos)

| Conjunto | Puntos | Caudal máx. | Caudal medio | Potencia máx. | Potencia media | Descarga máx. | Descarga media | N1 |
|---|---|---|---|---|---|---|---|---|
| 960 rpm | 57 | 0.79 % | 0.00 % | 0.72 % | 0.00 % | 1.61 K | +0.00 K | sí |
| 1100 rpm | 57 | 0.52 % | 0.00 % | 0.56 % | 0.00 % | 1.62 K | +0.00 K | sí |
| 1250 rpm | 57 | 0.58 % | 0.00 % | 0.43 % | 0.00 % | 1.57 K | +0.00 K | sí |
| 1450 rpm | 57 | 0.47 % | 0.00 % | 0.36 % | 0.00 % | 1.62 K | +0.00 K | sí |

#### Velocidad: la omitida y los puntos del 29/09/2026

| Conjunto | Puntos | Caudal máx. | Caudal medio | Potencia máx. | Potencia media | Descarga máx. | Descarga media | N1 |
|---|---|---|---|---|---|---|---|---|
| 1100 rpm con 960, 1250, 1450 | 57 | 0.67 % | -0.07 % | 0.70 % | -0.09 % | 1.55 K | +0.04 K | sí |
| 1250 rpm con 960, 1100, 1450 | 57 | 0.66 % | 0.09 % | 0.83 % | 0.11 % | 1.65 K | -0.04 K | sí |
| 960 rpm, puntos del 29/09/2026 | 4 | 0.18 % | -0.04 % | 0.33 % | -0.09 % | 0.33 K | -0.22 K | sí |
| 1200 rpm, puntos del 29/09/2026 | 4 | 0.56 % | -0.06 % | 0.24 % | 0.04 % | 0.32 K | -0.24 K | sí |

#### Recalentamiento: regla de conservación de los rendimientos de 5 K

| Conjunto | Puntos | Caudal máx. | Caudal medio | Potencia máx. | Potencia media | Descarga máx. | Descarga media | N1 |
|---|---|---|---|---|---|---|---|---|
| catálogo, 1 K | 46 | 0.55 % | -0.03 % | 0.40 % | -0.01 % | 1.37 K | -0.02 K | sí |
| 1 K, puntos del 29/09/2026 | 2 | 0.12 % | 0.12 % | 0.12 % | -0.02 % | 0.38 K | -0.32 K | sí |
| 10 K, puntos del 29/09/2026 | 2 | 0.21 % | 0.17 % | 0.11 % | -0.02 % | 0.29 K | -0.24 K | sí |
| control del 29/09/2026 (2/45 °C, 1 K) | 1 | 0.19 % | 0.19 % | 0.03 % | -0.03 % | 0.39 K | -0.39 K | sí |

**N1 se cumple** en todas las validaciones. Peor caso: caudal 0.67 %, potencia 0.83 %, descarga 1.65 K. Dominio de validez del compresor: su envolvente (zonas sin límites y de refrigeración suplementaria del diagrama), de 960 a 1450 rpm y de 1 a 10 K de recalentamiento.


## malla

### Discretización de trabajo (60 / 12) frente a la más fina (240 / 48)

| Modo | Q útil | W eléctrica | Indicador | Carga (peor) | Series no monótonas |
|---|---|---|---|---|---|
| M-1 | 0.107 % | 0.063 % | 0.044 % | 0.57 % | T_dis |
| M-2 | 0.074 % | 0.030 % | 0.104 % | 2.40 % | W_el, indicador, T_cond, T_dis |
| M-3 | 0.152 % | 0.019 % | 0.133 % | 3.15 % | T_evap, T_dis |
| M-4 | 0.002 % | 0.047 % | 0.044 % | 2.93 % | Q_util, T_evap |
| M-5 | 0.032 % | 0.151 % | 0.119 % | 3.28 % | Q_util |

### M-1

| Segmentos / volúmenes | Q útil | W eléctrica | Indicador | T_evap °C | T_cond °C | T_dis °C | Carga (peor) | Válido | Tiempo |
|---|---|---|---|---|---|---|---|---|---|
| 30 / 6 | 9854.6 W | 3496.8 W | 2.8182 | 2.391 | 43.164 | 120.84 | 470.3 g | False | 206 s |
| 60 / 12 | 9866.3 W | 3499.6 W | 2.8193 | 2.425 | 43.202 | 120.84 | 471.1 g | True | 12 s |
| 120 / 24 | 9873.3 W | 3501.1 W | 2.8200 | 2.445 | 43.222 | 120.83 | 472.5 g | True | 16 s |
| 240 / 48 | 9876.9 W | 3501.8 W | 2.8205 | 2.454 | 43.231 | 120.83 | 473.8 g | True | 24 s |


### M-2

| Segmentos / volúmenes | Q útil | W eléctrica | Indicador | T_evap °C | T_cond °C | T_dis °C | Carga (peor) | Válido | Tiempo |
|---|---|---|---|---|---|---|---|---|---|
| 30 / 6 | 10475.2 W | 3693.6 W | 2.8360 | 4.308 | 45.907 | 122.76 | 366.5 g | True | 5 s |
| 60 / 12 | 10478.3 W | 3697.0 W | 2.8343 | 4.326 | 45.959 | 122.86 | 370.6 g | True | 6 s |
| 120 / 24 | 10482.3 W | 3697.1 W | 2.8353 | 4.333 | 45.957 | 122.83 | 374.7 g | True | 8 s |
| 240 / 48 | 10486.0 W | 3695.9 W | 2.8372 | 4.336 | 45.934 | 122.75 | 379.7 g | True | 19 s |


### M-3

| Segmentos / volúmenes | Q útil | W eléctrica | Indicador | T_evap °C | T_cond °C | T_dis °C | Carga (peor) | Válido | Tiempo |
|---|---|---|---|---|---|---|---|---|---|
| 30 / 6 | 8349.0 W | 3638.2 W | 2.2949 | 0.367 | 47.438 | 141.53 | 306.2 g | True | 16 s |
| 60 / 12 | 8353.9 W | 3638.3 W | 2.2961 | 0.364 | 47.444 | 141.56 | 319.7 g | True | 14 s |
| 120 / 24 | 8360.9 W | 3638.4 W | 2.2979 | 0.360 | 47.451 | 141.60 | 326.5 g | True | 28 s |
| 240 / 48 | 8366.6 W | 3639.0 W | 2.2992 | 0.367 | 47.456 | 141.59 | 330.1 g | True | 48 s |


### M-4

| Segmentos / volúmenes | Q útil | W eléctrica | Indicador | T_evap °C | T_cond °C | T_dis °C | Carga (peor) | Válido | Tiempo |
|---|---|---|---|---|---|---|---|---|---|
| 30 / 6 | 10843.8 W | 3636.4 W | 2.9820 | 0.366 | 47.400 | 141.42 | 307.6 g | True | 14 s |
| 60 / 12 | 10841.3 W | 3637.6 W | 2.9803 | 0.363 | 47.429 | 141.52 | 320.3 g | True | 16 s |
| 120 / 24 | 10838.7 W | 3638.3 W | 2.9791 | 0.360 | 47.448 | 141.59 | 326.6 g | True | 22 s |
| 240 / 48 | 10841.6 W | 3639.3 W | 2.9790 | 0.368 | 47.463 | 141.61 | 330.0 g | True | 43 s |


### M-5

| Segmentos / volúmenes | Q útil | W eléctrica | Indicador | T_evap °C | T_cond °C | T_dis °C | Carga (peor) | Válido | Tiempo |
|---|---|---|---|---|---|---|---|---|---|
| 30 / 6 | 19979.7 W | 4216.9 W | 4.7380 | 17.173 | 50.543 | 102.19 | 258.5 g | True | 8 s |
| 60 / 12 | 19978.4 W | 4221.5 W | 4.7325 | 17.176 | 50.595 | 102.31 | 269.6 g | True | 10 s |
| 120 / 24 | 19982.7 W | 4225.9 W | 4.7287 | 17.187 | 50.645 | 102.41 | 275.4 g | True | 9 s |
| 240 / 48 | 19984.8 W | 4227.9 W | 4.7269 | 17.193 | 50.668 | 102.46 | 278.8 g | True | 24 s |


## intercambiadores

### Fichas de fabricante

`validacion`: la magnitud no intervino en ningún anclaje. `coherencia`: ficha consumida por un anclaje (§6.3.1).

| Ficha | Magnitud | Modelo | Ficha | Desviación | Estatuto |
|---|---|---|---|---|---|
| Frimetal CBN-21, evaporador a bomba (26/03/2026) | Potencia | 3124 | 2999 | 4.2 % | validacion |
| Frimetal CBN-21, evaporador a bomba (26/03/2026) | U global | 33.65 | 32 | 5.2 % | validacion |
| Frimetal CBN-21, evaporador a bomba (26/03/2026) | T aire salida [°C] | 5.834 | 5.9 | -0.07 K | validacion |
| Frimetal CBN-21, evaporador a bomba (26/03/2026) | Fraccion humeda | 0 | 0 | — | validacion |
| Frimetal CBN-21, condensador (16/03/2026) | Potencia | 1.23e+04 | 1.223e+04 | 0.6 % | coherencia |
| Frimetal CBN-21, condensador (16/03/2026) | T aire salida [°C] | 40.12 | 39.9 | +0.22 K | coherencia |
| Alfa Laval AlfaNova 27-30H (23/03/2026) | Potencia | 1.083e+04 | 1.05e+04 | 3.2 % | coherencia |
| Alfa Laval AlfaNova 27-30H (23/03/2026) | T agua salida [°C] | 45.14 | 45 | +0.14 K | coherencia |
| Alfa Laval AlfaNova 27-30H (23/03/2026) | Δp refrigerante por fricción [Pa] | 143 | 58 | 146.5 % | validacion |


## bandas

### Banda por modo (correlaciones evaluables dentro de su base)

| Modo | ΔQ útil (mín / máx) | ΔIndicador (mín / máx) |
|---|---|---|
| M-1 | -1.03 % / 0.01 % | -1.71 % / 0.03 % |
| M-2 | -0.79 % / 0.00 % | -2.08 % / 0.00 % |
| M-3 | -4.25 % / 0.00 % | -2.86 % / 0.00 % |
| M-4 | -3.68 % / 0.00 % | -2.29 % / 0.00 % |
| M-5 | -1.94 % / 0.00 % | -1.55 % / 0.00 % |

### M-1

| Componente | Familia | Alternativa | Estado | ΔQ útil | ΔW eléctrica | ΔIndicador | ΔT_evap K | ΔT_cond K |
|---|---|---|---|---|---|---|---|---|
| bateria | tube_boiling | gungor_winterton_horizontal | evaluada | 0.00 % | 0.00 % | 0.00 % | +0.00 | +0.00 |
| bateria | tube_boiling | cooper_solo | evaluada | 0.00 % | 0.00 % | 0.00 % | +0.00 | +0.00 |
| bateria | tube_condensation | ficha_cbn21_agregado | evaluada | -0.57 % | 1.16 % | -1.71 % | +0.05 | +0.76 |
| placas | plate_boiling | asymptotic_cooper | evaluada | -1.03 % | -0.29 % | -0.74 % | -0.24 | -0.08 |
| placas | plate_condensation | nusselt_film | no_evaluable | — | — | — | — | — |
| placas | plate_condensation | equivalent_Re | evaluada | 0.01 % | -0.02 % | 0.03 % | -0.00 | -0.01 |
| placas | singlephase | chevron_generic | no_evaluable | — | — | — | — | — |


Fuera de la banda, por estar fuera de su base geométrica: dittus_boelter en placas daría -21.62 % en el indicador.

### M-2

| Componente | Familia | Alternativa | Estado | ΔQ útil | ΔW eléctrica | ΔIndicador | ΔT_evap K | ΔT_cond K |
|---|---|---|---|---|---|---|---|---|
| bateria | tube_boiling | gungor_winterton_horizontal | evaluada | -0.00 % | -0.00 % | -0.00 % | -0.00 | -0.00 |
| bateria | tube_boiling | cooper_solo | evaluada | -0.00 % | -0.00 % | -0.00 % | -0.00 | -0.00 |
| bateria | tube_condensation | ficha_cbn21_agregado | evaluada | -0.70 % | 1.41 % | -2.08 % | +0.05 | +0.92 |
| placas | plate_boiling | asymptotic_cooper | evaluada | -0.79 % | -0.26 % | -0.54 % | -0.19 | -0.08 |
| placas | plate_condensation | nusselt_film | evaluada | -0.00 % | -0.00 % | -0.00 % | -0.00 | -0.00 |
| placas | plate_condensation | equivalent_Re | evaluada | -0.00 % | -0.00 % | -0.00 % | -0.00 | -0.00 |
| placas | singlephase | chevron_generic | no_evaluable | — | — | — | — | — |


Fuera de la banda, por estar fuera de su base geométrica: dittus_boelter en placas daría -13.50 % en el indicador.

### M-3

| Componente | Familia | Alternativa | Estado | ΔQ útil | ΔW eléctrica | ΔIndicador | ΔT_evap K | ΔT_cond K |
|---|---|---|---|---|---|---|---|---|
| bateria | tube_boiling | gungor_winterton_horizontal | evaluada | -2.63 % | -0.88 % | -1.77 % | -0.58 | -0.20 |
| bateria | tube_boiling | cooper_solo | evaluada | -4.25 % | -1.43 % | -2.86 % | -0.93 | -0.33 |
| bateria | tube_condensation | ficha_cbn21_agregado | evaluada | 0.00 % | 0.00 % | 0.00 % | +0.00 | +0.00 |
| placas | plate_boiling | asymptotic_cooper | evaluada | 0.00 % | 0.00 % | 0.00 % | +0.00 | +0.00 |
| placas | plate_condensation | nusselt_film | no_evaluable | — | — | — | — | — |
| placas | plate_condensation | equivalent_Re | evaluada | -1.65 % | 0.94 % | -2.57 % | +0.03 | +0.75 |
| placas | singlephase | chevron_generic | no_evaluable | — | — | — | — | — |


Fuera de la banda, por estar fuera de su base geométrica: dittus_boelter en placas daría -8.84 % en el indicador.

### M-4

| Componente | Familia | Alternativa | Estado | ΔQ útil | ΔW eléctrica | ΔIndicador | ΔT_evap K | ΔT_cond K |
|---|---|---|---|---|---|---|---|---|
| bateria | tube_boiling | gungor_winterton_horizontal | evaluada | -2.28 % | -0.88 % | -1.41 % | -0.58 | -0.20 |
| bateria | tube_boiling | cooper_solo | evaluada | -3.68 % | -1.42 % | -2.29 % | -0.93 | -0.32 |
| bateria | tube_condensation | ficha_cbn21_agregado | evaluada | 0.00 % | 0.00 % | 0.00 % | +0.00 | +0.00 |
| placas | plate_boiling | asymptotic_cooper | evaluada | 0.00 % | 0.00 % | 0.00 % | +0.00 | +0.00 |
| placas | plate_condensation | nusselt_film | no_evaluable | — | — | — | — | — |
| placas | plate_condensation | equivalent_Re | evaluada | -0.16 % | 0.67 % | -0.83 % | +0.02 | +0.53 |
| placas | singlephase | chevron_generic | no_evaluable | — | — | — | — | — |


Fuera de la banda, por estar fuera de su base geométrica: dittus_boelter en placas daría -15.75 % en el indicador.

### M-5

| Componente | Familia | Alternativa | Estado | ΔQ útil | ΔW eléctrica | ΔIndicador | ΔT_evap K | ΔT_cond K |
|---|---|---|---|---|---|---|---|---|
| bateria | tube_boiling | gungor_winterton_horizontal | evaluada | 0.00 % | 0.00 % | 0.00 % | +0.00 | +0.00 |
| bateria | tube_boiling | cooper_solo | evaluada | -1.94 % | -0.40 % | -1.55 % | -0.61 | -0.18 |
| bateria | tube_condensation | ficha_cbn21_agregado | evaluada | 0.00 % | 0.00 % | 0.00 % | +0.00 | +0.00 |
| placas | plate_boiling | asymptotic_cooper | evaluada | 0.00 % | 0.00 % | 0.00 % | +0.00 | +0.00 |
| placas | plate_condensation | nusselt_film | no_evaluable | — | — | — | — | — |
| placas | plate_condensation | equivalent_Re | evaluada | -0.01 % | 0.21 % | -0.22 % | +0.01 | +0.10 |
| placas | singlephase | chevron_generic | no_evaluable | — | — | — | — | — |


Fuera de la banda, por estar fuera de su base geométrica: dittus_boelter en placas daría -43.66 % en el indicador.

## dominio

Compresor por polinomios de UNE-EN 12900 (15/10/2026): el dominio de validez es su envolvente, las zonas del diagrama que cubren los datos de VAP (sin límites y refrigeración suplementaria), de 960 a 1450 rpm y de 1 a 10 K de recalentamiento. Dentro, la admisibilidad la deciden solo los límites del compresor real (zona sin límites, 140 °C y presiones); fuera, el polinomio extrapola y el punto no es admisible.

| Punto | T_evap °C | T_cond °C | Relación de compresión | Zona del diagrama | Dominio del compresor | Válido | Admisible |
|---|---|---|---|---|---|---|---|
| M-1 diseño | 2.43 | 43.20 | 3.61 | sin_limites | dentro | True | True |
| M-2 diseño | 4.33 | 45.96 | 3.63 | sin_limites | dentro | True | True |
| M-3 diseño | 0.36 | 47.44 | 4.37 | sin_limites | dentro | True | False |
| M-4 diseño | 0.36 | 47.43 | 4.37 | sin_limites | dentro | True | False |
| M-5 diseño | 17.18 | 50.60 | 2.64 | fuera | fuera | True | False |
| M-4 aire 12 °C | 4.55 | 48.97 | 3.90 | sin_limites | dentro | True | True |
| M-4 aire 7 °C | 0.26 | 47.39 | 4.38 | sin_limites | dentro | True | False |
| M-4 aire 4 °C | -2.32 | 46.54 | 4.72 | refrigeracion_suplementaria | dentro | True | False |
| M-4 aire 2 °C | -3.98 | 46.02 | 4.96 | refrigeracion_suplementaria | dentro | True | False |
| M-4 aire 0 °C | -5.68 | 45.52 | 5.23 | fuera | fuera | True | False |
| M-4 aire -2 °C | -7.45 | 45.03 | 5.54 | fuera | fuera | True | False |
| M-4 aire -5 °C | -10.19 | 44.32 | 6.06 | fuera | fuera | True | False |
| M-4 aire -7 °C | -12.08 | 43.88 | 6.48 | fuera | fuera | True | False |
| M-4 aire -10 °C | -15.01 | 43.26 | 7.20 | fuera | fuera | True | False |
| M-2 aire 20 °C | 3.42 | 31.37 | 2.49 | sin_limites | dentro | True | True |
| M-2 aire 25 °C | 3.73 | 36.24 | 2.84 | sin_limites | dentro | True | True |
| M-2 aire 30 °C | 4.04 | 41.10 | 3.22 | sin_limites | dentro | True | True |
| M-2 aire 35 °C | 4.33 | 45.96 | 3.63 | sin_limites | dentro | True | True |
| M-2 aire 40 °C | 4.59 | 50.82 | 4.09 | sin_limites | dentro | True | True |


## incertidumbre

| Modo | Factor dominante (indicador) | μ* del indicador | Evaluaciones | No válidas |
|---|---|---|---|---|
| M-1 | eta_electromecanico | 6.28 % | 59 | 0 |
| M-2 | eta_electromecanico | 6.34 % | 59 | 0 |
| M-3 | eta_electromecanico | 6.25 % | 59 | 5 |
| M-4 | eta_electromecanico | 6.30 % | 59 | 0 |
| M-5 | eta_electromecanico | 6.54 % | 59 | 1 |

Rangos (decisión del autor, 29/09/2026). El ventilador no es factor: los 780 W son dato. El compresor entra como factor discreto: los dos extremos de la banda del error de ajuste de sus polinomios (decisión P3 del 15/10/2026): banda_desfavorable: caudal ×0.9921, potencia ×1.0083, descarga +1.65 K; banda_favorable: caudal ×1.0079, potencia ×0.9917, descarga -1.65 K.

| Factor | Nominal | Bajo | Alto | Fuente |
|---|---|---|---|---|
| C1_aire | 0.507 | 0.4816 | 0.5323 | ±5 %: validacion con la ficha de evaporador (+4.2 %) |
| Phi_placas | 1.15 | 1.1 | 1.3 | §9.6.4; arrastra beta y phi_c*phi_v |
| phi_md | 1 | 1 | 1.3 | hipotesis M2 (maldistribucion de la bateria) |
| eta_electromecanico | 0.882 | 0.82 | 0.89 | motor IE3-IE4 de 2.2-3 kW por correa de 0.95-0.98 |


### M-1

Sensibilidad local, cambio frente al nominal:

| Factor | Extremo | Valor | Válido | Q útil | W eléctrica | Indicador | Carga (peor) | T_dis |
|---|---|---|---|---|---|---|---|---|
| C1_aire | bajo | 0.4816 | sí | -0.09 % | +0.19 % | -0.28 % | +0.11 % | +0.34 K |
| C1_aire | alto | 0.5323 | sí | +0.09 % | -0.17 % | +0.26 % | -0.18 % | -0.32 K |
| Phi_placas | bajo | 1.1 | sí | -1.13 % | -0.16 % | -0.97 % | -0.82 % | +0.82 K |
| Phi_placas | alto | 1.3 | sí | +2.79 % | +0.54 % | +2.24 % | +1.77 % | -1.74 K |
| phi_md | alto | 1.3 | sí | -0.16 % | +0.33 % | -0.49 % | +0.87 % | +0.60 K |
| eta_electromecanico | bajo | 0.82 | sí | +0.00 % | +5.88 % | -5.55 % | +0.00 % | +0.00 K |
| eta_electromecanico | alto | 0.89 | sí | +0.00 % | -0.70 % | +0.70 % | +0.00 % | +0.00 K |
| compresor banda_desfavorable | — | — | sí | -0.53 % | +0.61 % | -1.13 % | +0.14 % | +1.36 K |
| compresor banda_favorable | — | — | sí | +0.52 % | -0.61 % | +1.14 % | -0.14 % | -1.36 K |

Morris (r = 10, p = 4, semilla 20260929): μ* / σ del efecto elemental por rango completo del factor, en % del nominal (K para la descarga).

| Factor | Q útil | Indicador | Carga (peor) | T_dis K |
|---|---|---|---|---|
| C1_aire (n = 10) | 0.18 / 0.01 | 0.55 / 0.03 | 0.07 / 0.06 | 0.67 / 0.03 |
| Phi_placas (n = 10) | 3.80 / 0.24 | 2.99 / 0.30 | 2.32 / 0.46 | 2.38 / 0.27 |
| phi_md (n = 10) | 0.17 / 0.01 | 0.50 / 0.03 | 0.64 / 0.03 | 0.61 / 0.02 |
| eta_electromecanico (n = 10) | 0.00 / 0.00 | 6.28 / 0.10 | 0.00 / 0.00 | 0.00 / 0.00 |


### M-2

Sensibilidad local, cambio frente al nominal:

| Factor | Extremo | Valor | Válido | Q útil | W eléctrica | Indicador | Carga (peor) | T_dis |
|---|---|---|---|---|---|---|---|---|
| C1_aire | bajo | 0.4816 | sí | -0.13 % | +0.27 % | -0.40 % | -0.01 % | +0.48 K |
| C1_aire | alto | 0.5323 | sí | +0.12 % | -0.24 % | +0.37 % | +0.01 % | -0.44 K |
| Phi_placas | bajo | 1.1 | sí | -0.66 % | -0.22 % | -0.45 % | -0.51 % | +0.31 K |
| Phi_placas | alto | 1.3 | sí | +1.61 % | +0.52 % | +1.09 % | +1.49 % | -0.74 K |
| phi_md | alto | 1.3 | sí | -0.24 % | +0.48 % | -0.71 % | +0.77 % | +0.86 K |
| eta_electromecanico | bajo | 0.82 | sí | -0.00 % | +5.97 % | -5.63 % | -0.00 % | -0.00 K |
| eta_electromecanico | alto | 0.89 | sí | -0.00 % | -0.71 % | +0.71 % | -0.00 % | -0.00 K |
| compresor banda_desfavorable | — | — | sí | -0.57 % | +0.61 % | -1.17 % | -0.01 % | +1.40 K |
| compresor banda_favorable | — | — | sí | +0.56 % | -0.61 % | +1.18 % | -0.01 % | -1.40 K |

Morris (r = 10, p = 4, semilla 20260929): μ* / σ del efecto elemental por rango completo del factor, en % del nominal (K para la descarga).

| Factor | Q útil | Indicador | Carga (peor) | T_dis K |
|---|---|---|---|---|
| C1_aire (n = 10) | 0.25 / 0.01 | 0.75 / 0.03 | 0.04 / 0.01 | 0.91 / 0.03 |
| Phi_placas (n = 10) | 2.20 / 0.15 | 1.45 / 0.12 | 1.98 / 0.01 | 1.01 / 0.07 |
| phi_md (n = 10) | 0.24 / 0.01 | 0.71 / 0.03 | 0.77 / 0.01 | 0.85 / 0.01 |
| eta_electromecanico (n = 10) | 0.00 / 0.00 | 6.34 / 0.07 | 0.00 / 0.00 | 0.00 / 0.00 |


### M-3

Sensibilidad local, cambio frente al nominal:

| Factor | Extremo | Valor | Válido | Q útil | W eléctrica | Indicador | Carga (peor) | T_dis |
|---|---|---|---|---|---|---|---|---|
| C1_aire | bajo | 0.4816 | sí | -0.29 % | -0.09 % | -0.19 % | +0.12 % | +0.18 K |
| C1_aire | alto | 0.5323 | sí | +0.27 % | +0.09 % | +0.18 % | -0.12 % | -0.16 K |
| Phi_placas | bajo | 1.1 | sí | +0.61 % | +0.24 % | +0.37 % | -0.28 % | +0.58 K |
| Phi_placas | alto | 1.3 | sí | -1.36 % | -0.58 % | -0.78 % | +0.49 % | -1.39 K |
| phi_md | alto | 1.3 | sí | -1.13 % | -0.38 % | -0.76 % | +0.63 % | +0.71 K |
| eta_electromecanico | bajo | 0.82 | sí | +0.00 % | +5.94 % | -5.61 % | +0.00 % | +0.00 K |
| eta_electromecanico | alto | 0.89 | sí | +0.00 % | -0.71 % | +0.71 % | +0.00 % | +0.00 K |
| compresor banda_desfavorable | — | — | sí | -0.65 % | +0.62 % | -1.26 % | +0.13 % | +1.40 K |
| compresor banda_favorable | — | — | sí | +0.65 % | -0.62 % | +1.27 % | -0.13 % | -1.40 K |

Morris (r = 10, p = 4, semilla 20260929): μ* / σ del efecto elemental por rango completo del factor, en % del nominal (K para la descarga).

| Factor | Q útil | Indicador | Carga (peor) | T_dis K |
|---|---|---|---|---|
| C1_aire (n = 7) | 0.58 / 0.09 | 0.39 / 0.07 | 0.23 / 0.04 | 0.37 / 0.06 |
| Phi_placas (n = 7) | 1.90 / 0.19 | 1.08 / 0.15 | 0.73 / 0.13 | 1.93 / 0.15 |
| phi_md (n = 10) | 1.15 / 0.07 | 0.76 / 0.06 | 0.65 / 0.03 | 0.72 / 0.05 |
| eta_electromecanico (n = 8) | 0.00 / 0.00 | 6.25 / 0.06 | 0.00 / 0.00 | 0.00 / 0.00 |

Puntos no válidos (excluidos, no se relaja la tolerancia):

| Valores | Residuo | Mensaje |
|---|---|---|
| C1_aire = 0.5323, Phi_placas = 1.167, phi_md = 1, eta_electromecanico = 0.8667 | 6.0e-05 | `xtol` termination condition is satisfied. |
| C1_aire = 0.5323, Phi_placas = 1.167, phi_md = 1, eta_electromecanico = 0.82 | 6.0e-05 | `xtol` termination condition is satisfied. |
| C1_aire = 0.5323, Phi_placas = 1.167, phi_md = 1, eta_electromecanico = 0.89 | 6.0e-05 | `xtol` termination condition is satisfied. |
| C1_aire = 0.5323, Phi_placas = 1.167, phi_md = 1, eta_electromecanico = 0.89 | 6.0e-05 | `xtol` termination condition is satisfied. |
| C1_aire = 0.5323, Phi_placas = 1.167, phi_md = 1, eta_electromecanico = 0.8433 | 6.0e-05 | `xtol` termination condition is satisfied. |


### M-4

Sensibilidad local, cambio frente al nominal:

| Factor | Extremo | Valor | Válido | Q útil | W eléctrica | Indicador | Carga (peor) | T_dis |
|---|---|---|---|---|---|---|---|---|
| C1_aire | bajo | 0.4816 | sí | -0.25 % | -0.09 % | -0.15 % | +0.12 % | +0.18 K |
| C1_aire | alto | 0.5323 | sí | +0.23 % | +0.09 % | +0.14 % | -0.11 % | -0.16 K |
| Phi_placas | bajo | 1.1 | sí | -0.06 % | +0.24 % | -0.30 % | -0.26 % | +0.57 K |
| Phi_placas | alto | 1.3 | sí | +0.13 % | -0.54 % | +0.68 % | +0.17 % | -1.30 K |
| phi_md | alto | 1.3 | sí | -0.98 % | -0.37 % | -0.61 % | +0.60 % | +0.71 K |
| eta_electromecanico | bajo | 0.82 | sí | +0.00 % | +5.94 % | -5.61 % | +0.00 % | +0.00 K |
| eta_electromecanico | alto | 0.89 | sí | +0.00 % | -0.71 % | +0.71 % | +0.00 % | +0.00 K |
| compresor banda_desfavorable | — | — | sí | -0.35 % | +0.62 % | -0.97 % | +0.06 % | +1.41 K |
| compresor banda_favorable | — | — | sí | +0.34 % | -0.62 % | +0.96 % | -0.14 % | -1.39 K |

Morris (r = 10, p = 4, semilla 20260929): μ* / σ del efecto elemental por rango completo del factor, en % del nominal (K para la descarga).

| Factor | Q útil | Indicador | Carga (peor) | T_dis K |
|---|---|---|---|---|
| C1_aire (n = 10) | 0.49 / 0.07 | 0.30 / 0.05 | 0.22 / 0.03 | 0.36 / 0.05 |
| Phi_placas (n = 10) | 0.18 / 0.01 | 0.91 / 0.08 | 0.30 / 0.21 | 1.78 / 0.16 |
| phi_md (n = 10) | 1.00 / 0.06 | 0.61 / 0.05 | 0.63 / 0.03 | 0.73 / 0.05 |
| eta_electromecanico (n = 10) | 0.00 / 0.00 | 6.30 / 0.05 | 0.00 / 0.00 | 0.00 / 0.00 |


### M-5

Sensibilidad local, cambio frente al nominal:

| Factor | Extremo | Valor | Válido | Q útil | W eléctrica | Indicador | Carga (peor) | T_dis |
|---|---|---|---|---|---|---|---|---|
| C1_aire | bajo | 0.4816 | NO | -0.53 % | -0.09 % | -0.44 % | -0.13 % | +0.24 K |
| C1_aire | alto | 0.5323 | sí | +0.48 % | +0.11 % | +0.37 % | +0.09 % | -0.19 K |
| Phi_placas | bajo | 1.1 | sí | -0.04 % | +0.83 % | -0.86 % | +0.51 % | +0.95 K |
| Phi_placas | alto | 1.3 | sí | +0.08 % | -1.82 % | +1.93 % | -1.66 % | -2.08 K |
| phi_md | alto | 1.3 | sí | -0.99 % | -0.19 % | -0.79 % | -0.13 % | +0.42 K |
| eta_electromecanico | bajo | 0.82 | sí | +0.00 % | +6.16 % | -5.81 % | +0.00 % | +0.00 K |
| eta_electromecanico | alto | 0.89 | sí | +0.00 % | -0.73 % | +0.74 % | +0.00 % | +0.00 K |
| compresor banda_desfavorable | — | — | sí | -0.18 % | +0.49 % | -0.66 % | +0.05 % | +1.29 K |
| compresor banda_favorable | — | — | sí | +0.17 % | -0.47 % | +0.64 % | -0.07 % | -1.27 K |

Morris (r = 10, p = 4, semilla 20260929): μ* / σ del efecto elemental por rango completo del factor, en % del nominal (K para la descarga).

| Factor | Q útil | Indicador | Carga (peor) | T_dis K |
|---|---|---|---|---|
| C1_aire (n = 10) | 0.99 / 0.02 | 0.79 / 0.04 | 0.21 / 0.02 | 0.42 / 0.02 |
| Phi_placas (n = 10) | 0.11 / 0.01 | 2.62 / 0.26 | 2.20 / 0.04 | 2.88 / 0.28 |
| phi_md (n = 10) | 0.99 / 0.01 | 0.78 / 0.05 | 0.14 / 0.02 | 0.41 / 0.01 |
| eta_electromecanico (n = 10) | 0.00 / 0.00 | 6.54 / 0.09 | 0.00 / 0.00 | 0.00 / 0.00 |

Puntos no válidos (excluidos, no se relaja la tolerancia):

| Valores | Residuo | Mensaje |
|---|---|---|
| C1_aire = 0.4816 | 2.8e-05 | `xtol` termination condition is satisfied. [arranque alternativo: pinzamientos 3 |

