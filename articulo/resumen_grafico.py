# -*- coding: utf-8 -*-
"""Resumen gráfico del artículo A (ATE: apaisado, >= 1328 x 531 px; se lee a 13 cm de ancho).

Parte del de F. J. González Gallero (envío del 03/12/2026): se conservan su estructura en tres
paneles, la envolvente y la lista de comprobaciones. Cambia el panel 1, que pasa a ser el esquema
simplificado de M-1 con las cifras del punto de diseño, y todas las cifras, que son las del modelo
con la fricción de Martin corregida (03/12/2026):
  M-1: docs/cifras_ejemplo_M1.md y docs/modos_diseno_v21.json (9866 W, ACS 2036 W, EER 2.82,
       evaporación 2.43 °C, condensación 43.20 °C, descarga 120.8 °C);
  puntos de la envolvente: tabla 4 del artículo (V16);
  carga 245–471 g: tabla de la sección 8.1; contraste KTH: tabla 3 (condensación +0.1 K, calor +5 %).
Envolvente: polígonos de data/compresor_bock_f2.yaml (zona sin límites y envolvente completa).
Uso: uv run python articulo/resumen_grafico.py <directorio_salida>
"""
import math
import os
import sys

import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
from matplotlib.lines import Line2D
from matplotlib.patches import Circle, FancyArrowPatch, Polygon, Rectangle

OUT = sys.argv[1]
plt.rcParams.update({"font.family": "DejaVu Sans", "font.size": 8, "axes.linewidth": 0.7,
                     "xtick.major.width": 0.6, "ytick.major.width": 0.6, "xtick.major.size": 2.5,
                     "ytick.major.size": 2.5, "pdf.fonttype": 42})
INK, INK2, MUTED, RULE = "#0b0b0b", "#52514e", "#8a8984", "#dedcd6"
HIGH, LOW, DHW, CHW = "#b01c1c", "#1f5fc4", "#c0392b", "#2a78d6"
GOOD, WARN, CRIT = "#0ca30c", "#f0a30a", "#d03b3b"
SURF = "#fcfcfb"
WC = 17.0                    # cm
HC = WC * 5 / 13             # proporción 13:5
HC0 = 5.75                   # altura del bloque de paneles; encima, el título
X = lambda c: c / WC
Y = lambda c: c / HC

# --------------------------------------------------------------------------- datos
free = [(-26.6, 10), (-2, 10), (15, 25), (15, 55), (6.9, 55), (0, 46.5), (-5, 40.2), (-10, 33.8),
        (-15, 27.2), (-20, 20.3)]
env = [(-33, 10), (-2, 10), (15, 25), (15, 55), (4.5, 55), (0, 50.3), (-5, 44.7), (-10, 39.0),
       (-15, 33.0), (-20, 26.7), (-25, 20.5), (-30, 13.7)]
# tabla 4 (V16): (T_evap, T_cond, clase); "no" = dentro de la envolvente pero no admisible
pts = [(2.43, 43.20, "ok"), (4.33, 45.96, "ok"), (0.36, 47.44, "no"), (0.36, 47.43, "no"),
       (17.18, 50.60, "out"), (4.55, 48.97, "ok"), (-2.32, 46.54, "no"), (-5.68, 45.52, "out"),
       (-15.01, 43.26, "out"), (3.42, 31.37, "ok"), (4.59, 50.82, "ok")]
STY = {"ok": ("o", GOOD, "admissible"), "no": ("^", WARN, "not admissible"),
       "out": ("X", CRIT, "outside envelope")}

fig = plt.figure(figsize=(WC / 2.54, HC / 2.54), facecolor="white")


def title(xcm, n, t):
    fig.text(X(xcm), Y(HC0 - 0.28), n, fontsize=10, weight="bold", color=LOW, va="top")
    fig.text(X(xcm + 0.42), Y(HC0 - 0.28), t, fontsize=8.6, weight="bold", color=INK, va="top")


fig.text(0.5, Y(HC - 0.10), "A component-based model from manufacturer data for the design\n"
         "of a residential reversible air-to-water ammonia heat pump", fontsize=8.4, weight="bold",
         color=INK, ha="center", va="top", linespacing=1.15)
for xc in (6.55, 11.75):
    fig.add_artist(Line2D([X(xc), X(xc)], [Y(0.35), Y(HC0 - 0.3)], color=RULE, lw=0.8))

# --------------------------------------------------------------------------- 1: la máquina en M-1
title(0.2, "1", "The machine in cooling + DHW")
ax = fig.add_axes([0, 0, X(6.55), Y(HC)])
ax.set_xlim(0, 6.55); ax.set_ylim(0, HC); ax.axis("off")


def linea(pts_, color, lw=1.6, flecha=None):
    xs, ys = zip(*pts_)
    ax.plot(xs, ys, color=color, lw=lw, solid_capstyle="butt", solid_joinstyle="miter", zorder=2)
    if flecha is not None:
        (x0, y0), (x1, y1) = pts_[flecha], pts_[flecha + 1]
        xm, ym = (x0 + x1) / 2, (y0 + y1) / 2
        dx, dy = (x1 - x0), (y1 - y0)
        n = (dx * dx + dy * dy) ** 0.5
        ax.add_patch(FancyArrowPatch((xm - 0.01 * dx / n, ym - 0.01 * dy / n),
                                     (xm + 0.12 * dx / n, ym + 0.12 * dy / n), arrowstyle="-|>",
                                     mutation_scale=7, color=color, lw=0, zorder=3))


def placas(x, y, w, h, n):
    ax.add_patch(Rectangle((x, y), w, h, fc="white", ec=INK, lw=0.8, zorder=4))
    for i in range(1, n):
        ax.plot([x + w * i / n] * 2, [y, y + h], color=INK, lw=0.35, zorder=5)


def etiqueta(x, y, n):
    ax.add_patch(Circle((x, y), 0.15, fc="white", ec=INK, lw=0.6, zorder=6))
    ax.text(x, y, n, fontsize=6, weight="bold", ha="center", va="center", zorder=7)


# posiciones (cm)
cx, cy, cr = 5.62, 3.35, 0.36            # compresor
dx_, dy_, dw, dh = 3.0, 3.05, 0.42, 0.62  # desrecalentador 16-10H
bx, by, bw, bh = 0.45, 2.30, 0.95, 1.10  # batería
vx, vy = 0.925, 1.20                     # válvula
ex, ey, ew, eh = 2.75, 0.75, 0.70, 0.95  # placas 27-30H

# refrigerante: compresor -> desrecalentador -> batería -> válvula -> placas -> compresor
linea([(cx, cy + cr), (cx, 4.15), (dx_ + dw / 2, 4.15), (dx_ + dw / 2, dy_ + dh)], HIGH, flecha=1)
linea([(dx_ + dw / 2, dy_), (dx_ + dw / 2, 2.75), (bx + bw, 2.75)], HIGH, flecha=1)
linea([(bx + bw / 2, by), (bx + bw / 2, vy + 0.2)], HIGH, flecha=0)
linea([(bx + bw / 2, vy - 0.2), (bx + bw / 2, 0.50), (ex + ew / 2, 0.50), (ex + ew / 2, ey)], LOW,
      flecha=1)
linea([(ex + ew / 2, ey + eh), (ex + ew / 2, 2.05), (cx, 2.05), (cx, cy - cr)], LOW, flecha=1)

# componentes
ax.add_patch(Circle((cx, cy), cr, fc="white", ec=INK, lw=0.8, zorder=4))
ax.plot([cx - 0.22, cx - 0.12], [cy - 0.28, cy + 0.33], color=INK, lw=0.6, zorder=5)
ax.plot([cx + 0.22, cx + 0.12], [cy - 0.28, cy + 0.33], color=INK, lw=0.6, zorder=5)
ax.add_patch(Circle((cx + 0.68, cy), 0.19, fc="white", ec=INK, lw=0.7, zorder=4))
ax.text(cx + 0.68, cy, "M", fontsize=6, ha="center", va="center", zorder=5)
ax.plot([cx + cr, cx + 0.49], [cy, cy], color=INK, lw=1.4, zorder=3)
placas(dx_, dy_, dw, dh, 6)
ax.add_patch(Rectangle((bx, by), bw, bh, fc="white", ec=INK, lw=0.8, zorder=4))
for i in range(1, 9):
    ax.plot([bx + 0.06, bx + bw - 0.06], [by + bh * i / 9] * 2, color=MUTED, lw=0.35, zorder=5)
ax.add_patch(Circle((bx + bw / 2, by + bh / 2), 0.3, fc="white", ec=INK, lw=0.6, zorder=6))
for a in (90, 210, 330):
    r = math.radians(a)
    ax.plot([bx + bw / 2, bx + bw / 2 + 0.27 * math.cos(r)], [by + bh / 2, by + bh / 2 + 0.27 * math.sin(r)],
            color=INK, lw=0.6, zorder=7)
ax.add_patch(Polygon([(vx - 0.13, vy + 0.2), (vx + 0.13, vy + 0.2), (vx - 0.13, vy - 0.2),
                      (vx + 0.13, vy - 0.2)], closed=True, fc="white", ec=INK, lw=0.7, zorder=4))
placas(ex, ey, ew, eh, 9)

# agua (líneas finas)
for yy in (dy_ + 0.12, dy_ + dh - 0.12):
    ax.plot([dx_ + dw, 3.72], [yy] * 2, color=DHW, lw=0.7)
for yy in (ey + 0.15, ey + eh - 0.15):
    ax.plot([ex + ew, ex + ew + 0.35], [yy] * 2, color=CHW, lw=0.7)

etiqueta(cx + 0.38, cy + 0.42, "1"); etiqueta(bx - 0.05, by + bh + 0.13, "2")
etiqueta(dx_ - 0.17, dy_ + dh + 0.08, "3"); etiqueta(ex - 0.17, ey + eh + 0.05, "4")
etiqueta(vx - 0.33, vy, "5")

# cifras del punto de diseño de M-1
k = dict(fontsize=6.6, color=INK2, va="center", linespacing=1.1)
ax.text(4.25, 4.45, "Bock F2 NH₃, 228 maker points", ha="center", **k)
ax.text(3.78, dy_ + dh / 2, "DHW\n2.0 kW\nat 67 °C", ha="left", fontsize=6.6, color=DHW, va="center",
        weight="bold", linespacing=1.1)
ax.text(cx - 0.1, 3.95, "discharge 121 °C", ha="right", **k)
ax.text(bx + bw + 0.1, 3.2, "air 35 °C\ncond. 43 °C", ha="left", **k)
ax.text(ex + ew + 0.42, ey + eh / 2, "cooling 9.9 kW\nEER 2.82", ha="left", fontsize=6.6, color=CHW,
        va="center", weight="bold", linespacing=1.1)
ax.text(cx - 0.1, 2.3, "evap. 2.4 °C", ha="right", **k)
ax.text(0.2, 0.18, "Capacity is a result, not an input", fontsize=7.2, color=INK, style="italic",
        va="center")

# --------------------------------------------------------------------------- 2: envolvente
title(6.75, "2", "Where can it run?")
ax2 = fig.add_axes([X(7.75), Y(1.3), X(3.75), Y(HC0 - 2.2)])
ax2.add_patch(Polygon(env, closed=True, fc="#fde9b8", ec="none"))
ax2.add_patch(Polygon(free, closed=True, fc="#d5efd5", ec="none"))
ax2.add_patch(Polygon(env, closed=True, fc="none", ec=INK2, lw=0.7, ls=(0, (2.5, 1.5))))
ax2.add_patch(Polygon(free, closed=True, fc="none", ec=INK2, lw=0.9))
for x, y, z in pts:
    m, c, _ = STY[z]
    ax2.plot(x, y, ls="none", marker=m, ms=5.5 if m != "X" else 6.2, mfc=c, mec="white", mew=0.7,
             zorder=5)
ax2.text(-8.0, 15.0, "no\nrestrictions", fontsize=6.8, color="#1d6b1d", ha="center", linespacing=1.05)
ax2.annotate("head\ncooling", (-17.2, 28.5), (-29.0, 37), fontsize=6.8, color="#8a5a00", ha="center",
             va="center", linespacing=1.05, arrowprops=dict(arrowstyle="-", lw=0.5, color="#8a5a00"))
ax2.annotate("heating,\nair 7 °C", (-0.3, 48.0), (-13.0, 57.5), fontsize=6.8, color=INK, ha="center",
             va="center", linespacing=1.05, arrowprops=dict(arrowstyle="-", lw=0.5, color=INK2))
ax2.set_xlim(-35, 20); ax2.set_ylim(5, 63)
ax2.set_xticks([-30, -15, 0, 15]); ax2.set_yticks([10, 30, 50])
ax2.tick_params(labelsize=7, colors=INK2, pad=1.5)
for sp in ("top", "right"):
    ax2.spines[sp].set_visible(False)
for sp in ("left", "bottom"):
    ax2.spines[sp].set_color(MUTED)
ax2.set_xlabel("Evaporating temperature (°C)", fontsize=7, color=INK2, labelpad=1)
ax2.set_ylabel("Condensing (°C)", fontsize=7, color=INK2, labelpad=1)
handles = [Line2D([], [], ls="none", marker=STY[k][0], ms=5, mfc=STY[k][1], mec="white", mew=0.6,
                  label=STY[k][2]) for k in ("ok", "no", "out")]
fig.legend(handles=handles, loc="lower left", bbox_to_anchor=(X(6.75), Y(0.05)), ncol=3,
           frameon=False, fontsize=6.3, handletextpad=0.15, columnspacing=0.5, borderaxespad=0)

# --------------------------------------------------------------------------- 3: comprobaciones
title(11.95, "3", "Checks and needs")
items = [("Plates vs a published NH₃ unit", "condensing +0.1 K, heat +5 %"),
         ("Discharge T vs published tests", "8–10 K too high: measure it"),
         ("Heating at air 7 °C, water 45 °C", "discharge 141.6 °C: change design"),
         ("Charge 245–471 g", "vs 474 g target: measure it")]
y = HC0 - 1.05
for t, s in items:
    fig.text(X(11.95), Y(y), t, fontsize=7.4, weight="bold", color=INK, va="top")
    fig.text(X(11.95), Y(y - 0.42), s, fontsize=7.0, color=INK2, va="top")
    y -= 1.18

for ext in ("png", "tif", "pdf"):
    kw = {} if ext == "pdf" else {"dpi": 600}
    if ext == "tif":
        kw["pil_kwargs"] = {"compression": "tiff_lzw"}
    fig.savefig(os.path.join(OUT, "graphical_abstract." + ext), facecolor="white", **kw)
fig.savefig(os.path.join(OUT, "ga_preview_13cm_96dpi.png"), dpi=96 * 13 / WC, facecolor="white")
print("ok")
