# -*- coding: utf-8 -*-
# Script de F. J. Gonzalez Gallero (envio del 03/12/2026). 14/12/2026: beta y Phi se leen de
# data/placas_alfanova.yaml (80.05 grados desde la correccion de la friccion de Martin del 03/12/2026).
# Tabla 3 del articulo: casos B1 y B2 sin argumento (sin ensuciamiento: no hay ficha de estas placas).
# Uso: desde un directorio de salida, uv run --project <repo> python caso_kth.py [R_f]
"""Reconstruccion del prototipo de amoniaco del KTH (Monfared y Palm, IEA HPC 2011, tabla 2)
con el modelo del articulo (amoniatermia), usando SOLO datos de catalogo de sus componentes.

Componentes del KTH (Monfared 2010, MSc KTH; Monfared y Palm 2011):
  compresor  HKT-Goeldner O 12 3 DK100, abierto, 2 cil., 9.05 m3/h a 1450 rpm (ensayo a 1500 rpm)
  desrecal.  Alfa Laval AlfaNova 27-10H  (misma placa que el condensador 27-30H del articulo)
  condensad. Alfa Laval AlfaNova 52-20H
  evaporador minicanales de aluminio (no modelado: se impone el estado medido de aspiracion)
"""
import math, sys, json
import numpy as np
import CoolProp.CoolProp as CP
from amoniatermia.props import Fluid
from amoniatermia.geometry import PlateGeometry
from amoniatermia.components.plate_hx import PlateHeatExchanger

K = 273.15
NH3, W = "Ammonia", "Water"
from amoniatermia import data as D
_G = D.load("placas_alfanova").require("unidades.condensador_climatizacion.geometria")
BETA = _G["angulo_corrugacion_rad"]   # angulo de la gama H, identificado en el articulo sobre el 27-30H
PHI = _G["factor_alargamiento"]       # factor de alargamiento del articulo (estimado)
R_F = float(sys.argv[1]) if len(sys.argv) > 1 else 0.0

# ---------------- medidas (Monfared y Palm 2011, tabla 2) ----------------
M = dict(T1=-1.5, T2=127.5, T3=126.6, T5=33.5, Tevap=-5.2, Tcond=40.0, Pcond=15.5e5, Pevap=3.5e5,
         T9=32.4, T10=39.8, T11=59.9, V10=0.626, V11=0.054, Qdesup=1.242, Qcond=5.788, Q1=7.03,
         mr=0.0050, SC=6.5, Ek=1.38, Eelm=1.827)

# ---------------- geometria de catalogo ----------------
def an27(n):   # AlfaNova 27: 111 x 310 mm, puertos a 250 mm, paso 2.42 mm/placa (yaml del articulo)
    return PlateGeometry(n_plates=n, b=0.00242 - 0.0004, L_w=0.111, L_p=0.250, beta_c=BETA,
                         phi=PHI, t_p=0.0004, k_p=15.0, R_f=R_F)
def an52(n):   # AlfaNova 52: 111 x 526 mm, paso 2.48 mm/placa, 0.095 L/canal (catalogo Alfa Laval);
               # distancia entre puertos 466 mm ESTIMADA con el mismo descuento de 60 mm que el AN27
    return PlateGeometry(n_plates=n, b=0.00248 - 0.0004, L_w=0.111, L_p=0.466, beta_c=BETA,
                         phi=PHI, t_p=0.0004, k_p=15.0, R_f=R_F)

def rho_w(T_C):
    return CP.PropsSI("D", "T", T_C + K, "P", 2e5, W)

desup = PlateHeatExchanger(Fluid(NH3), Fluid(W), an27(10), n_cells=40, role="condenser")
cond = PlateHeatExchanger(Fluid(NH3), Fluid(W), an52(20), n_cells=40, role="condenser")

m_w_cond = (M["V10"] * rho_w(M["T10"]) + M["V11"] * rho_w(M["T11"])) / 3600.0   # todo el agua pasa por el condensador
m_w_des = M["V11"] * rho_w(M["T11"]) / 3600.0

def tren(P, h_in, mr, T9=M["T9"]):
    """Desrecalentador -> condensador (refrigerante); agua: condensador -> parte al desrecalentador."""
    T10 = M["T10"]
    for _ in range(30):
        rd = desup.solve(P, h_in, mr, T10 + K, m_w_des)
        rc = cond.solve(P, rd.h_ref_out, mr, T9 + K, m_w_cond)
        T10n = rc.T_sec_out - K
        if abs(T10n - T10) < 1e-4:
            break
        T10 = T10n
    return rd, rc, T10

def resumen(tag, P, h_in, mr, rd, rc, T10):
    Tsat = CP.PropsSI("T", "P", P, "Q", 0, NH3) - K
    T5 = CP.PropsSI("T", "P", P, "H", rc.h_ref_out, NH3) - K
    x4 = CP.PropsSI("Q", "P", P, "H", rd.h_ref_out, NH3)
    T4 = CP.PropsSI("T", "P", P, "H", rd.h_ref_out, NH3) - K
    out = dict(caso=tag, Tcond=Tsat, Pcond_bar=P / 1e5, mr=mr, Qdesup=-rd.Q_dot / 1e3, Qcond=-rc.Q_dot / 1e3,
               Q1=-(rd.Q_dot + rc.Q_dot) / 1e3, T11=rd.T_sec_out - K, T10=T10, T4=T4, x4=x4, T5=T5, SC=Tsat - T5,
               carga_g=(rd.charge["_min"] + rc.charge["_min"]) * 1e3, carga_g_max=(rd.charge["_max"] + rc.charge["_max"]) * 1e3,
               err_bal=max(rd.energy_balance_error, rc.energy_balance_error))
    return out

res = []
# ---- Caso A: intercambiadores con las condiciones medidas del refrigerante (P, T3, mr) ----
P, mr = M["Pcond"], M["mr"]
h3 = CP.PropsSI("H", "P", P, "T", M["T3"] + K, NH3)
rd, rc, T10 = tren(P, h3, mr)
res.append(resumen("A: placas con P, T3 y mr medidos", P, h3, mr, rd, rc, T10))

# ---- Caso B: compresor de catalogo + placas; se impone la aspiracion medida y el subenfriamiento medido ----
# Catalogo Goeldner (Monfared 2010, apendice B): tc = 40 C, recal. 10 K, 1450 rpm, 9.05 m3/h -> eta_v(t0)
cat_t0 = np.array([-15, -10, -5, 0, 5, 10.0]); cat_ev = np.array([60.51, 66.47, 71.57, 75.13, 79.08, 82.1]) / 100
eta_v = float(np.interp(M["Tevap"], cat_t0, cat_ev))
Vs = 9.05 / 3600 * 1500 / 1450
P0 = CP.PropsSI("P", "T", M["Tevap"] + K, "Q", 1, NH3)
rho1 = CP.PropsSI("D", "P", P0, "T", M["T1"] + K, NH3)
s1 = CP.PropsSI("S", "P", P0, "T", M["T1"] + K, NH3); h1 = CP.PropsSI("H", "P", P0, "T", M["T1"] + K, NH3)
mr_cat = eta_v * Vs * rho1

def caso_B(eta_is, tag):
    def resid(P):
        h2s = CP.PropsSI("H", "P", P, "S", s1, NH3)
        h2 = h1 + (h2s - h1) / eta_is
        rd, rc, T10 = tren(P, h2, mr_cat)
        Tsat = CP.PropsSI("T", "P", P, "Q", 0, NH3) - K
        T5 = CP.PropsSI("T", "P", P, "H", rc.h_ref_out, NH3) - K
        return (Tsat - T5) - M["SC"], (h2, rd, rc, T10)
    from scipy.optimize import brentq
    Pk = brentq(lambda p: resid(p)[0], 12e5, 20e5, xtol=50.0)
    _, (h2, rd, rc, T10) = resid(Pk)
    o = resumen(tag, Pk, h2, mr_cat, rd, rc, T10)
    o["T2"] = CP.PropsSI("T", "P", Pk, "H", h2, NH3) - K
    o["Ek"] = mr_cat * (h2 - h1) / 1e3
    o["eta_v"] = eta_v; o["eta_is"] = eta_is
    return o

res.append(caso_B(0.716, "B1: compresor de catalogo, eta_is 71.6 % (Granryd, como el modelo del KTH)"))
res.append(caso_B(0.822, "B2: igual con eta_is 82.2 % (el medido; solo para aislar el efecto)"))
res.append(dict(caso="MEDIDO (tabla 2)", **M))
print(json.dumps(res, indent=1, default=float))
json.dump(res, open(f"resultados_kth_Rf{R_F:g}.json", "w"), indent=1, default=float)
