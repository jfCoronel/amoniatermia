# -*- coding: utf-8 -*-
# Script de F. J. Gonzalez Gallero (envio del 03/12/2026), recalculado el 04/12/2026 con la friccion
# de Martin corregida. Uso: desde un directorio de salida, uv run --project <repo> python morris5.py
"""Cribado de Morris de la seccion 8.2 con un QUINTO factor: desplazamiento de la temperatura de
descarga del compresor (-10..+10 K, `modelo_en12900.ajuste.desplazamiento_descarga_K`), y estado del
refrigerante a la salida del desrecalentador en M-1 y M-3 (nominal y +-10 K).
Mismo metodo que `amoniatermia.uncertainty.morris` (r = 10, p = 4, semilla 20260929), repartido por
trayectorias entre procesos. Cada punto arranca de la solucion nominal del modo."""
import json, sys, time
import numpy as np
import CoolProp.CoolProp as CP
from multiprocessing import Pool

K = 273.15
KEY = "compresor_bock_f2:modelo_en12900.ajuste.desplazamiento_descarga_K"
R, P_NIV, SEMILLA = 10, 4, 20260929
NOMBRES = ["C1_aire", "Phi_placas", "phi_md", "eta_electromecanico", "dT_descarga"]


def casos():
    from amoniatermia import AirState, Boundary, Setpoints, WaterStream
    from amoniatermia import data as D
    Q_CLIMA = D.caudal_climatizacion()
    VERANO = AirState(T=35 + K, V_frontal=3.30)
    INVIERNO = AirState.at(T=7 + K, V_frontal=3.30, T_wb=6 + K)
    AIRE_M5 = AirState.at(T=32 + K, V_frontal=3.30, RH=0.45)
    SP = Setpoints(superheat=5.0, subcooling=2.0)
    SP_ACS = Setpoints(superheat=5.0, subcooling=2.0, T_acs=67 + K)
    return {
        "M-1": (Boundary(air=VERANO, m_dot_air=None, clima=WaterStream(12 + K, Q_CLIMA), acs=WaterStream(35 + K), T_amb=35 + K), SP_ACS, None),
        "M-2": (Boundary(air=VERANO, m_dot_air=None, clima=WaterStream(12 + K, Q_CLIMA), T_amb=35 + K), SP, None),
        "M-3": (Boundary(air=INVIERNO, m_dot_air=None, clima=WaterStream(40 + K, Q_CLIMA), acs=WaterStream(35 + K), T_amb=7 + K), SP_ACS, (6.0, 4.0)),
        "M-4": (Boundary(air=INVIERNO, m_dot_air=None, clima=WaterStream(40 + K, Q_CLIMA), T_amb=7 + K), SP, None),
        "M-5": (Boundary(air=AIRE_M5, m_dot_air=None, acs=WaterStream(15 + K), T_amb=32 + K),
                Setpoints(superheat=5.0, subcooling=2.0, T_acs=52 + K), None),
    }


def desrec(s):
    """Recalentamiento (K) y titulo a la salida del desrecalentador, si esta activo."""
    r = s.components.get("desrecalentador")
    if r is None or not getattr(r, "Q_dot", 0):
        return None
    P = CP.PropsSI("P", "T", s.T_cond, "Q", 1, "Ammonia")
    h = r.h_ref_out
    x = CP.PropsSI("Q", "P", P, "H", h, "Ammonia")
    T = CP.PropsSI("T", "P", P, "H", h, "Ammonia")
    return {"recal_K": float(T - s.T_cond), "titulo": float(x), "T_sal_C": float(T - K),
            "Q_desrec_W": float(-r.Q_dot)}


def resolver(modo, valores, dT, x0):
    from amoniatermia import campaign as C, uncertainty as U
    from amoniatermia.circuit import MODES
    bc, sp, pin = casos()[modo]
    sus, phi_md = U.configuracion(valores)
    if dT:
        sus[KEY] = float(dT)
    c, _ = C.build_circuit(sustituciones=sus or None, phi_md=phi_md)
    s = c.solve(modo, bc, sp, x0=x0)
    if not s.valid and pin:
        s = c.solve(modo, bc, sp, x0=c.initial_guess(modo, bc, sp, pinch_air=pin[0], pinch_water=pin[1]))
    out = {"valido": bool(s.valid), "admisible": bool(s.admissible), **U.magnitudes(s, MODES[modo])}
    out["Q_acs"] = float(s.Q_acs)
    out["desrec"] = desrec(s)
    return out, (dict(s.unknowns) if s.valid else None)


def tarea_nominal(modo):
    from amoniatermia import campaign as C
    bc, sp, pin = casos()[modo]
    t = time.time()
    c, _ = C.build_circuit()
    x0 = c.initial_guess(modo, bc, sp, pinch_air=pin[0], pinch_water=pin[1]) if pin else None
    s = c.solve(modo, bc, sp, x0=x0)
    from amoniatermia import uncertainty as U
    from amoniatermia.circuit import MODES
    nom = {"valido": bool(s.valid), "admisible": bool(s.admissible), **U.magnitudes(s, MODES[modo]),
           "Q_acs": float(s.Q_acs), "desrec": desrec(s)}
    xn = dict(s.unknowns)
    extra = {}
    if modo in ("M-1", "M-3"):
        for dT in (10.0, -10.0):
            extra[f"{dT:+.0f}K"], _ = resolver(modo, {}, dT, xn)
    print(modo, "nominal", round(time.time() - t), "s", flush=True)
    return modo, nom, xn, extra


def tarea_trayectoria(arg):
    modo, j, pts, xn = arg
    t = time.time()
    ys = []
    for u in pts:
        valores = {}
        from amoniatermia import uncertainty as U
        for n, ui in zip(NOMBRES[:4], u[:4]):
            f = U.FACTORES[n]
            valores[n] = f.bajo + ui * (f.alto - f.bajo)
        dT = -10.0 + 20.0 * u[4]
        y, _ = resolver(modo, valores, dT, xn)
        ys.append(y)
    print(modo, "trayectoria", j, round(time.time() - t), "s", flush=True)
    return modo, j, ys


def trayectorias(rng, k, p):
    from amoniatermia.uncertainty import _trayectoria
    return [_trayectoria(rng, k, p) for _ in range(R)]


if __name__ == "__main__":
    modos = sys.argv[1:] or list(casos())
    t0 = time.time()
    with Pool(min(8, len(modos))) as pool:
        nominales = {m: (nom, xn, extra) for m, nom, xn, extra in pool.map(tarea_nominal, modos)}
    json.dump({m: {"nominal": v[0], "descarga_10K": v[2]} for m, v in nominales.items()},
              open("morris5_nominal.json", "w"), indent=1, default=float)
    plan = {}
    tareas = []
    for m in modos:
        rng = np.random.default_rng(SEMILLA)
        tr = trayectorias(rng, len(NOMBRES), P_NIV)
        plan[m] = tr
        for j, (pts, cambios, delta) in enumerate(tr):
            tareas.append((m, j, [list(map(float, q)) for q in pts], nominales[m][1]))
    # primero los modos lentos para equilibrar la carga
    tareas.sort(key=lambda a: {"M-1": 0, "M-3": 1, "M-5": 2}.get(a[0], 3))
    with Pool(8) as pool:
        res = pool.map(tarea_trayectoria, tareas, chunksize=1)
    ys = {(m, j): y for m, j, y in res}
    salida = {}
    SAL_REL = ("Q_util", "W_el", "indicador", "COP_global", "carga_max", "Q_acs")
    SAL_ABS = ("T_dis", "T_evap", "T_cond")
    for m in modos:
        y0 = nominales[m][0]
        ef = {n: {s: [] for s in SAL_REL + SAL_ABS} for n in NOMBRES}
        nv = 0
        for j, (pts, cambios, delta) in enumerate(plan[m]):
            yy = ys[(m, j)]
            nv += sum(not y["valido"] for y in yy)
            for q, i in enumerate(cambios):
                a, b = yy[q], yy[q + 1]
                if not (a["valido"] and b["valido"]):
                    continue
                paso = pts[q + 1][i] - pts[q][i]
                for s in SAL_REL:
                    if y0[s]:
                        ef[NOMBRES[i]][s].append((b[s] - a[s]) / y0[s] / paso)
                for s in SAL_ABS:
                    ef[NOMBRES[i]][s].append((b[s] - a[s]) / paso)
        salida[m] = {"no_validos": nv, "efectos": {n: {s: {"mu_estrella": float(np.mean(np.abs(e))) if e else None,
                                                          "mu": float(np.mean(e)) if e else None,
                                                          "sigma": float(np.std(e, ddof=1)) if len(e) > 1 else None,
                                                          "n": len(e)} for s, e in d.items()} for n, d in ef.items()}}
    json.dump({"r": R, "p": P_NIV, "semilla": SEMILLA, "factores": NOMBRES, "resultado": salida,
               "nominales": {m: v[0] for m, v in nominales.items()}, "descarga_10K": {m: v[2] for m, v in nominales.items()},
               "minutos": (time.time() - t0) / 60}, open("morris5.json", "w"), indent=1, default=float)
    print("ok", round((time.time() - t0) / 60, 1), "min")
