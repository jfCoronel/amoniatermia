"""Resuelve los cinco modos de diseño y vuelca lo que el capítulo 7 necesita (docs/modos_diseno_v21.json)."""
import json, sys, time
import CoolProp.CoolProp as CP
from amoniatermia import AirState, Boundary, Setpoints, WaterStream, campaign as C
from amoniatermia import data as D
from amoniatermia import indicators as I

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
    "M-5": (Boundary(air=AIRE_M5, m_dot_air=None, acs=WaterStream(15 + K), T_amb=32 + K), Setpoints(superheat=5.0, subcooling=2.0, T_acs=52 + K), None),
}
_bc = C.build_circuit()
c = next(x for x in (_bc if isinstance(_bc, tuple) else (_bc,)) if hasattr(x, 'solve'))
out = {}
for modo, (bc, sp, pinz) in CASOS.items():
    t = time.time()
    kw = {}
    if pinz: kw = dict(pinch_air=pinz[0], pinch_water=pinz[1])
    try:
        s = c.solve(modo, bc, sp, **kw)
    except TypeError:
        s = c.solve(modo, bc, sp)
    spec = C.MODES[modo] if hasattr(C, "MODES") else None
    try:
        from amoniatermia import MODES
        spec = MODES[modo]
    except Exception:
        pass
    e = I.energy(s, spec)
    x = I.exergy(s, spec, e)
    comps = {}
    for k, r in s.components.items():
        d = {}
        for a in ("Q_dot", "h_ref_out", "T_sec_out", "dP_ref", "wet_wall_fraction", "n_volumenes", "n_recortes",
                  "m_dot", "W_shaft", "W_el", "T_dis", "h_dis", "eta_v", "eta_is", "Q_amb"):
            if hasattr(r, a):
                v = getattr(r, a)
                d[a] = float(v) if isinstance(v, (int, float)) else v
        comps[k] = d
    p0 = CP.PropsSI("P", "T", s.T_evap, "Q", 1, "Ammonia"); pk = CP.PropsSI("P", "T", s.T_cond, "Q", 1, "Ammonia")
    h_su = CP.PropsSI("H", "P", p0, "T", s.T_evap + s.setpoints.superheat, "Ammonia")
    out[modo] = dict(converged=s.converged, valid=s.valid, admissible=s.admissible, t=time.time() - t,
                     T_evap=s.T_evap - K, T_cond=s.T_cond - K, T_dis=s.T_dis - K, m_dot=s.m_dot * 3600,
                     Q_evap=s.Q_evap, Q_high=s.Q_high, Q_acs=s.Q_acs, Q_clima=s.Q_clima, W_shaft=s.W_shaft,
                     W_fan=s.W_fan, subcooling=s.subcooling, superheat=s.superheat, p0=p0, pk=pk, h_su=h_su,
                     unknowns={k: float(v) for k, v in s.unknowns.items()},
                     energy={a: getattr(e, a) for a in dir(e) if not a.startswith("_") and isinstance(getattr(e, a), (int, float, type(None)))},
                     exergy={a: getattr(x, a) for a in dir(x) if not a.startswith("_") and isinstance(getattr(x, a), (int, float, type(None)))},
                     components=comps, charge=s.charge, charge_sistema=s.charge_sistema, envelope_zona=s.envelope.get("zona", None),
                     message=s.message)
    print(modo, "ok" if s.valid else "NO VALIDO", f"{time.time()-t:.0f}s", list(s.components.keys()))
json.dump(out, open(sys.argv[1], "w"), indent=1, default=str)
