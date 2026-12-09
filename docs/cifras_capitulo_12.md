# Cifras del capítulo 12

Generado por `notebooks/07_cifras_capitulo_12.py`. **No editar a mano**: se vuelve a ejecutar cuando el modelo cambia.

- Revisión del código: `167295e4181f2e7a47cbedf102fd1dec5615fe26-dirty`
- CoolProp 8.0.0
- Generado: 2026-12-04 16:21
- Secciones: climas, frio, calor, variante, acs, desescarche, sin_envolvente, figuras

> **Aviso**: árbol de trabajo con cambios sin confirmar; estas cifras no son reproducibles tal cual (§6.12).

## climas

Horas por intervalo de 1 K. Los climas de la norma, de las tablas B.1 y D.1 (la refrigeración solo tiene clima medio); las ciudades, de todas las horas del clima de referencia CTE de su zona, por debajo de 15.5 °C en calefacción y desde 16.5 °C en refrigeración. Tdesignh de las ciudades: percentil 99.6 % (decisión 8); Tbiv máxima, la del clima medio. La norma no fija TOL para las ciudades.

| Clima | Fuente | Tdesignh | Tbiv máxima | TOL exigida | Horas de calefacción | Horas de refrigeración |
|---|---|---|---|---|---|---|
| medio | UNE-EN 14825:2024, tablas B.1 y D.1, §6.3 | -10 °C | 2 °C | ≤ -7 °C | 4910 | 2602 |
| calido | UNE-EN 14825:2024, tablas B.1 y D.1, §6.3 | 2 °C | 7 °C | ≤ 2 °C | 3590 | — |
| frio | UNE-EN 14825:2024, tablas B.1 y D.1, §6.3 | -22 °C | -7 °C | ≤ -15 °C | 6446 | — |
| Sevilla | CTE DB-HE, clima de referencia B4 (zonaB4.met) | 3 °C | 3 °C | — | 3785 | 4503 |
| Madrid | CTE DB-HE, clima de referencia D3 (zonaD3.met) | -3 °C | 2 °C | — | 5347 | 3105 |
| Burgos | CTE DB-HE, clima de referencia E1 (zonaE1.met) | -4 °C | 2 °C | — | 6380 | 2027 |


## frio

Velocidad variable (decisión P4 del 15/10/2026): A a la velocidad máxima; B, C y D a la velocidad cuya capacidad iguala la carga parcial de la norma, o a la mínima (960 rpm) con marcha/paro si aun así la supera. Caudal fijo del ensayo A (12/7 °C): 0.5078 kg/s. Pdesignc = potencia en A, 10664 W. Cd = 0.9; sin auxiliares (cota superior); η_s,c = SEER/2.5 − 3 %. Ventilador a caudal y consumo constantes (decisión V3).

| Condición | Aire | Agua entrada / salida | Potencia frigorífica | EER | Velocidad | Régimen | Descarga | Zona | Admisible |
|---|---|---|---|---|---|---|---|---|---|
| A | 35 °C | 12.00 / 6.99 °C | 10664 W | 2.868 | 1450 rpm | plena | 122.0 °C | sin_limites | sí |
| B | 30 °C | 10.71 / 7.00 °C | 7907 W | 3.258 | 960 rpm | minima | 96.8 °C | sin_limites | sí |
| C | 25 °C | 10.89 / 7.00 °C | 8279 W | 3.679 | 960 rpm | minima | 84.2 °C | sin_limites | sí |
| D | 20 °C | 11.06 / 7.00 °C | 8643 W | 4.137 | 960 rpm | minima | 72.8 °C | sin_limites | sí |

| Clima | SEER | η_s,c | Demanda anual | SEER a velocidad fija (marcha/paro a 1450 rpm) |
|---|---|---|---|---|
| medio | 3.254 | 127.2 % | 10172 kWh | 3.037 |
| Sevilla | 3.200 | 125.0 % | 18715 kWh | 3.006 |
| Madrid | 3.230 | 126.2 % | 12977 kWh | 3.029 |
| Burgos | 3.204 | 125.2 % | 5989 kWh | 2.935 |


## calor

Velocidad variable (decisión P4 del 15/10/2026): TOL real, Tbiv y Pdesignh con los puntos a la velocidad máxima; en cada punto de la norma por encima de la TOL, el equipo a la velocidad cuya capacidad iguala la carga parcial, o a la mínima (960 rpm) con marcha/paro si aun así la supera. Motor y transmisión con rendimiento constante y ventilador a caudal y consumo constantes (decisiones V2 y V3). TOL real: la temperatura entera más baja desde la que todos los puntos son admisibles (solo la zona sin límites del diagrama y descarga ≤ 140 °C). Por debajo, apoyo eléctrico con COP 1. Pdesignh con Tbiv = TOL real, como declara el mercado (decisión 7 corregida el 02/10/2026); la Tbiv máxima de la norma, como sensibilidad. Cd = 0.9; sin desescarche ni auxiliares: cota superior. η_s,h = SCOP/2.5 − 3 %. Caudales fijos del ensayo nominal A7/6: 35 °C 0.5355 kg/s, 45 °C 0.5187 kg/s, 55 °C 0.3192 kg/s.

| Aplicación | Clima | TOL real | TOL de la norma | Tbiv | Pdesignh | SCOP | η_s,h | Calor del apoyo | SCOP con Tbiv máxima (velocidad máxima) | SCOP a velocidad fija |
|---|---|---|---|---|---|---|---|---|---|---|
| 35 °C | medio | -4 °C | no | -4 °C | 9.83 kW | 2.725 | 106 % | 7.0 % | 2.516 (Tbiv 2 °C) | 2.704 |
| 35 °C | calido | 2 °C | sí | 2 °C | 9.41 kW | 3.560 | 139 % | 0.0 % | 3.513 (Tbiv 7 °C) | 3.426 |
| 35 °C | frio | -6 °C | no | -6 °C | 12.26 kW | 2.201 | 85 % | 18.7 % | 2.199 (Tbiv -6 °C) | 2.199 |
| 35 °C | Sevilla | 3 °C | — | 3 °C | 9.75 kW | 3.606 | 141 % | 1.7 % | 3.500 (Tbiv 3 °C) | 3.500 |
| 35 °C | Madrid | -2 °C | — | -2 °C | 8.58 kW | 3.156 | 123 % | 2.2 % | 3.158 (Tbiv 2 °C) | 3.100 |
| 35 °C | Burgos | -2 °C | — | -2 °C | 9.06 kW | 2.944 | 115 % | 4.7 % | 2.827 (Tbiv 2 °C) | 2.916 |
| 45 °C | medio | 1 °C | no | 1 °C | 15.54 kW | 1.881 | 72 % | 31.7 % | 1.867 (Tbiv 2 °C) | 1.873 |
| 45 °C | calido | 5 °C | no | 5 °C | 12.99 kW | 2.997 | 117 % | 5.8 % | 2.930 (Tbiv 7 °C) | 2.930 |
| 45 °C | frio | -2 °C | no | -2 °C | 17.05 kW | 1.682 | 64 % | 39.2 % | 1.682 (Tbiv -2 °C) | 1.682 |
| 45 °C | Sevilla | 5 °C | — | 5 °C | 12.16 kW | 3.054 | 119 % | 7.4 % | 2.987 (Tbiv 5 °C) | 2.987 |
| 45 °C | Madrid | 1 °C | — | 1 °C | 11.31 kW | 2.576 | 100 % | 11.3 % | 2.557 (Tbiv 2 °C) | 2.541 |
| 45 °C | Burgos | 1 °C | — | 1 °C | 11.92 kW | 2.208 | 85 % | 20.1 % | 2.187 (Tbiv 2 °C) | 2.189 |
| 55 °C | medio | 3 °C | no | 3 °C | 19.10 kW | 1.561 | 59 % | 47.9 % | 1.559 (Tbiv 3 °C) | 1.559 |
| 55 °C | calido | 8 °C | no | 8 °C | 19.84 kW | 2.116 | 82 % | 26.7 % | 2.098 (Tbiv 8 °C) | 2.098 |
| 55 °C | frio | 1 °C | no | 1 °C | 22.78 kW | 1.336 | 50 % | 63.3 % | 1.335 (Tbiv 1 °C) | 1.335 |
| 55 °C | Sevilla | 6 °C | — | 6 °C | 13.84 kW | 2.812 | 109 % | 11.3 % | 2.765 (Tbiv 6 °C) | 2.765 |
| 55 °C | Madrid | 3 °C | — | 3 °C | 13.96 kW | 2.107 | 81 % | 24.1 % | 2.095 (Tbiv 3 °C) | 2.095 |
| 55 °C | Burgos | 3 °C | — | 3 °C | 14.70 kW | 1.736 | 66 % | 38.6 % | 1.730 (Tbiv 3 °C) | 1.730 |

### Puntos del clima medio a 35 °C

| Aire | Agua entrada / salida | Carga | Potencia | COP | Velocidad | Régimen | Descarga | Zona | Admisible |
|---|---|---|---|---|---|---|---|---|---|
| -4 °C | 29.29 / 32.67 °C | 7558 W | 7558 W | 2.713 | 1450 rpm | plena | 139.1 °C | sin_limites | sí |
| 2 °C | 26.96 / 30.00 °C | 5291 W | 6807 W | 3.171 | 960 rpm | minima | 103.5 °C | sin_limites | sí |
| 7 °C | 23.31 / 27.00 °C | 3401 W | 8265 W | 3.923 | 960 rpm | minima | 83.5 °C | sin_limites | sí |
| 12 °C | 19.58 / 24.00 °C | 1512 W | 9907 W | 4.879 | 960 rpm | minima | 67.7 °C | sin_limites | sí |

### Puntos del clima medio a 55 °C

| Aire | Agua entrada / salida | Carga | Potencia | COP | Velocidad | Régimen | Descarga | Zona | Admisible |
|---|---|---|---|---|---|---|---|---|---|
| 3 °C | 33.64 / 40.80 °C | 9552 W | 9552 W | 2.934 | 1450 rpm | plena | 137.5 °C | sin_limites | sí |
| 7 °C | 30.03 / 36.00 °C | 6613 W | 7963 W | 3.373 | 960 rpm | minima | 104.9 °C | sin_limites | sí |
| 12 °C | 22.73 / 30.00 °C | 2939 W | 9706 W | 4.419 | 960 rpm | minima | 78.9 °C | sin_limites | sí |


## variante

Sensibilidad (decisión 6): la misma máquina con tapa de cilindro refrigerada, en que la zona de refrigeración suplementaria del diagrama también es admisible; se mantiene el límite de 140 °C.

| Aplicación | Clima | TOL real | TOL de la norma | Tbiv | Pdesignh | SCOP | η_s,h | Calor del apoyo | SCOP con Tbiv máxima (velocidad máxima) | SCOP a velocidad fija |
|---|---|---|---|---|---|---|---|---|---|---|
| 35 °C | medio | -4 °C | no | -4 °C | 9.83 kW | 2.725 | 106 % | 7.0 % | 2.516 (Tbiv 2 °C) | 2.704 |
| 35 °C | calido | 2 °C | sí | 2 °C | 9.41 kW | 3.560 | 139 % | 0.0 % | 3.513 (Tbiv 7 °C) | 3.426 |
| 35 °C | frio | -6 °C | no | -6 °C | 12.26 kW | 2.201 | 85 % | 18.7 % | 2.199 (Tbiv -6 °C) | 2.199 |
| 35 °C | Sevilla | 3 °C | — | 3 °C | 9.75 kW | 3.606 | 141 % | 1.7 % | 3.500 (Tbiv 3 °C) | 3.500 |
| 35 °C | Madrid | -2 °C | — | -2 °C | 8.58 kW | 3.156 | 123 % | 2.2 % | 3.158 (Tbiv 2 °C) | 3.100 |
| 35 °C | Burgos | -2 °C | — | -2 °C | 9.06 kW | 2.944 | 115 % | 4.7 % | 2.827 (Tbiv 2 °C) | 2.916 |
| 45 °C | medio | 1 °C | no | 1 °C | 15.54 kW | 1.881 | 72 % | 31.7 % | 1.867 (Tbiv 2 °C) | 1.873 |
| 45 °C | calido | 5 °C | no | 5 °C | 12.99 kW | 2.997 | 117 % | 5.8 % | 2.930 (Tbiv 7 °C) | 2.930 |
| 45 °C | frio | -2 °C | no | -2 °C | 17.05 kW | 1.682 | 64 % | 39.2 % | 1.682 (Tbiv -2 °C) | 1.682 |
| 45 °C | Sevilla | 5 °C | — | 5 °C | 12.16 kW | 3.054 | 119 % | 7.4 % | 2.987 (Tbiv 5 °C) | 2.987 |
| 45 °C | Madrid | 1 °C | — | 1 °C | 11.31 kW | 2.576 | 100 % | 11.3 % | 2.557 (Tbiv 2 °C) | 2.541 |
| 45 °C | Burgos | 1 °C | — | 1 °C | 11.92 kW | 2.208 | 85 % | 20.1 % | 2.187 (Tbiv 2 °C) | 2.189 |
| 55 °C | medio | 3 °C | no | 3 °C | 19.10 kW | 1.561 | 59 % | 47.9 % | 1.559 (Tbiv 3 °C) | 1.559 |
| 55 °C | calido | 8 °C | no | 8 °C | 19.84 kW | 2.116 | 82 % | 26.7 % | 2.098 (Tbiv 8 °C) | 2.098 |
| 55 °C | frio | 1 °C | no | 1 °C | 22.78 kW | 1.336 | 50 % | 63.3 % | 1.335 (Tbiv 1 °C) | 1.335 |
| 55 °C | Sevilla | 6 °C | — | 6 °C | 13.84 kW | 2.812 | 109 % | 11.3 % | 2.765 (Tbiv 6 °C) | 2.765 |
| 55 °C | Madrid | 3 °C | — | 3 °C | 13.96 kW | 2.107 | 81 % | 24.1 % | 2.095 (Tbiv 3 °C) | 2.095 |
| 55 °C | Burgos | 3 °C | — | 3 °C | 14.70 kW | 1.736 | 66 % | 38.6 % | 1.730 (Tbiv 3 °C) | 1.730 |


## acs

Perfil L (Qref = 11.655 kWh/día, UNE-EN 16147), demanda repartida por igual en las 8760 h. La recuperación de M-3 (calefacción a 45 °C) y de M-1 (frío) aporta su potencia de ACS por la fracción de tiempo en marcha, con el tope de la demanda de cada hora; el resto lo produce M-5 a 45 °C sin apoyo eléctrico (RS-15). La recuperación se resuelve en los puntos de carga parcial, a la velocidad de cada uno (decisión V5), e interpola entre ellos como la norma con el COP; M-5, de los mapas del capítulo 11 (recalentamiento 5 K, subenfriamiento 2 K). La electricidad de la recuperación es el incremento de M-1/M-3 sobre M-2/M-4 en el mismo punto, negativo en frío porque el desrecalentador baja la condensación. Lectura estacionaria de orden de magnitud: no es un η_wh declarable.

| Clima | Demanda | Recuperada | Por M-5 | COP medio de M-5 | Electricidad de la recuperación | Electricidad del ACS | SPF del ACS | Puntos de recuperación no válidos (excluidos) |
|---|---|---|---|---|---|---|---|---|
| medio | 4254 kWh | 58.0 % | 1788 kWh | 3.47 | -4 kWh | 512 kWh | 8.31 | frio 20 °C |
| calido | 4254 kWh | 30.1 % | 2972 kWh | 3.52 | +43 kWh | 886 kWh | 4.80 | — |
| frio | 4254 kWh | 24.7 % | 3204 kWh | 3.48 | +38 kWh | 959 kWh | 4.43 | — |
| Sevilla | 4254 kWh | 61.4 % | 1642 kWh | 3.50 | -30 kWh | 440 kWh | 9.68 | frio 20 °C |
| Madrid | 4254 kWh | 64.6 % | 1508 kWh | 3.43 | -4 kWh | 436 kWh | 9.76 | frio 20 °C |
| Burgos | 4254 kWh | 58.1 % | 1782 kWh | 3.43 | +31 kWh | 550 kWh | 7.74 | frio 20 °C |


## desescarche

COP de los intervalos con aire ≤ 5 °C multiplicado por 0.9: pérdida de un ciclo de escarcha y desescarche frente al régimen seco, 7.25 a 9.85 % según la impulsión (Wang et al., Building and Environment, 2024, doi:10.1016/j.buildenv.2024.112258). La potencia no se penaliza.

| Aplicación | Clima | SCOP sin desescarche | SCOP con desescarche | Cambio |
|---|---|---|---|---|
| 35 °C | medio | 2.725 | 2.563 | -6.0 % |
| 35 °C | calido | 3.560 | 3.520 | -1.1 % |
| 35 °C | frio | 2.201 | 2.085 | -5.3 % |
| 35 °C | Sevilla | 3.606 | 3.566 | -1.1 % |
| 35 °C | Madrid | 3.156 | 2.994 | -5.1 % |
| 35 °C | Burgos | 2.944 | 2.777 | -5.7 % |
| 45 °C | medio | 1.881 | 1.832 | -2.6 % |
| 45 °C | calido | 2.997 | 2.985 | -0.4 % |
| 45 °C | frio | 1.682 | 1.632 | -3.0 % |
| 45 °C | Sevilla | 3.054 | 3.041 | -0.4 % |
| 45 °C | Madrid | 2.576 | 2.483 | -3.6 % |
| 45 °C | Burgos | 2.208 | 2.135 | -3.3 % |
| 55 °C | medio | 1.561 | 1.541 | -1.3 % |
| 55 °C | calido | 2.116 | 2.116 | +0.0 % |
| 55 °C | frio | 1.336 | 1.321 | -1.2 % |
| 55 °C | Sevilla | 2.812 | 2.812 | +0.0 % |
| 55 °C | Madrid | 2.107 | 2.064 | -2.1 % |
| 55 °C | Burgos | 1.736 | 1.710 | -1.5 % |


## sin_envolvente

Escenario del autor (20/10/2026): un compresor que, fuera de la envolvente del fabricante, sigue la tendencia de sus datos. Todo punto válido es admisible —sin diagrama de aplicación ni límite de 140 °C— y los polinomios de UNE-EN 12900 extrapolan. Misma carga de diseño que el caso base (la misma vivienda) y velocidad variable; la columna de velocidad fija es la que entra en H5 (cap. 13). Los puntos fuera de la envolvente son los de la velocidad máxima fuera de la zona sin límites o por encima de 140 °C, con la mayor descarga entre ellos.

| Aplicación | Clima | TOL base / sin envolvente | Pdesignh | SCOP base | SCOP sin envolvente | Diferencia | η_s,h | Calor del apoyo (base / sin env.) | SCOP a velocidad fija | Puntos fuera (descarga máx.) |
|---|---|---|---|---|---|---|---|---|---|---|
| 35 °C | medio | -4 / -10 °C | 9.83 kW | 2.725 | 2.944 | +8.0 % | 115 % | 7.0 / 2.3 % | 2.980 | 2 (176 °C) |
| 35 °C | calido | 2 / 2 °C | 9.41 kW | 3.560 | 3.560 | +0.0 % | 139 % | 0.0 / 0.0 % | 3.426 | 0 (nan °C) |
| 35 °C | frio | -6 / -22 °C | 12.26 kW | 2.201 | 2.571 | +16.8 % | 100 % | 18.7 / 6.9 % | 2.577 | 2 (274 °C) |
| 35 °C | Sevilla | 3 / 3 °C | 9.75 kW | 3.606 | 3.606 | +0.0 % | 141 % | 1.7 / 1.7 % | 3.500 | 0 (nan °C) |
| 35 °C | Madrid | -2 / -3 °C | 8.58 kW | 3.156 | 3.215 | +1.9 % | 126 % | 2.2 / 1.2 % | 3.177 | 1 (143 °C) |
| 35 °C | Burgos | -2 / -4 °C | 9.06 kW | 2.944 | 3.087 | +4.9 % | 120 % | 4.7 / 2.1 % | 3.138 | 1 (147 °C) |
| 45 °C | medio | 1 / -10 °C | 15.54 kW | 1.881 | 2.457 | +30.6 % | 95 % | 31.7 / 11.2 % | 2.535 | 2 (209 °C) |
| 45 °C | calido | 5 / 2 °C | 12.99 kW | 2.997 | 3.181 | +6.1 % | 124 % | 5.8 / 2.8 % | 3.238 | 1 (157 °C) |
| 45 °C | frio | -2 / -22 °C | 17.05 kW | 1.682 | 2.057 | +22.3 % | 79 % | 39.2 / 19.5 % | 2.224 | 2 (337 °C) |
| 45 °C | Sevilla | 5 / 3 °C | 12.16 kW | 3.054 | 3.266 | +7.0 % | 128 % | 7.4 / 4.0 % | 3.301 | 1 (153 °C) |
| 45 °C | Madrid | 1 / -3 °C | 11.31 kW | 2.576 | 2.926 | +13.6 % | 114 % | 11.3 / 3.7 % | 2.932 | 1 (179 °C) |
| 45 °C | Burgos | 1 / -4 °C | 11.92 kW | 2.208 | 2.721 | +23.2 % | 106 % | 20.1 / 6.1 % | 2.771 | 1 (184 °C) |
| 55 °C | medio | 3 / -10 °C | 19.10 kW | 1.561 | 2.217 | +42.0 % | 86 % | 47.9 / 16.8 % | 2.237 | 3 (262 °C) |
| 55 °C | calido | 8 / 2 °C | 19.84 kW | 2.116 | 2.836 | +34.0 % | 110 % | 26.7 / 8.3 % | 2.849 | 2 (186 °C) |
| 55 °C | frio | 1 / -22 °C | 22.78 kW | 1.336 | 1.876 | +40.4 % | 72 % | 63.3 / 27.1 % | 1.944 | 2 (378 °C) |
| 55 °C | Sevilla | 6 / 3 °C | 13.84 kW | 2.812 | 3.162 | +12.4 % | 123 % | 11.3 / 5.1 % | 3.200 | 1 (182 °C) |
| 55 °C | Madrid | 3 / -3 °C | 13.96 kW | 2.107 | 2.708 | +28.5 % | 105 % | 24.1 / 7.1 % | 2.725 | 2 (212 °C) |
| 55 °C | Burgos | 3 / -4 °C | 14.70 kW | 1.736 | 2.460 | +41.7 % | 95 % | 38.6 / 11.1 % | 2.476 | 2 (218 °C) |


## figuras

Figuras escritas en `docs/figuras`: fig_12_1_potencia_carga, fig_12_2_mercado (png y pdf).
