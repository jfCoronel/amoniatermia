# Cifras del capítulo 13

Generado por `notebooks/10_cifras_capitulo_13.py`. **No editar a mano**: se vuelve a ejecutar cuando el modelo cambia.

- Revisión del código: `167295e4181f2e7a47cbedf102fd1dec5615fe26-dirty`
- CoolProp 8.0.0
- Generado: 2026-12-04 15:14
- Secciones: igualacion, diseno, estacional, h5, tewi, lccp, no_validos, sin_envolvente, figuras

> **Aviso**: árbol de trabajo con cambios sin confirmar; estas cifras no son reproducibles tal cual (§6.12).

## igualacion

Cilindrada escalada hasta igualar la potencia frigorífica del R-717 en A35/W12-7 (10664 W, cap. 12), con sustitución declarada sobre el volumen barrido.

| Fluido | Compresor | Factor de cilindrada | Potencia en A35/W12-7 |
|---|---|---|---|
| R-717 | compresor_bock_f2 | 1.0000 | 10664 W |
| R-290 | compresor_r290 | 1.0885 | 10663 W |
| R-32 | compresor_r32 | 0.9493 | 10663 W |


## diseno

Puntos de diseño del capítulo 11 (recalentamiento 5 K, subenfriamiento 2 K). Indicador: EER en M-1 y M-2, COP en M-3 y M-4, COP global en M-5. Carga: sistema, peor caso de la banda.

| Fluido | Modo | Q útil | Q ACS | W eléctrica | Indicador | Tk | Descarga | pk | Carga | Admisible | Residuo |
|---|---|---|---|---|---|---|---|---|---|---|---|
| R-717 | M-1 | 9866 W | 2036 W | 3500 W | 2.819 | 43.2 °C | 120.8 °C | 17.0 bar | 508 g | sí | 6.8e-12 |
| R-717 | M-2 | 10478 W | 0 W | 3697 W | 2.834 | 46.0 °C | 122.9 °C | 18.3 bar | 419 g | sí | 1.1e-10 |
| R-717 | M-3 | 8354 W | 2487 W | 3638 W | 2.296 | 47.4 °C | 141.6 °C | 19.0 bar | 344 g | no: temperatura_descarga | 4.7e-11 |
| R-717 | M-4 | 10841 W | 0 W | 3638 W | 2.980 | 47.4 °C | 141.5 °C | 19.0 bar | 345 g | no: temperatura_descarga | 8.4e-11 |
| R-717 | M-5 | 0 W | 19978 W | 4222 W | 4.732 | 50.6 °C | 102.3 °C | 20.6 bar | 296 g | no: diagrama_aplicacion | 1.4e-10 |
| R-290 | M-1 | 9957 W | 1280 W | 4188 W | 2.378 | 47.9 °C | 70.7 °C | 16.4 bar | 640 g | sí | 5.5e-12 |
| R-290 | M-2 | 10515 W | 0 W | 4370 W | 2.406 | 49.7 °C | 72.2 °C | 17.0 bar | 609 g | sí | 5.1e-11 |
| R-290 | M-3 | 9589 W | 2172 W | 4592 W | 2.088 | 56.7 °C | 83.5 °C | 19.8 bar | 294 g | no válido | 4.0e-05 |
| R-290 | M-4 | 11741 W | 0 W | 4604 W | 2.550 | 56.9 °C | 83.8 °C | 19.9 bar | 292 g | sí | 4.5e-11 |
| R-290 | M-5 | 0 W | 18941 W | 6146 W | 3.082 | 65.8 °C | 86.2 °C | 23.8 bar | 319 g | no válido | 5.8e-06 |
| R-32 | M-1 | 10036 W | 2846 W | 3659 W | 2.743 | 45.0 °C | 97.8 °C | 27.9 bar | 1311 g | sí | 1.6e-10 |
| R-32 | M-2 | 10526 W | 0 W | 3846 W | 2.737 | 47.5 °C | 99.4 °C | 29.7 bar | 1172 g | sí | 1.4e-10 |
| R-32 | M-3 | 8339 W | 3561 W | 4064 W | 2.052 | 51.0 °C | 113.4 °C | 32.2 bar | 641 g | sí | 6.0e-11 |
| R-32 | M-4 | 11906 W | 0 W | 4053 W | 2.938 | 50.9 °C | 113.1 °C | 32.1 bar | 645 g | sí | 4.6e-11 |
| R-32 | M-5 | 0 W | 18621 W | 4351 W | 4.280 | 52.6 °C | 91.1 °C | 33.3 bar | 716 g | no: diagrama_aplicacion | 3.4e-11 |


## estacional

H5 a VELOCIDAD FIJA para los tres fluidos (decisión V4 del 15/10/2026): el compresor de R-32 no admite velocidad variable. La última columna es el R-717 con velocidad variable (cap. 12), resultado propio que no entra en H5. Carga de diseño de calefacción COMÚN: la del R-717 con Tbiv = TOL (cap. 12), en cada clima y aplicación (decisión 2 del 05/10/2026). La TOL de cada fluido es la de su compresor (zona sin límites de su diagrama y presiones máximas; el R-290 y el R-32 no tienen límite de descarga publicado). Refrigeración: Pdesignc = potencia en A de cada fluido, igualada.

| Aplicación | Clima | SCOP R-717 | SCOP R-290 | SCOP R-32 | SCOP R-717, velocidad variable |
|---|---|---|---|---|---|
| 35 °C | medio | 2.704 (TOL -4 °C, apoyo 7 %) | 2.723 (TOL -10 °C, apoyo 0 %) | 3.118 (TOL -10 °C, apoyo 0 %) | 2.725 |
| 35 °C | calido | 3.426 (TOL 2 °C, apoyo 0 %) | 2.806 (TOL 2 °C, apoyo 0 %) | 3.350 (TOL 2 °C, apoyo 0 %) | 3.560 |
| 35 °C | frio | 2.199 (TOL -6 °C, apoyo 19 %) | 2.581 (TOL -22 °C, apoyo 4 %) | 2.843 (TOL -19 °C, apoyo 4 %) | 2.201 |
| 35 °C | Sevilla | 3.500 (TOL 3 °C, apoyo 2 %) | 2.923 (TOL 3 °C, apoyo 2 %) | 3.427 (TOL 3 °C, apoyo 2 %) | 3.606 |
| 35 °C | Madrid | 3.100 (TOL -2 °C, apoyo 2 %) | 2.742 (TOL -3 °C, apoyo 1 %) | 3.200 (TOL -3 °C, apoyo 1 %) | 3.156 |
| 35 °C | Burgos | 2.916 (TOL -2 °C, apoyo 5 %) | 2.785 (TOL -4 °C, apoyo 0 %) | 3.224 (TOL -4 °C, apoyo 0 %) | 2.944 |
| 45 °C | medio | 1.873 (TOL 1 °C, apoyo 32 %) | 2.491 (TOL -10 °C, apoyo 5 %) | 2.735 (TOL -8 °C, apoyo 5 %) | 1.881 |
| 45 °C | calido | 2.930 (TOL 5 °C, apoyo 6 %) | 2.603 (TOL 2 °C, apoyo 0 %) | 3.279 (TOL 2 °C, apoyo 0 %) | 2.997 |
| 45 °C | frio | 1.682 (TOL -2 °C, apoyo 39 %) | 2.395 (TOL -22 °C, apoyo 7 %) | 2.397 (TOL -13 °C, apoyo 11 %) | 1.682 |
| 45 °C | Sevilla | 2.987 (TOL 5 °C, apoyo 7 %) | 2.727 (TOL 3 °C, apoyo 2 %) | 3.291 (TOL 3 °C, apoyo 2 %) | 3.054 |
| 45 °C | Madrid | 2.541 (TOL 1 °C, apoyo 11 %) | 2.635 (TOL -3 °C, apoyo 2 %) | 3.020 (TOL -3 °C, apoyo 1 %) | 2.576 |
| 45 °C | Burgos | 2.189 (TOL 1 °C, apoyo 20 %) | 2.595 (TOL -4 °C, apoyo 2 %) | 2.937 (TOL -4 °C, apoyo 2 %) | 2.208 |
| 55 °C | medio | 1.559 (TOL 3 °C, apoyo 48 %) | 2.234 (TOL -10 °C, apoyo 11 %) | 2.342 (TOL -4 °C, apoyo 14 %) | 1.561 |
| 55 °C | calido | 2.098 (TOL 8 °C, apoyo 27 %) | 1.832 (TOL 2 °C, apoyo 11 %) | 2.912 (TOL 3 °C, apoyo 6 %) | 2.116 |
| 55 °C | frio | 1.335 (TOL 1 °C, apoyo 63 %) | 2.025 (TOL -18 °C, apoyo 18 %) | 2.049 (TOL -8 °C, apoyo 22 %) | 1.336 |
| 55 °C | Sevilla | 2.765 (TOL 6 °C, apoyo 11 %) | 2.643 (TOL 3 °C, apoyo 3 %) | 3.129 (TOL 4 °C, apoyo 4 %) | 2.812 |
| 55 °C | Madrid | 2.095 (TOL 3 °C, apoyo 24 %) | 2.527 (TOL -3 °C, apoyo 4 %) | 2.765 (TOL -1 °C, apoyo 6 %) | 2.107 |
| 55 °C | Burgos | 1.730 (TOL 3 °C, apoyo 39 %) | 2.391 (TOL -4 °C, apoyo 6 %) | 2.472 (TOL -1 °C, apoyo 11 %) | 1.736 |

### SEER

| Clima | R-717 | R-290 | R-32 | R-717, velocidad variable |
|---|---|---|---|---|
| medio | 3.037 | 2.619 | 2.946 | 3.254 |
| Sevilla | 3.006 | 2.587 | 2.915 | 3.200 |
| Madrid | 3.029 | 2.608 | 2.938 | 3.230 |
| Burgos | 2.935 | 2.535 | 2.844 | 3.204 |


## h5

Criterio de H5 (tabla 1.2): SCOP y SEER del R-717 iguales o mayores que los de R-290 y R-32 más un 5 %, sobre la misma arquitectura; la diferencia cuenta si sale de la banda de incertidumbre sobre la diferencia (§6.11). La banda se calcula en los puntos de diseño (M-2: EER; M-4: COP), aplicando cada perturbación a los dos fluidos a la vez. El rendimiento electromecánico solo perturba al R-717 (los herméticos llevan el motor dentro de sus parámetros): no se cancela.

| Comparación | Indicador | Diferencia del R-717 | Cumple +5 % |
|---|---|---|---|
| R-717 frente a R-290 | SCOP 35 °C, clima medio | -0.7 % | no |
| R-717 frente a R-290 | SCOP 45 °C, clima medio | -24.8 % | no |
| R-717 frente a R-290 | SCOP 55 °C, clima medio | -30.2 % | no |
| R-717 frente a R-290 | SEER, clima medio | +16.0 % | sí |
| R-717 frente a R-32 | SCOP 35 °C, clima medio | -13.3 % | no |
| R-717 frente a R-32 | SCOP 45 °C, clima medio | -31.5 % | no |
| R-717 frente a R-32 | SCOP 55 °C, clima medio | -33.4 % | no |
| R-717 frente a R-32 | SEER, clima medio | +3.1 % | no |

### Banda de incertidumbre sobre la diferencia (puntos de diseño)

| Comparación | Modo | Diferencia | Banda RSS | Banda lineal | Grupos |
|---|---|---|---|---|---|
| R-717 frente a R-290 | M-2 | +17.78 % | ± 11.07 % | ± 19.07 % | bateria/tube_boiling 0.00 %, bateria/tube_condensation 8.24 %, placas/plate_boiling 0.38 %, placas/plate_condensation 0.00 %, C1_aire 0.14 %, Phi_placas 0.15 %, phi_md 3.20 %, eta_electromecanico 6.63 %, compresor 0.33 % |
| R-717 frente a R-290 | M-4 | +16.88 % | ± 13.44 % | ± 23.06 % | bateria/tube_boiling 2.14 %, bateria/tube_condensation 0.00 %, placas/plate_boiling 0.00 %, placas/plate_condensation 11.30 %, C1_aire 0.11 %, Phi_placas 2.18 %, eta_electromecanico 6.55 %, compresor 0.78 % |
| R-717 frente a R-32 | M-2 | +3.56 % | ± 7.55 % | ± 12.60 % | bateria/tube_boiling 0.00 %, bateria/tube_condensation 4.46 %, placas/plate_boiling 0.43 %, placas/plate_condensation 0.00 %, C1_aire 0.07 %, Phi_placas 0.03 %, phi_md 1.74 %, eta_electromecanico 5.83 %, compresor 0.04 % |
| R-717 frente a R-32 | M-4 | +1.46 % | ± 6.54 % | ± 11.07 % | bateria/tube_boiling 1.43 %, bateria/tube_condensation 0.00 %, placas/plate_boiling 0.00 %, placas/plate_condensation 2.79 %, C1_aire 0.04 %, Phi_placas 0.37 %, phi_md 0.07 %, eta_electromecanico 5.69 %, compresor 0.67 % |


## tewi

TEWI con el caso base del IIR (fugas 2.5 %/año, 15 % al fin de vida, 15 años; decisión 4) y el GWP del Reglamento (UE) 2024/573 (decisión 3). Consumo: calefacción a 45 °C y refrigeración por el método de la norma (decisión 12). Carga: el peor modo válido de cada fluido, sistema, peor caso de la banda. Factor de emisión: cota inferior y superior de H7 y el dato de REE de 2024.

| Clima | β [kg/kWh] | R-717 | R-290 | R-32 |
|---|---|---|---|---|
| medio | 0.103 | 31.64 t (0.0 % directo) | 25.90 t (0.0 % directo) | 23.93 t (1.9 % directo) |
| medio | 0.150 | 46.08 t (0.0 % directo) | 37.72 t (0.0 % directo) | 34.63 t (1.3 % directo) |
| medio | 0.360 | 110.59 t (0.0 % directo) | 90.53 t (0.0 % directo) | 82.47 t (0.6 % directo) |
| Sevilla | 0.103 | 18.95 t (0.0 % directo) | 21.39 t (0.0 % directo) | 18.85 t (2.5 % directo) |
| Sevilla | 0.150 | 27.59 t (0.0 % directo) | 31.16 t (0.0 % directo) | 27.24 t (1.7 % directo) |
| Sevilla | 0.360 | 66.22 t (0.0 % directo) | 74.78 t (0.0 % directo) | 64.73 t (0.7 % directo) |
| Madrid | 0.103 | 22.49 t (0.0 % directo) | 22.99 t (0.0 % directo) | 20.64 t (2.3 % directo) |
| Madrid | 0.150 | 32.75 t (0.0 % directo) | 33.48 t (0.0 % directo) | 29.85 t (1.6 % directo) |
| Madrid | 0.360 | 78.59 t (0.0 % directo) | 80.35 t (0.0 % directo) | 70.99 t (0.7 % directo) |
| Burgos | 0.103 | 27.89 t (0.0 % directo) | 24.52 t (0.0 % directo) | 22.16 t (2.1 % directo) |
| Burgos | 0.150 | 40.62 t (0.0 % directo) | 35.71 t (0.0 % directo) | 32.06 t (1.4 % directo) |
| Burgos | 0.360 | 97.48 t (0.0 % directo) | 85.71 t (0.0 % directo) | 76.30 t (0.6 % directo) |

### Caso reglamentario RD 552/2019 (clima medio, β = 0.15)

| Fluido | Carga | TEWI |
|---|---|---|
| R-717 | 508 g | 46.08 t |
| R-290 | 640 g | 37.72 t |
| R-32 | 1311 g | 39.37 t |


## lccp

LCCP (IIR, 2016) con los parámetros del TEWI, la fabricación del refrigerante (IIR, tabla 4.4; NH3, IPCC 2006) y la de los materiales (IIR, tabla 4.2; inoxidable, worldstainless), con las masas de `data/ambiental.yaml` (decisión 13).

| Clima | β [kg/kWh] | R-717 | R-290 | R-32 |
|---|---|---|---|---|
| medio | 0.103 | 31.83 t | 26.14 t | 24.10 t |
| medio | 0.150 | 46.27 t | 37.96 t | 34.80 t |
| medio | 0.360 | 110.78 t | 90.77 t | 82.64 t |
| Sevilla | 0.103 | 19.13 t | 21.63 t | 19.02 t |
| Sevilla | 0.150 | 27.78 t | 31.39 t | 27.41 t |
| Sevilla | 0.360 | 66.41 t | 75.01 t | 64.90 t |
| Madrid | 0.103 | 22.67 t | 23.23 t | 20.81 t |
| Madrid | 0.150 | 32.93 t | 33.72 t | 30.02 t |
| Madrid | 0.360 | 78.78 t | 80.58 t | 71.16 t |
| Burgos | 0.103 | 28.08 t | 24.76 t | 22.33 t |
| Burgos | 0.150 | 40.80 t | 35.95 t | 32.23 t |
| Burgos | 0.360 | 97.67 t | 85.95 t | 76.47 t |

### Desglose en el clima medio con β = 0.15 [kg CO₂e]

| Fluido | Directo | Energía | Materiales | Refrigerante | LCCP |
|---|---|---|---|---|---|
| R-717 | 0 | 46081 | 184 | 1.2 | 46266 |
| R-290 | 0 | 37720 | 237 | 0.0 | 37958 |
| R-32 | 465 | 34168 | 157 | 13.0 | 34803 |


## no_validos

Puntos de carga parcial que no convergen tras el reintento por continuación: se excluyen de la interpolación y no se toman por no admisibles.

| Fluido | Aplicación | Clima | Aire |
|---|---|---|---|
| R-290 | 35 °C | calido | 7 °C |
| R-290 | 35 °C | Sevilla | 3 °C |
| R-290 | 45 °C | medio | 7 °C |
| R-290 | 45 °C | calido | 12 °C |
| R-290 | 45 °C | frio | -22 °C, 2 °C |
| R-290 | 45 °C | Sevilla | 7 °C |
| R-290 | 45 °C | Madrid | 7 °C |
| R-290 | 45 °C | Burgos | 7 °C |
| R-290 | 55 °C | medio | 7 °C |
| R-290 | 55 °C | calido | 7 °C, 12 °C |
| R-290 | 55 °C | Sevilla | 7 °C |
| R-290 | 55 °C | Madrid | 7 °C |
| R-290 | 55 °C | Burgos | 7 °C |
| R-32 | 45 °C | calido | 7 °C |
| R-32 | 45 °C | frio | 12 °C |
| R-32 | 55 °C | frio | 12 °C |


## sin_envolvente

Escenario del autor (20/10/2026): un compresor que fuera de la envolvente de su fabricante sigue la tendencia de sus datos. Todo punto válido es admisible —sin diagrama de aplicación ni límite de descarga— y los polinomios de UNE-EN 12900 extrapolan. Misma carga de diseño que el caso base (la del R-717 con su TOL real, la misma vivienda), velocidad fija en los tres fluidos, como H5. El SEER no cambia: todos los puntos de refrigeración ya eran admisibles.

| Aplicación | Clima | SCOP R-717 | SCOP R-290 | SCOP R-32 |
|---|---|---|---|---|
| 35 °C | medio | 2.980 (base 2.704; TOL -10 °C, apoyo 1 %) | 2.723 (base 2.723; TOL -10 °C, apoyo 0 %) | 3.118 (base 3.118; TOL -10 °C, apoyo 0 %) |
| 35 °C | calido | 3.426 (base 3.426; TOL 2 °C, apoyo 0 %) | 2.806 (base 2.806; TOL 2 °C, apoyo 0 %) | 3.350 (base 3.350; TOL 2 °C, apoyo 0 %) |
| 35 °C | frio | 2.577 (base 2.199; TOL -22 °C, apoyo 7 %) | 2.581 (base 2.581; TOL -22 °C, apoyo 4 %) | 2.851 (base 2.843; TOL -22 °C, apoyo 3 %) |
| 35 °C | Sevilla | 3.500 (base 3.500; TOL 3 °C, apoyo 2 %) | 2.923 (base 2.923; TOL 3 °C, apoyo 2 %) | 3.427 (base 3.427; TOL 3 °C, apoyo 2 %) |
| 35 °C | Madrid | 3.177 (base 3.100; TOL -3 °C, apoyo 1 %) | 2.742 (base 2.742; TOL -3 °C, apoyo 1 %) | 3.200 (base 3.200; TOL -3 °C, apoyo 1 %) |
| 35 °C | Burgos | 3.138 (base 2.916; TOL -4 °C, apoyo 1 %) | 2.785 (base 2.785; TOL -4 °C, apoyo 0 %) | 3.224 (base 3.224; TOL -4 °C, apoyo 0 %) |
| 45 °C | medio | 2.535 (base 1.873; TOL -10 °C, apoyo 9 %) | 2.491 (base 2.491; TOL -10 °C, apoyo 5 %) | 2.759 (base 2.735; TOL -10 °C, apoyo 5 %) |
| 45 °C | calido | 3.238 (base 2.930; TOL 2 °C, apoyo 1 %) | 2.603 (base 2.603; TOL 2 °C, apoyo 0 %) | 3.279 (base 3.279; TOL 2 °C, apoyo 0 %) |
| 45 °C | frio | 2.224 (base 1.682; TOL -22 °C, apoyo 14 %) | 2.395 (base 2.395; TOL -22 °C, apoyo 7 %) | 2.447 (base 2.397; TOL -22 °C, apoyo 9 %) |
| 45 °C | Sevilla | 3.301 (base 2.987; TOL 3 °C, apoyo 3 %) | 2.727 (base 2.727; TOL 3 °C, apoyo 2 %) | 3.291 (base 3.291; TOL 3 °C, apoyo 2 %) |
| 45 °C | Madrid | 2.932 (base 2.541; TOL -3 °C, apoyo 3 %) | 2.635 (base 2.635; TOL -3 °C, apoyo 2 %) | 3.020 (base 3.020; TOL -3 °C, apoyo 1 %) |
| 45 °C | Burgos | 2.771 (base 2.189; TOL -4 °C, apoyo 5 %) | 2.595 (base 2.595; TOL -4 °C, apoyo 2 %) | 2.937 (base 2.937; TOL -4 °C, apoyo 2 %) |
| 55 °C | medio | 2.237 (base 1.559; TOL -10 °C, apoyo 16 %) | 2.234 (base 2.234; TOL -10 °C, apoyo 11 %) | 2.441 (base 2.342; TOL -10 °C, apoyo 10 %) |
| 55 °C | calido | 2.849 (base 2.098; TOL 2 °C, apoyo 8 %) | 1.832 (base 1.832; TOL 2 °C, apoyo 11 %) | 2.919 (base 2.912; TOL 2 °C, apoyo 5 %) |
| 55 °C | frio | 1.944 (base 1.335; TOL -22 °C, apoyo 24 %) | 2.031 (base 2.025; TOL -22 °C, apoyo 18 %) | 2.115 (base 2.049; TOL -22 °C, apoyo 18 %) |
| 55 °C | Sevilla | 3.200 (base 2.765; TOL 3 °C, apoyo 4 %) | 2.643 (base 2.643; TOL 3 °C, apoyo 3 %) | 3.218 (base 3.129; TOL 3 °C, apoyo 3 %) |
| 55 °C | Madrid | 2.725 (base 2.095; TOL -3 °C, apoyo 6 %) | 2.527 (base 2.527; TOL -3 °C, apoyo 4 %) | 2.872 (base 2.765; TOL -3 °C, apoyo 3 %) |
| 55 °C | Burgos | 2.476 (base 1.730; TOL -4 °C, apoyo 10 %) | 2.391 (base 2.391; TOL -4 °C, apoyo 6 %) | 2.675 (base 2.472; TOL -4 °C, apoyo 6 %) |

### H5 en el escenario (diferencia del R-717; base y sin envolvente)

| Comparación | Indicador | Base | Sin envolvente | Cumple +5 % |
|---|---|---|---|---|
| R-717 frente a R-290 | SCOP 35 °C, medio | -0.7 % | +9.5 % | sí |
| R-717 frente a R-290 | SCOP 35 °C, Sevilla | +19.7 % | +19.7 % | sí |
| R-717 frente a R-290 | SCOP 35 °C, Madrid | +13.1 % | +15.9 % | sí |
| R-717 frente a R-290 | SCOP 35 °C, Burgos | +4.7 % | +12.7 % | sí |
| R-717 frente a R-290 | SCOP 45 °C, medio | -24.8 % | +1.8 % | no |
| R-717 frente a R-290 | SCOP 45 °C, Sevilla | +9.5 % | +21.0 % | sí |
| R-717 frente a R-290 | SCOP 45 °C, Madrid | -3.6 % | +11.3 % | sí |
| R-717 frente a R-290 | SCOP 45 °C, Burgos | -15.6 % | +6.8 % | sí |
| R-717 frente a R-290 | SCOP 55 °C, medio | -30.2 % | +0.2 % | no |
| R-717 frente a R-290 | SCOP 55 °C, Sevilla | +4.6 % | +21.1 % | sí |
| R-717 frente a R-290 | SCOP 55 °C, Madrid | -17.1 % | +7.8 % | sí |
| R-717 frente a R-290 | SCOP 55 °C, Burgos | -27.6 % | +3.6 % | no |
| R-717 frente a R-32 | SCOP 35 °C, medio | -13.3 % | -4.4 % | no |
| R-717 frente a R-32 | SCOP 35 °C, Sevilla | +2.1 % | +2.1 % | no |
| R-717 frente a R-32 | SCOP 35 °C, Madrid | -3.1 % | -0.7 % | no |
| R-717 frente a R-32 | SCOP 35 °C, Burgos | -9.5 % | -2.6 % | no |
| R-717 frente a R-32 | SCOP 45 °C, medio | -31.5 % | -8.1 % | no |
| R-717 frente a R-32 | SCOP 45 °C, Sevilla | -9.2 % | +0.3 % | no |
| R-717 frente a R-32 | SCOP 45 °C, Madrid | -15.8 % | -2.9 % | no |
| R-717 frente a R-32 | SCOP 45 °C, Burgos | -25.4 % | -5.6 % | no |
| R-717 frente a R-32 | SCOP 55 °C, medio | -33.4 % | -8.4 % | no |
| R-717 frente a R-32 | SCOP 55 °C, Sevilla | -11.6 % | -0.6 % | no |
| R-717 frente a R-32 | SCOP 55 °C, Madrid | -24.2 % | -5.1 % | no |
| R-717 frente a R-32 | SCOP 55 °C, Burgos | -30.0 % | -7.4 % | no |

### Puntos fuera de la envolvente del caso base

| Fluido | Puntos de carga parcial | Fuera de la envolvente | Descarga máxima |
|---|---|---|---|
| R-717 | 72 | 26 | 378 °C |
| R-290 | 72 | 2 | 99 °C |
| R-32 | 72 | 10 | 221 °C |

### TEWI en el escenario (calefacción a 45 °C y refrigeración)

| Clima | β [kg/kWh] | R-717 | R-290 | R-32 |
|---|---|---|---|---|
| medio | 0.15 | 36.02 t | 37.72 t | 34.41 t |
| medio | 0.36 | 86.44 t | 90.53 t | 81.93 t |
| Sevilla | 0.15 | 26.30 t | 31.16 t | 27.24 t |
| Sevilla | 0.36 | 63.12 t | 74.78 t | 64.73 t |
| Madrid | 0.15 | 29.67 t | 33.48 t | 29.85 t |
| Madrid | 0.36 | 71.21 t | 80.35 t | 70.99 t |
| Burgos | 0.15 | 33.05 t | 35.71 t | 32.06 t |
| Burgos | 0.36 | 79.32 t | 85.71 t | 76.30 t |


## figuras

Figuras escritas en `docs/figuras`: fig_13_1_scop_seer, fig_13_2_tewi (png y pdf).
