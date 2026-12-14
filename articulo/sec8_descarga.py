# -*- coding: utf-8 -*-
# Script de F. J. Gonzalez Gallero (envio del 03/12/2026), sin cambios. Apartado 6.3 (descarga +-10 K).
# Uso: desde un directorio de salida, uv run --project <repo> python sec8_descarga.py
"""Seccion 8 del articulo con un factor mas: desplazamiento de la temperatura de descarga del
compresor de +-10 K (`modelo_en12900.ajuste.desplazamiento_descarga_K`), sugerido por el
contraste con Palm (2008). Puntos de diseno de los cinco modos (notebook 05, CASOS), cambio local."""
import json, time, sys
import CoolProp.CoolProp as CP
from amoniatermia import AirState, Boundary, Setpoints, WaterStream, campaign as C
from amoniatermia import data as D, uncertainty as U

K = 273.15
Q_CLIMA = D.caudal_climatizacion()
VERANO = AirState(T=35 + K, V_frontal=3.30)
INVIERNO = AirState.at(T=7 + K, V_frontal=3.30, T_wb=6 + K)
AIRE_M5 = AirState.at(T=32 + K, V_frontal=3.30, RH=0.45)
SP = Setpoints(superheat=5.0, subcooling=2.0)
SP_ACS = Setpoints(superheat=5.0, subcooling=2.0, T_acs=67 + K)
CASOS = {
    "M-1": (Boundary(air=VERANO, m_dot_air=None, clima=WaterStream(12 + K, Q_CLIMA), acs=WaterStream(35 + K), T_amb=35 + K), SP_ACS, None),
    "M-2": (Boundary(air=VERANO, m_dot_air=None, clima=WaterStream(12 + K, Q_CLIMA), T_amb=35 + K), SP, None),
    "M-3": (Boundary(air=INVIERNO, m_dot_air=None, clima=WaterStream(40 + K, Q_CLIMA), acs=WaterStream(35 + K), T_amb=7 + K), SP_ACS, (6.0, 4.0)),
    "M-4": (Boundary(air=INVIERNO, m_dot_air=None, clima=WaterStream(40 + K, Q_CLIMA), T_amb=7 + K), SP, None),
    "M-5": (Boundary(air=AIRE_M5, m_dot_air=None, acs=WaterStream(15 + K), T_amb=32 + K),
            Setpoints(superheat=5.0, subcooling=2.0, T_acs=52 + K), None),
}
KEY = "compresor_bock_f2:modelo_en12900.ajuste.desplazamiento_descarga_K"

def extra(s):
    """Recalentamiento a la salida del desrecalentador y Q_ACS."""
    out = {"Q_acs": float(s.Q_acs), "admisible": bool(s.admissible)}
    for k, r in s.components.items():
        if "desrec" in k.lower() or "acs" in k.lower() or "dsh" in k.lower():
            try:
                P = s.unknowns.get("P_high") or s.unknowns.get("P_cond")
                h = r.h_ref_out
                Tsat = CP.PropsSI("T", "P", P, "Q", 1, "Ammonia")
                out["dT_sal_desrec"] = CP.PropsSI("T", "P", P, "H", h, "Ammonia") - Tsat
                out["comp_desrec"] = k
            except Exception as e:
                out["err_desrec"] = f"{k}: {e}"
    return out

res = {}
for m, (bc, sp, pin) in CASOS.items():
    t = time.time()
    ev = U.Evaluador(m, bc, sp, pinzamientos=pin)
    c0, _ = C.build_circuit()
    s0 = c0.solve(m, bc, sp, x0=ev.x_nominal)
    fila = {"nominal": {**ev.nominal, **extra(s0)}, "claves": list(s0.components), "incognitas": list(s0.unknowns)}
    for dT in (+10.0, -10.0):
        c, _ = C.build_circuit(sustituciones={KEY: dT})
        s = c.solve(m, bc, sp, x0=ev.x_nominal)
        y = {**U.magnitudes(s, ev.spec), **extra(s), "valido": bool(s.valid)}
        fila[f"{dT:+.0f}K"] = y
        fila[f"cambio_{dT:+.0f}K"] = {k: (y[k] / ev.nominal[k] - 1 if k in U.RELATIVAS else y[k] - ev.nominal[k])
                                     for k in list(U.RELATIVAS) + list(U.ABSOLUTAS)}
        fila[f"cambio_{dT:+.0f}K"]["Q_acs"] = (y["Q_acs"] / fila["nominal"]["Q_acs"] - 1) if fila["nominal"]["Q_acs"] else None
        fila[f"cambio_{dT:+.0f}K"]["COP_global"] = y["COP_global"] / ev.nominal["COP_global"] - 1
    fila["t_s"] = time.time() - t
    res[m] = fila
    print(m, round(fila["t_s"]), json.dumps({k: fila[k] for k in ("cambio_+10K", "cambio_-10K")}, default=float)[:600], flush=True)
json.dump(res, open("sec8_descarga.json", "w"), indent=1, default=float)
print("ok")
