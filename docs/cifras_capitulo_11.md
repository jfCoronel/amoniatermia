# Cifras del capítulo 11

Generado por `notebooks/06_cifras_capitulo_11.py`. **No editar a mano**: se vuelve a ejecutar cuando el modelo cambia.

- Revisión del código: `d0f7b5fe6987d18655fe5c2aea752ed3741bdd0a`
- CoolProp 8.0.0
- Generado: 2026-12-03 13:32
- Secciones: factorial, diseno, h4, recalentamiento, h3, h6, modos, exergia, admisibilidad, figuras

## factorial

Niveles (decisión del autor, 30/09/2026). Caudales de agua y consignas de ACS de los puntos de diseño. Los nudos no convergidos y los no válidos se cuentan, no se descartan.

| Factor | Niveles |
|---|---|
| Aire, frío (M-1, M-2) | 20 / 25 / 30 / 35 / 40 °C |
| Aire, calor (M-3, M-4) | -10 / -7 / 2 / 7 / 12 °C |
| Aire, M-5 | -7 / 2 / 7 / 12 / 20 / 35 °C |
| Agua de climatización, entrada (frío) | 10 / 12 / 15 °C |
| Agua de climatización, entrada (calor) | 30 / 35 / 40 °C |
| Recalentamiento | 3 / 5 / 8 K |
| Subenfriamiento | 0 / 2 / 5 K |

| Modo | Nudos | Convergidos | Válidos | Admisibles | Indicador (válidos) |
|---|---|---|---|---|---|
| M-1 | 135 | 131 | 131 | 105 | 2.37 – 4.20 |
| M-2 | 135 | 135 | 135 | 128 | 2.34 – 4.37 |
| M-3 | 135 | 135 | 135 | 27 | 1.06 – 3.40 |
| M-4 | 135 | 134 | 134 | 60 | 1.78 – 4.01 |
| M-5 | 54 | 54 | 54 | 24 | 1.98 – 5.02 |


## diseno

### H4: presupuesto único de RS-5

Equilibrio de refrigeración del §9.7.8 (M-2, evaporación impuesta a 2 °C, aire a 35 °C, recalentamiento 1 K, subenfriamiento 0): 9.49 kW, presupuesto de **474 g** (decisión 1 del 01/10/2026). DISCREPANCIA declarada: el sistema completo en el punto de diseño de M-2 entrega 10.48 kW, que daría 524 g; el capítulo debe decir de cuál de los dos equilibrios se trata.

| Modo | Válido | Componentes | Líneas | Sistema | Fracción del presupuesto único | Fracción con la capacidad del modo (informativa) |
|---|---|---|---|---|---|---|
| M-1 | True | 471 g | 37 g | 508 g | 1.071 | 1.030 |
| M-2 | True | 371 g | 49 g | 419 g | 0.883 | 0.800 |
| M-3 | True | 320 g | 25 g | 344 g | 0.725 | 0.808 |
| M-4 | True | 320 g | 25 g | 345 g | 0.727 | 0.809 |
| M-5 | True | 270 g | 28 g | 296 g | 0.623 | 0.341 |

**Modo más desfavorable: M-1, 1.071 del presupuesto** (H4 NO se cumple en el peor caso de la banda; en M-1 el resultado se publica en el límite, decisión 1 del 30/09/2026: depende de la geometría de líneas, de 0.99 a 1.07).

### H6: destrucción de exergía y margen recuperable en el compresor

Cota técnica: el mismo compresor con el mejor rendimiento isoentrópico de su catálogo, η_is = 0.732 (T₀ = 5 °C, T_k = 40 °C; mediana 0.710). Cota termodinámica: la exergía destruida en el compresor con su motor. Las dos son de primer orden (misma capacidad y mismo ciclo). Un η_is del punto por encima del del catálogo es extrapolación (M-5 está fuera del dominio del compresor) y da margen técnico nulo.

| Modo | y_D del compresor con motor | Mayor del ciclo | Indicador | η_is del punto | Cota termodinámica | Cota técnica |
|---|---|---|---|---|---|---|
| M-1 | 0.542 | compresor_con_motor | 2.819 | 0.722 | 900 W (34.6 %) | 37 W (1.1 %) |
| M-2 | 0.514 | compresor_con_motor | 2.834 | 0.729 | 951 W (34.6 %) | 15 W (0.4 %) |
| M-3 | 0.586 | compresor_con_motor | 2.296 | 0.709 | 909 W (33.3 %) | 92 W (2.6 %) |
| M-4 | 0.572 | compresor_con_motor | 2.980 | 0.709 | 909 W (33.3 %) | 92 W (2.6 %) |
| M-5 | 0.338 | compresor_con_motor | 4.732 | 0.761 | 1069 W (33.9 %) | 0 W (0.0 %) |


## h4

Presupuesto único de RS-5: 474 g (50 g/kW sobre los 9.49 kW del equilibrio de refrigeración del §9.7.8). Peor caso de la banda de fracción de huecos; sistema = componentes + líneas adoptadas (decisión 3b). Es SENSIBILIDAD: el veredicto de H4 se toma en los puntos de diseño (decisión 2 del 01/10/2026, sección `diseno`).

| Modo | Nudos válidos | Carga peor | Fracción del presupuesto | Nudos por encima | Condición del peor |
|---|---|---|---|---|---|
| M-1 | 131 | 657 g | 1.38 | 72 | T_aire_C = 40, T_agua_C = 10, recalentamiento_K = 3, subenfriamiento_K = 5 |
| M-2 | 135 | 508 g | 1.07 | 26 | T_aire_C = 40, T_agua_C = 10, recalentamiento_K = 3, subenfriamiento_K = 5 |
| M-3 | 135 | 489 g | 1.03 | 1 | T_aire_C = -10, T_agua_C = 40, recalentamiento_K = 3, subenfriamiento_K = 5 |
| M-4 | 134 | 513 g | 1.08 | 9 | T_aire_C = -10, T_agua_C = 40, recalentamiento_K = 3, subenfriamiento_K = 5 |
| M-5 | 54 | 313 g | 0.66 | 0 | T_aire_C = 35, recalentamiento_K = 3, subenfriamiento_K = 5 |

### Fracción del presupuesto frente al subenfriamiento

| Modo | Subenfriamiento | Mínima | Máxima |
|---|---|---|---|
| M-1 | 0 K | 0.83 | 1.03 |
| M-1 | 2 K | 0.92 | 1.14 |
| M-1 | 5 K | 1.11 | 1.38 |
| M-2 | 0 K | 0.68 | 0.86 |
| M-2 | 2 K | 0.76 | 0.93 |
| M-2 | 5 K | 0.92 | 1.07 |
| M-3 | 0 K | 0.57 | 0.80 |
| M-3 | 2 K | 0.59 | 0.82 |
| M-3 | 5 K | 0.64 | 1.03 |
| M-4 | 0 K | 0.64 | 0.79 |
| M-4 | 2 K | 0.66 | 0.81 |
| M-4 | 5 K | 0.70 | 1.08 |
| M-5 | 0 K | 0.34 | 0.63 |
| M-5 | 2 K | 0.35 | 0.64 |
| M-5 | 5 K | 0.36 | 0.66 |


## recalentamiento

Cambio frente a 5 K en los mismos nudos (resto de factores igual).

| Modo | Recalentamiento | Pares | Indicador | Carga (peor) | Descarga |
|---|---|---|---|---|---|
| M-1 | 3 K | 44 | 0.7 % … 0.9 % | 0.5 % … 1.4 % | -3.4 … -2.6 K |
| M-1 | 8 K | 41 | -2.3 % … -1.4 % | -3.6 % … -1.3 % | +4.1 … +5.9 K |
| M-2 | 3 K | 45 | 0.5 % … 0.6 % | 1.7 % … 3.5 % | -3.1 … -2.5 K |
| M-2 | 8 K | 45 | -3.5 % … -1.2 % | -10.2 % … -3.2 % | +4.0 … +7.1 K |
| M-3 | 3 K | 45 | 1.4 % … 6.5 % | 0.8 % … 7.3 % | -11.7 … -2.9 K |
| M-3 | 8 K | 45 | -15.3 % … -3.7 % | -13.4 % … 1.6 % | +5.5 … +29.6 K |
| M-4 | 3 K | 44 | 0.9 % … 3.6 % | -0.2 % … 8.1 % | -11.7 … -3.0 K |
| M-4 | 8 K | 44 | -10.6 % … -2.7 % | -11.5 % … 3.3 % | +5.6 … +29.6 K |
| M-5 | 3 K | 18 | 0.3 % … 2.3 % | 1.1 % … 9.4 % | -6.7 … -2.4 K |
| M-5 | 8 K | 18 | -8.1 % … -0.6 % | -24.3 % … -2.0 % | +3.6 … +20.0 K |


## h3

Mismo aire, misma entrada de agua y mismas consignas (recalentamiento 5 K, subenfriamiento 2 K); el ACS sale siempre a la consigna de 67 °C, que impone R3. Los cuatro modos comparten el caudal de climatización (0.45 kg/s, 01/10/2026), de modo que la diferencia es solo la recuperación. ΔCOP global: el del modo con recuperación frente al indicador del modo sin ella.

| Modos | Aire | Agua | ACS recuperado | Margen de no condensación | Δp_k | ΔCOP global |
|---|---|---|---|---|---|---|
| M-1 / M-2 | 20 °C | 10 °C | 1056 W / 28.4 kg/h | +14.64 K | -562 mbar | 6.1 % |
| M-1 / M-2 | 20 °C | 12 °C | 1047 W / 28.2 kg/h | +14.78 K | -593 mbar | 5.3 % |
| M-1 / M-2 | 20 °C | 15 °C | 1028 W / 27.7 kg/h | +14.99 K | -640 mbar | 4.2 % |
| M-1 / M-2 | 25 °C | 15 °C | 1383 W / 37.2 kg/h | +9.41 K | -854 mbar | 8.9 % |
| M-1 / M-2 | 25 °C | 12 °C | 1370 W / 36.9 kg/h | +9.37 K | -778 mbar | 9.8 % |
| M-1 / M-2 | 25 °C | 10 °C | 1361 W / 36.6 kg/h | +9.34 K | -731 mbar | 10.6 % |
| M-1 / M-2 | 30 °C | 10 °C | 1676 W / 45.1 kg/h | +4.56 K | -946 mbar | 15.5 % |
| M-1 / M-2 | 30 °C | 12 °C | 1704 W / 45.9 kg/h | +4.57 K | -1013 mbar | 14.8 % |
| M-1 / M-2 | 30 °C | 15 °C | 1746 W / 47.0 kg/h | +4.57 K | -1115 mbar | 13.9 % |
| M-1 / M-2 | 35 °C | 15 °C | 2104 W / 56.6 kg/h | +0.51 K | -1438 mbar | 19.1 % |
| M-1 / M-2 | 35 °C | 12 °C | 2036 W / 54.8 kg/h | +0.47 K | -1307 mbar | 20.0 % |
| M-1 / M-2 | 35 °C | 10 °C | 1991 W / 53.6 kg/h | +0.43 K | -1224 mbar | 20.7 % |
| M-1 / M-2 | 40 °C | 10 °C | 2467 W / 66.4 kg/h | -8.20 K | -1495 mbar | 27.6 % |
| M-1 / M-2 | 40 °C | 12 °C | 2530 W / 68.1 kg/h | -7.81 K | -1599 mbar | 26.7 % |
| M-1 / M-2 | 40 °C | 15 °C | 2627 W / 70.7 kg/h | -7.35 K | -1765 mbar | 25.6 % |
| M-3 / M-4 | -10 °C | 30 °C | 1352 W / 36.4 kg/h | +3.64 K | +174 mbar | -0.8 % |
| M-3 / M-4 | -10 °C | 35 °C | 1515 W / 40.8 kg/h | -1.76 K | +53 mbar | -0.2 % |
| M-3 / M-4 | -10 °C | 40 °C | 1816 W / 48.9 kg/h | -17.29 K | -33 mbar | 0.1 % |
| M-3 / M-4 | -7 °C | 40 °C | 1945 W / 52.3 kg/h | -15.63 K | -27 mbar | 0.1 % |
| M-3 / M-4 | -7 °C | 35 °C | 1609 W / 43.3 kg/h | -1.36 K | +64 mbar | -0.2 % |
| M-3 / M-4 | -7 °C | 30 °C | 1424 W / 38.3 kg/h | +3.66 K | +202 mbar | -0.9 % |
| M-3 / M-4 | 2 °C | 30 °C | 1622 W / 43.6 kg/h | +3.67 K | +305 mbar | -1.4 % |
| M-3 / M-4 | 2 °C | 35 °C | 1870 W / 50.3 kg/h | -0.51 K | +109 mbar | -0.4 % |
| M-3 / M-4 | 2 °C | 40 °C | 2290 W / 61.6 kg/h | -11.09 K | -9 mbar | 0.0 % |
| M-3 / M-4 | 7 °C | 40 °C | 2487 W / 66.9 kg/h | -9.66 K | +7 mbar | -0.0 % |
| M-3 / M-4 | 7 °C | 35 °C | 2015 W / 54.2 kg/h | -0.33 K | +141 mbar | -0.5 % |
| M-3 / M-4 | 7 °C | 30 °C | 1726 W / 46.5 kg/h | +3.64 K | +374 mbar | -1.7 % |
| M-3 / M-4 | 12 °C | 30 °C | 1842 W / 49.6 kg/h | +3.46 K | +452 mbar | -2.1 % |
| M-3 / M-4 | 12 °C | 35 °C | 2177 W / 58.6 kg/h | -0.40 K | +185 mbar | -0.7 % |
| M-3 / M-4 | 12 °C | 40 °C | 2700 W / 72.7 kg/h | -8.57 K | +25 mbar | -0.1 % |


## h6

Clasificación de componentes del ciclo con el ventilador como auxiliar (decisión 2 del 29/09/2026). El margen recuperable con velocidad variable queda pendiente del η_is de referencia de esa tecnología.

| Modo | Nudos válidos | y_D del compresor con motor | Nudos en que es el mayor | Mayor en los demás |
|---|---|---|---|---|
| M-1 | 131 | 0.474 – 0.560 | 131 / 131 | — |
| M-2 | 135 | 0.450 – 0.534 | 135 / 135 | — |
| M-3 | 135 | 0.526 – 0.673 | 135 / 135 | — |
| M-4 | 134 | 0.511 – 0.637 | 134 / 134 | — |
| M-5 | 54 | 0.317 – 0.557 | 45 / 54 | placas_clima (9) |


## modos

Criterio (decisión 3 del 30/09/2026): una penalización cuenta si supera la incertidumbre del modelo SOBRE LA DIFERENCIA. Cada alternativa de correlación (C10-7) y cada extremo de parámetro o juego del compresor (C10-8) se aplica a los dos modos a la vez; por grupo, el mayor cambio; los grupos se combinan en raíz de la suma de cuadrados, con la suma lineal como cota conservadora. Puntos de diseño, recalentamiento 5 K y subenfriamiento 2 K.

Dos lecturas, que el capítulo debe distinguir. En frío el ACS es un subproducto y la penalización es la del EER: en M-2 el desrecalentador trabaja como evaporador adicional (tren del §9.3.1) y en M-1 no. En calor el ACS se lleva parte del mismo calor, de modo que el COP de climatización baja por construcción; la penalización de rendimiento es la del COP global.

| Comparación | Magnitud | Diferencia | Banda (RSS) | Banda (lineal) | Significativa | Significativa (conservadora) |
|---|---|---|---|---|---|---|
| Frío, M-1 frente a M-2 | indicador del servicio (EER o COP de climatización) | -0.53 % | ± 1.24 % | ± 2.20 % | no | no |
| Frío, M-1 frente a M-2 | COP global con ACS frente al indicador sin ella | 20.00 % | ± 2.61 % | ± 4.81 % | sí | sí |
| Calor, M-3 frente a M-4 | indicador del servicio (EER o COP de climatización) | -22.96 % | ± 1.83 % | ± 3.30 % | sí | sí |
| Calor, M-3 frente a M-4 | COP global con ACS frente al indicador sin ella | -0.02 % | ± 0.33 % | ± 0.40 % | no | no |

#### Frío, M-1 frente a M-2: indicador del servicio

| Fuente | Grupo | Perturbación | Estado | Cambio de la diferencia | Cambio en el primero | Cambio en el segundo |
|---|---|---|---|---|---|---|
| correlacion | bateria/tube_boiling | gungor_winterton_horizontal | evaluada | 0.00 % | 0.00 % | -0.00 % |
| correlacion | bateria/tube_boiling | cooper_solo | evaluada | 0.00 % | 0.00 % | -0.00 % |
| correlacion | bateria/tube_condensation | ficha_cbn21_agregado | evaluada | 0.37 % | -1.71 % | -2.08 % |
| correlacion | placas/plate_boiling | asymptotic_cooper | evaluada | -0.20 % | -0.74 % | -0.54 % |
| correlacion | placas/plate_condensation | nusselt_film | no evaluable: MissingCorrectionFactor | — | — | — |
| correlacion | placas/plate_condensation | equivalent_Re | evaluada | 0.03 % | 0.03 % | -0.00 % |
| correlacion | placas/singlephase | chevron_generic | no evaluable: MissingData | — | — | — |
| parametro | C1_aire | C1_aire = 0.4816 | evaluada | 0.12 % | -0.28 % | -0.40 % |
| parametro | C1_aire | C1_aire = 0.5323 | evaluada | -0.11 % | 0.26 % | 0.37 % |
| parametro | Phi_placas | Phi_placas = 1.1 | evaluada | -0.52 % | -0.97 % | -0.45 % |
| parametro | Phi_placas | Phi_placas = 1.3 | evaluada | 1.13 % | 2.24 % | 1.09 % |
| parametro | phi_md | phi_md = 1.3 | evaluada | 0.22 % | -0.49 % | -0.71 % |
| parametro | eta_electromecanico | eta_electromecanico = 0.82 | evaluada | 0.08 % | -5.55 % | -5.63 % |
| parametro | eta_electromecanico | eta_electromecanico = 0.89 | evaluada | -0.01 % | 0.70 % | 0.71 % |
| parametro | compresor | juego banda_desfavorable | evaluada | 0.04 % | -1.13 % | -1.17 % |
| parametro | compresor | juego banda_favorable | evaluada | -0.05 % | 1.14 % | 1.18 % |


#### Calor, M-3 frente a M-4: indicador del servicio

| Fuente | Grupo | Perturbación | Estado | Cambio de la diferencia | Cambio en el primero | Cambio en el segundo |
|---|---|---|---|---|---|---|
| correlacion | bateria/tube_boiling | gungor_winterton_horizontal | evaluada | -0.28 % | -1.77 % | -1.41 % |
| correlacion | bateria/tube_boiling | cooper_solo | evaluada | -0.45 % | -2.86 % | -2.29 % |
| correlacion | bateria/tube_condensation | ficha_cbn21_agregado | evaluada | 0.00 % | 0.00 % | 0.00 % |
| correlacion | placas/plate_boiling | asymptotic_cooper | evaluada | 0.00 % | 0.00 % | 0.00 % |
| correlacion | placas/plate_condensation | nusselt_film | no evaluable: MissingCorrectionFactor | — | — | — |
| correlacion | placas/plate_condensation | equivalent_Re | evaluada | -1.35 % | -2.57 % | -0.83 % |
| correlacion | placas/singlephase | chevron_generic | no evaluable: MissingData | — | — | — |
| parametro | C1_aire | C1_aire = 0.4816 | evaluada | -0.03 % | -0.19 % | -0.15 % |
| parametro | C1_aire | C1_aire = 0.5323 | evaluada | 0.03 % | 0.18 % | 0.14 % |
| parametro | Phi_placas | Phi_placas = 1.1 | evaluada | 0.51 % | 0.37 % | -0.30 % |
| parametro | Phi_placas | Phi_placas = 1.3 | evaluada | -1.12 % | -0.78 % | 0.68 % |
| parametro | phi_md | phi_md = 1.3 | evaluada | -0.12 % | -0.76 % | -0.61 % |
| parametro | eta_electromecanico | eta_electromecanico = 0.82 | evaluada | -0.00 % | -5.61 % | -5.61 % |
| parametro | eta_electromecanico | eta_electromecanico = 0.89 | evaluada | 0.00 % | 0.71 % | 0.71 % |
| parametro | compresor | juego banda_desfavorable | evaluada | -0.23 % | -1.26 % | -0.97 % |
| parametro | compresor | juego banda_favorable | evaluada | 0.24 % | 1.27 % | 0.96 % |


## exergia

Reparto de la exergía destruida entre los componentes del ciclo (y_D del ciclo, sin el ventilador, decisión 2 del 29/09/2026; el compresor con su motor y su transmisión). Estado muerto: el aire exterior de cada punto.

| Modo | Compresor con motor | Placas de climatización | Batería | Desrecalentador | Válvula | Mayor |
|---|---|---|---|---|---|---|
| M-1 | 54.2 % | 16.3 % | 11.6 % | 9.3 % | 8.6 % | compresor_con_motor |
| M-2 | 51.4 % | 9.2 % | 29.2 % | 1.6 % | 8.6 % | compresor_con_motor |
| M-3 | 58.6 % | 7.8 % | 10.7 % | 13.0 % | 9.8 % | compresor_con_motor |
| M-4 | 57.2 % | 7.6 % | 10.5 % | 15.1 % | 9.6 % | compresor_con_motor |
| M-5 | 33.8 % | 33.7 % | 21.5 % | 5.7 % | 5.4 % | compresor_con_motor |

### Totales

| Modo | Exergía destruida total | Ventilador (fracción del total) | η_II | Cierre exergético |
|---|---|---|---|---|
| M-1 | 2439 W | 32.0 % | 0.256 | -0.01 % |
| M-2 | 2631 W | 29.6 % | 0.259 | -0.01 % |
| M-3 | 2330 W | 33.5 % | 0.256 | +0.50 % |
| M-4 | 2368 W | 32.9 % | 0.338 | +0.50 % |
| M-5 | 3945 W | 19.8 % | — | +0.00 % |

### Compresión frente a conversión electromecánica

Separación del compresor con motor en la irreversibilidad propia de la compresión y la pérdida del motor y la transmisión, en W y en fracción de la exergía destruida en el ciclo (sin ventilador). El cálculo ilustrativo del capítulo 4 (§4.11) no incluye motor.

| Modo | Compresión | Motor y transmisión | Mayor de los demás componentes |
|---|---|---|---|
| M-1 | 579 W (34.9 %) | 321 W (19.3 %) | placas_clima |
| M-2 | 606 W (32.8 %) | 344 W (18.6 %) | bateria |
| M-3 | 572 W (36.9 %) | 337 W (21.8 %) | desrecalentador |
| M-4 | 571 W (36.0 %) | 337 W (21.2 %) | desrecalentador |
| M-5 | 663 W (21.0 %) | 406 W (12.8 %) | placas_clima |


## admisibilidad

Nudos válidos que no son admisibles, por causa (un nudo puede incumplir más de una). Solo la zona sin límites del diagrama del compresor es admisible, y la descarga no puede superar 140 °C (decisiones del 29/09/2026); la presión alta, 25 bar manométricos.

| Modo | Válidos | Admisibles | Fuera de la zona sin límites | Descarga > 140 °C | Presión alta | Descarga máxima | p_k máxima |
|---|---|---|---|---|---|---|---|
| M-1 | 131 | 105 | 0 | 3 | 0 | 143.5 °C | 19.8 bar |
| M-2 | 135 | 128 | 1 | 7 | 0 | 148.2 °C | 21.6 bar |
| M-3 | 135 | 27 | 70 | 75 | 0 | 248.0 °C | 20.1 bar |
| M-4 | 134 | 60 | 69 | 74 | 0 | 248.0 °C | 20.1 bar |
| M-5 | 54 | 24 | 27 | 21 | 0 | 207.7 °C | 21.2 bar |

### Dominio de validez del compresor (capítulo 10): su envolvente

Con los polinomios de UNE-EN 12900 (15/10/2026) el dominio del compresor es la zona del diagrama que cubren los datos del fabricante; un nudo admisible está siempre dentro (la última columna debe ser 0).

| Modo | Dentro del dominio | Fuera del dominio | Admisibles (dentro) | Admisibles fuera del dominio |
|---|---|---|---|---|
| M-1 | 131 | 0 | 105 | 0 |
| M-2 | 135 | 0 | 128 | 0 |
| M-3 | 86 | 49 | 27 | 0 |
| M-4 | 87 | 47 | 60 | 0 |
| M-5 | 36 | 18 | 24 | 0 |

### Recalentamiento 5 K y subenfriamiento 2 K

| Modo | Aire | Agua | Zona del diagrama | Descarga | Indicador | Admisible |
|---|---|---|---|---|---|---|
| M-1 | 20 °C | 10 °C | sin_limites | 87.7 °C | 3.70 | sí |
| M-1 | 20 °C | 12 °C | sin_limites | 85.2 °C | 3.88 | sí |
| M-1 | 20 °C | 15 °C | sin_limites | 81.8 °C | 4.17 | sí |
| M-1 | 25 °C | 10 °C | sin_limites | 99.3 °C | 3.32 | sí |
| M-1 | 25 °C | 12 °C | sin_limites | 96.5 °C | 3.49 | sí |
| M-1 | 25 °C | 15 °C | sin_limites | 92.7 °C | 3.74 | sí |
| M-1 | 30 °C | 10 °C | sin_limites | 111.6 °C | 2.98 | sí |
| M-1 | 30 °C | 12 °C | sin_limites | 108.5 °C | 3.13 | sí |
| M-1 | 30 °C | 15 °C | sin_limites | 104.3 °C | 3.35 | sí |
| M-1 | 35 °C | 10 °C | sin_limites | 124.4 °C | 2.69 | sí |
| M-1 | 35 °C | 12 °C | sin_limites | 120.8 °C | 2.82 | sí |
| M-1 | 35 °C | 15 °C | sin_limites | 116.2 °C | 3.02 | sí |
| M-1 | 40 °C | 10 °C | sin_limites | 137.5 °C | 2.43 | no |
| M-1 | 40 °C | 12 °C | sin_limites | 133.6 °C | 2.55 | no |
| M-1 | 40 °C | 15 °C | sin_limites | 128.4 °C | 2.72 | no |
| M-2 | 20 °C | 10 °C | sin_limites | 86.8 °C | 3.84 | sí |
| M-2 | 20 °C | 12 °C | sin_limites | 84.4 °C | 4.04 | sí |
| M-2 | 20 °C | 15 °C | sin_limites | 81.2 °C | 4.35 | sí |
| M-2 | 25 °C | 10 °C | sin_limites | 99.2 °C | 3.42 | sí |
| M-2 | 25 °C | 12 °C | sin_limites | 96.5 °C | 3.59 | sí |
| M-2 | 25 °C | 15 °C | sin_limites | 93.1 °C | 3.84 | sí |
| M-2 | 30 °C | 10 °C | sin_limites | 112.4 °C | 3.04 | sí |
| M-2 | 30 °C | 12 °C | sin_limites | 109.5 °C | 3.18 | sí |
| M-2 | 30 °C | 15 °C | sin_limites | 105.7 °C | 3.40 | sí |
| M-2 | 35 °C | 10 °C | sin_limites | 126.1 °C | 2.71 | sí |
| M-2 | 35 °C | 12 °C | sin_limites | 122.9 °C | 2.83 | sí |
| M-2 | 35 °C | 15 °C | sin_limites | 118.6 °C | 3.02 | sí |
| M-2 | 40 °C | 10 °C | sin_limites | 139.8 °C | 2.44 | sí |
| M-2 | 40 °C | 12 °C | sin_limites | 136.2 °C | 2.55 | sí |
| M-2 | 40 °C | 15 °C | sin_limites | 131.4 °C | 2.71 | sí |
| M-3 | -10 °C | 30 °C | fuera | 169.7 °C | 1.71 | no |
| M-3 | -10 °C | 35 °C | fuera | 189.1 °C | 1.52 | no |
| M-3 | -10 °C | 40 °C | fuera | 210.0 °C | 1.31 | no |
| M-3 | -7 °C | 30 °C | refrigeracion_suplementaria | 156.5 °C | 1.90 | no |
| M-3 | -7 °C | 35 °C | fuera | 174.0 °C | 1.70 | no |
| M-3 | -7 °C | 40 °C | fuera | 192.9 °C | 1.47 | no |
| M-3 | 2 °C | 30 °C | sin_limites | 127.1 °C | 2.54 | sí |
| M-3 | 2 °C | 35 °C | sin_limites | 140.9 °C | 2.28 | no |
| M-3 | 2 °C | 40 °C | refrigeracion_suplementaria | 155.8 °C | 1.99 | no |
| M-3 | 7 °C | 30 °C | sin_limites | 116.0 °C | 2.92 | sí |
| M-3 | 7 °C | 35 °C | sin_limites | 128.2 °C | 2.62 | no |
| M-3 | 7 °C | 40 °C | sin_limites | 141.6 °C | 2.30 | no |
| M-3 | 12 °C | 30 °C | sin_limites | 107.3 °C | 3.33 | sí |
| M-3 | 12 °C | 35 °C | sin_limites | 118.4 °C | 2.98 | no |
| M-3 | 12 °C | 40 °C | sin_limites | 130.5 °C | 2.62 | no |
| M-4 | -10 °C | 30 °C | fuera | 167.7 °C | 2.24 | no |
| M-4 | -10 °C | 35 °C | fuera | 188.5 °C | 2.08 | no |
| M-4 | -10 °C | 40 °C | fuera | 210.3 °C | 1.97 | no |
| M-4 | -7 °C | 30 °C | refrigeracion_suplementaria | 154.5 °C | 2.45 | no |
| M-4 | -7 °C | 35 °C | fuera | 173.4 °C | 2.27 | no |
| M-4 | -7 °C | 40 °C | fuera | 193.2 °C | 2.14 | no |
| M-4 | 2 °C | 30 °C | sin_limites | 124.7 °C | 3.11 | sí |
| M-4 | 2 °C | 35 °C | sin_limites | 140.0 °C | 2.87 | no |
| M-4 | 2 °C | 40 °C | refrigeracion_suplementaria | 155.8 °C | 2.67 | no |
| M-4 | 7 °C | 30 °C | sin_limites | 113.4 °C | 3.51 | sí |
| M-4 | 7 °C | 35 °C | sin_limites | 127.3 °C | 3.22 | sí |
| M-4 | 7 °C | 40 °C | sin_limites | 141.5 °C | 2.98 | no |
| M-4 | 12 °C | 30 °C | sin_limites | 104.4 °C | 3.96 | sí |
| M-4 | 12 °C | 35 °C | sin_limites | 117.3 °C | 3.61 | sí |
| M-4 | 12 °C | 40 °C | sin_limites | 130.3 °C | 3.32 | sí |
| M-5 | -7 °C | — | fuera | 187.3 °C | 2.17 | no |
| M-5 | 2 °C | — | refrigeracion_suplementaria | 151.3 °C | 2.72 | no |
| M-5 | 7 °C | — | sin_limites | 136.7 °C | 3.06 | sí |
| M-5 | 12 °C | — | sin_limites | 124.7 °C | 3.44 | sí |
| M-5 | 20 °C | — | sin_limites | 115.5 °C | 3.83 | sí |
| M-5 | 35 °C | — | fuera | 99.9 °C | 4.97 | no |


## figuras

Figuras escritas en `docs/figuras` (png y pdf): fig_11_1_indicadores, fig_11_2_margen_H3, fig_11_3_carga_RS5. Recalentamiento 5 K; relleno = admisible, hueco = no admisible.
