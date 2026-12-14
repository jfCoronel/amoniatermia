# -*- coding: utf-8 -*-
# Script de F. J. Gonzalez Gallero (envio del 03/12/2026), sin cambios. Apartado 6.3 del articulo.
# Uso: desde un directorio de salida, uv run --project <repo> python caso_palm2008.py
"""Compresor Bock F2 del articulo (polinomios EN 12900 del fabricante) frente a los ensayos de
Palm (2008, IEA HPC Newsletter 26(4), figs. 14-16; preprototipo SHERHPA con el mismo Bock F2):
tc = 48 C, recalentamiento 5 K, subenfriamiento 3 K, aceite PAG miscible. Velocidad no publicada.
Puntos leidos de las figuras (+-0.03 en COP, +-0.3 K en descarga, +-0.1 kW en potencias)."""
import json
import numpy as np
import CoolProp.CoolProp as CP
from amoniatermia import data as D

K = 273.15
# t0, Q1/Ek (fig 14) ; t0, T_dis (fig 16) ; t0, Qcond, Qdes (fig 15)
fig14 = [(-6.5, 4.06), (-5.1, 4.23), (-4.85, 4.27), (-4.65, 4.22), (-4.2, 4.27), (-3.0, 4.42),
         (-2.3, 4.38), (-1.35, 4.45), (0.8, 4.66), (1.4, 4.62), (1.8, 4.69)]
fig16 = [(-6.55, 157.4), (-6.5, 156.9), (-5.0, 150.7), (-4.9, 149.5), (-4.7, 149.6), (-4.6, 152.8),
         (-4.55, 152.1), (-4.25, 150.2), (-2.9, 146.0), (-2.3, 149.2), (-2.25, 148.8), (-1.3, 144.6),
         (0.8, 140.4), (1.4, 141.5), (1.8, 141.7)]
fig15 = [(-6.5, 5.6, 1.42), (-5.0, 6.1, 1.42), (-4.2, 6.05, 1.5), (-3.0, 6.6, 1.5), (-2.3, 6.65, 1.45),
         (-1.3, 6.55, 1.6), (0.8, 7.65, 1.6), (1.4, 7.6, 1.6), (1.8, 7.65, 1.55)]
TC, SH, SC = 48.0, 5.0, 3.0
NH3 = "Ammonia"
out = {}
for rpm in (960, 1160, 1450):
    try:
        c = D.compressor_en12900(rpm=rpm)
    except Exception as e:
        out[rpm] = str(e); continue
    rows = []
    for t0 in np.arange(-7.0, 2.51, 0.5):
        P0 = CP.PropsSI("P", "T", t0 + K, "Q", 1, NH3); Pk = CP.PropsSI("P", "T", TC + K, "Q", 0, NH3)
        r = c.solve(P0, t0 + K + SH, Pk)
        h1 = CP.PropsSI("H", "P", P0, "T", t0 + K + SH, NH3)
        h5 = CP.PropsSI("H", "P", Pk, "T", TC - SC + K, NH3)
        q1 = r.m_dot * (r.h_dis - h5); ek = r.m_dot * (r.h_dis - h1)   # Ek como en Palm: m (h2 - h1)
        hdes = CP.PropsSI("H", "P", Pk, "Q", 1, NH3)
        rows.append(dict(t0=float(t0), Tdis=r.T_dis - K, Q1_Ek=q1 / ek, Q1=q1 / 1e3,
                         Qdes=r.m_dot * (r.h_dis - hdes) / 1e3, eta_is=r.eta_is, eta_v=r.eta_v))
    out[rpm] = rows

def at(rows, t0, k):
    ts = [r["t0"] for r in rows]; return float(np.interp(t0, ts, [r[k] for r in rows]))

res = {}
for rpm, rows in out.items():
    if isinstance(rows, str):
        res[rpm] = rows; continue
    dT = [at(rows, t, "Tdis") - y for t, y in fig16]
    dC = [at(rows, t, "Q1_Ek") / y - 1 for t, y in fig14]
    dQ = [at(rows, t, "Q1") / (a + b) - 1 for t, a, b in fig15]
    dD = [at(rows, t, "Qdes") / (at(rows, t, "Q1")) - b / (a + b) for t, a, b in fig15]
    res[rpm] = dict(Tdis_bias_K=float(np.mean(dT)), Tdis_maxabs_K=float(np.max(np.abs(dT))),
                    Q1Ek_bias=float(np.mean(dC)), Q1Ek_maxabs=float(np.max(np.abs(dC))),
                    Q1_bias=float(np.mean(dQ)), frac_des_bias=float(np.mean(dD)),
                    ejemplo_t0_m5=dict(Tdis=at(rows, -5, "Tdis"), Q1_Ek=at(rows, -5, "Q1_Ek"), Q1=at(rows, -5, "Q1"),
                                       eta_is=at(rows, -5, "eta_is")))
print(json.dumps(res, indent=1))
json.dump(dict(resumen=res, curvas=out), open("resultados_palm2008.json", "w"), indent=1, default=float)
