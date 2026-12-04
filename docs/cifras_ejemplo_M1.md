# Ejemplo resuelto de M-1 y ficha de evaporador

Generado por `notebooks/04_ejemplo_resuelto_M1.py` el 03/12/2026, revisión `d0f7b5fe6987d18655fe5c2aea752ed3741bdd0a-dirty`, CoolProp 8.0.0, HEOS. No editar a mano.

### Estimación inicial (parámetros agrupados, 10 K en aire y 6 K en agua)

| Magnitud | Valor |
|---|---|
| T_evap (12 − 6) | 6.00 °C |
| T_cond (35 + 10) | 45.00 °C |
| A_ef | 0.4313 mm² |
| Caudal de ACS | 59.0 kg/h |
| Incógnitas efectivas | P0, Pk, m_acs |
| Residuos efectivos | R2, R4, R5 |


### Historia del lazo externo (52 evaluaciones, 10 s; ``xtol` termination condition is satisfied.`)

| Eval. | T_evap °C | T_cond °C | ṁ_ACS kg/h | A_ef mm² | R2 | R4 | R5 | máx |R| |
|---|---|---|---|---|---|---|---|---|
| 0 | 6.000 | 45.000 | 59.04 | 0.4290 | -6.22e-01 | 1.15e-02 | -8.51e-05 | 6.2e-01 |
| 1 | 6.056 | 45.075 | 59.04 | 0.4293 | -6.33e-01 | 1.24e-02 | 1.57e-04 | 6.3e-01 |
| 2 | 6.000 | 45.075 | 59.04 | 0.4280 | -6.24e-01 | 1.28e-02 | 1.55e-04 | 6.2e-01 |
| 4 | 2.230 | 43.027 | 54.39 | 0.3709 | 5.27e-03 | -3.61e-03 | 3.09e-05 | 5.3e-03 |
| 8 | 2.453 | 43.212 | 54.81 | 0.3731 | -7.77e-04 | -1.01e-05 | 8.02e-07 | 7.8e-04 |
| 12 | 2.426 | 43.204 | 54.79 | 0.3727 | -4.17e-05 | 3.32e-05 | 7.59e-07 | 4.2e-05 |
| 16 | 2.425 | 43.202 | 54.79 | 0.3727 | -8.48e-07 | -2.95e-06 | 3.59e-08 | 3.0e-06 |
| 20 | 2.425 | 43.202 | 54.79 | 0.3727 | -1.75e-07 | 4.27e-07 | 1.47e-09 | 4.3e-07 |
| 24 | 2.425 | 43.202 | 54.79 | 0.3727 | 8.64e-09 | -4.98e-08 | 1.13e-10 | 5.0e-08 |
| 28 | 2.425 | 43.202 | 54.79 | 0.3727 | -1.66e-09 | 6.29e-09 | -2.23e-11 | 6.3e-09 |
| 32 | 2.425 | 43.202 | 54.79 | 0.3727 | 1.80e-10 | -7.71e-10 | 2.22e-11 | 7.7e-10 |
| 36 | 2.425 | 43.202 | 54.79 | 0.3727 | -1.92e-11 | 8.44e-11 | -9.88e-12 | 8.4e-11 |
| 40 | 2.425 | 43.202 | 54.79 | 0.3727 | -4.17e-12 | 4.53e-12 | -6.85e-12 | 6.8e-12 |
| 51 | 2.425 | 43.202 | 54.79 | 0.3727 | -4.17e-12 | 4.53e-12 | -6.85e-12 | 6.8e-12 |


### Punto resuelto

| Magnitud | Valor |
|---|---|
| T_evap / T_cond | 2.43 / 43.20 °C |
| Caudal de refrigerante | 32.84 kg/h |
| Caudal de ACS | 54.79 kg/h |
| A_ef (forma cerrada) | 0.3727 mm² |
| Recalentamiento / subenfriamiento | 5.000 / 2.000 K |
| Q evaporador (placas 27-30H) | 9866 W |
| Q desrecalentador (ACS) | 2036 W |
| Q batería | 10000 W |
| T descarga | 120.84 °C |
| W eje / W eléctrico compresor | 2399 / 2720 W |
| η_v / η_is | 0.8502 / 0.7224 |
| T pared ficticia | nan °C |
| Q al ambiente (compresor) | 228.9 W |
| Residuos R2 / R4 / R5 | -4.2e-12 / 4.5e-12 / -6.8e-12 |
| Convergido / válido | True / True |


### Componentes

| Componente | Q | Volúmenes resueltos | Recortes | Salida secundario | Δp refrigerante | Balance |
|---|---|---|---|---|---|---|
| Desrecalentador 16-10H | -2036 W | 12 | 0 | 67.00 °C | 5885 Pa | 1.9e-11 |
| Batería CBN-21 | -10000 W | 62 | 2 | 39.16 °C (aire) | nan Pa | 1.2e-14 |
| Evaporador 27-30H | 9866 W | 13 | 1 | 6.77 °C | 431 Pa | 8.3e-11 |


### Diagnóstico por componente

| Magnitud | Valor |
|---|---|
| Batería: fracción de volumen vapor / bifásico / líquido | 0.006 / 0.969 / 0.024 |
| Batería: régimen de condensación | {'estratificado': 1.0} |
| Batería: h_aire, η_aleta, η_superficie, U medio | 113.1 W/(m²K), 0.451, 0.468, 43.7 W/(m²K) |
| Desrecalentador: pared húmeda | 0.250 |
| Desrecalentador: α refrigerante (vapor) | 954–1079 W/(m²K) |
| Evaporador: título de entrada | 0.1478 |
| Evaporador: α refrigerante (bifásico → vapor) | 7399 → 28484 → 241 W/(m²K) |


### Verificaciones independientes

| Verificación | Valor |
|---|---|
| Masa | 0.0e+00 |
| Energía del sistema | 5.7e-12 |
| R3 pared del compresor | 0.0e+00 W |
| Entropía generada (mín.) | 0.461 W/K |
| Entropía por componente | compresor 1.878, desrecalentador 0.502, bateria 0.624, valvula 0.461, placas_clima 0.877 |
| Área efectiva de válvula (resultado) | 0.3727 mm² |
| Salto de saturación por Δp (M8) | desrecalentador 0.128 K, placas_clima 0.025 K |
| ok | True |


### Salidas

| Magnitud | Valor |
|---|---|
| W eléctrico total (compresor + ventilador) | 3500 W |
| EER / COP global | 2.819 / 3.401 |
| η_II / cierre exergético | 0.256 / -0.000 |
| H6: reparto entre componentes del ciclo (sin ventilador) | compresor_con_motor 54.2 %, placas_clima 16.3 %, bateria 11.6 %, desrecalentador 9.3 %, valvula 8.6 % |
| Cuota del ventilador sobre el total destruido | 32.0 % |
| Carga: homogéneo / Zivi / L-M / Rouhani-Axelsson | 245 g / 445 g / 378 g / 471 g |
| Presupuesto RS-5 (único) / peor caso de los componentes | 474 g / 99.3 % |
| Extrapolado | True |


### Marca de extrapolación

- fin/schmidt_annular: base experimental SIN DECLARAR (1 evaluaciones)
- friction/martin_vdi: base experimental SIN DECLARAR (25 evaluaciones)
- plate_boiling/additive_cooper: base experimental SIN DECLARAR (11 evaluaciones)
- singlephase/martin_vdi: base experimental SIN DECLARAR (39 evaluaciones)
- singlephase/tube_dittus_boelter: Re en [4264, 4264] fuera de [1e+04, +inf] (2 evaluaciones)
- tube_condensation/dobson_chato: d_i en [0.0123, 0.0123] fuera de [0.00314, 0.00704] (59 evaluaciones)
- tube_condensation/dobson_chato: x en [0.00185, 1] fuera de [0.1, 0.9] (13 evaluaciones)
- twophase_multiplier/lockhart_martinelli_chisholm: base experimental SIN DECLARAR (11 evaluaciones)


### Batería frente a la ficha de evaporador (ficha: 2999 W, U = 32, aire a 5.9 °C, x_salida = 1/3, seca)

| Ebullición en tubo | Segmentos | Q | Desv. | U W/(m²K) | T aire salida | x salida | Fracción húmeda |
|---|---|---|---|---|---|---|---|
| gungor_winterton | 120 | 3124 W | +4.2 % | 33.6 | 5.83 °C | 0.347 | 0.00 |
| gungor_winterton | 400 | 3137 W | +4.6 % | 33.8 | 5.83 °C | 0.348 | 0.00 |
| gungor_winterton_horizontal | 120 | 2310 W | -23.0 % | 23.2 | 6.14 °C | 0.256 | 0.00 |
| gungor_winterton_horizontal | 400 | 2318 W | -22.7 % | 23.3 | 6.13 °C | 0.257 | 0.00 |
| cooper_solo | 120 | 2130 W | -29.0 % | 21.0 | 6.20 °C | 0.236 | 0.00 |
| cooper_solo | 400 | 2135 W | -28.8 % | 21.1 | 6.20 °C | 0.237 | 0.00 |

