"""M-4 con agua de calefacción a 30 °C de entrada (≈30/35 °C), serie de temperatura exterior."""
import json
from amoniatermia import AirState, Boundary, Setpoints, WaterStream, campaign as C, data as D
K = 273.15
Q = D.caudal_climatizacion()
c, _ = C.build_circuit()
sp = Setpoints(superheat=5.0, subcooling=2.0)
out = {}
for T in (12, 7, 4, 2, 0, -2, -5, -7, -10):
    for Tw in (30, 40):
        air = AirState.at(T=T + K, V_frontal=3.30, T_wb=T - 1 + K)
        bc = Boundary(air=air, m_dot_air=None, clima=WaterStream(Tw + K, Q), T_amb=T + K)
        s = c.solve("M-4", bc, sp)
        if not s.valid:
            s = c.solve("M-4", bc, sp, x0=c.initial_guess("M-4", bc, sp, pinch_air=6.0, pinch_water=4.0))
        from amoniatermia.envelope import zona_diagrama
        r = dict(T_aire=T, T_agua_in=Tw, valido=s.valid, admisible=s.admissible,
                 T_evap=s.T_evap - K, T_cond=s.T_cond - K, T_dis=s.T_dis - K,
                 zona=zona_diagrama(s.T_evap, s.T_cond), incumple=s.envelope.get("incumple"),
                 Q=s.energy.get("Q_util_clima") if hasattr(s, "energy") else None,
                 COP=s.energy.get("COP") if hasattr(s, "energy") else None)
        out[f"{T}_{Tw}"] = r
        print(json.dumps(r, default=str), flush=True)
json.dump(out, open("m4_35.json", "w"), indent=1, default=str)
