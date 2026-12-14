# ---
# jupyter:
#   jupytext:
#     text_representation:
#       extension: .py
#       format_name: percent
#   kernelspec:
#     display_name: amoniatermia
#     language: python
#     name: amoniatermia
# ---

# %% [markdown]
# # Artículo A, figura 3: semiempírico frente a polinomios en la envolvente del F2
#
# V12 (25/11/2026, elegida por el autor entre puntos partidos y barras): en cada punto de la
# envolvente dos barras verticales (roja, semiempírico; azul, polinomios) con altura proporcional
# al error y su signo, y se añade el error en potencia frigorífica.
#
# Notebook de EXPERIMENTACIÓN para el artículo A del modelo. Muestra
# la aportación 2: el dominio de identificación de un modelo de compresor es su dominio de validez.
#
# Las dos predicciones se hacen en los MISMOS 57 puntos de BOCK VAP a 1450 rpm y 5 K de
# recalentamiento (bloques E y F, zona sin límites y de refrigeración suplementaria), y las dos
# FUERA de muestra:
#
# - Semiempírico (Winandy et al., 9 parámetros): identificado sobre los 46 puntos del catálogo
#   (T0 de 0 a 5 °C, Tk de 15 a 50 °C, 1 K), que es lo que el §9.4.3.1 descartó.
# - Polinomios de UNE-EN 12900: dejando uno fuera. Cada punto se predice con el polinomio
#   ajustado a los otros 56. Es más severo que el ajuste de la tesis (los puntos de las esquinas
#   se extrapolan) y comparable punto a punto con el semiempírico.
#
# La validación de la tesis (velocidad omitida, recalentamiento) está en la tabla 4 del artículo;
# esta figura no la sustituye.
#
# Salida: `articulo/figuras/fig_semi_vs_poly.{png,pdf}` (inglés, para el
# artículo). `IDIOMA = "es"` la saca en castellano.

# %%
from pathlib import Path

import matplotlib as mpl
import matplotlib.pyplot as plt
import numpy as np
from matplotlib.lines import Line2D
from matplotlib.patches import Patch, Polygon, Rectangle

from amoniatermia import Fluid
from amoniatermia import data as D
from amoniatermia.components.compressor_en12900 import ajusta_polinomio, evalua
from amoniatermia.envelope import zona_diagrama

IDIOMA = "en"

T = {
    "en": dict(
        semi="Semi-empirical model (fitted to the catalogue)",
        poly="EN 12900 polynomials (each point left out of the fit)",
        Q="Error [%]", W="Error [%]", Td="Error [K]",
        x="Evaporating temperature [°C]",
        y="Condensing temperature [°C]",
        cat="range of the catalogue used to fit the semi-empirical model",
        sl="zone without restrictions", rs="zone requiring head cooling",
        izq="left half: semi-empirical model (fitted to the catalogue)",
        der="right half: EN 12900 polynomials (each point left out of the fit)",
        maxe="max |e|", s_="semi", p_="poly",
        tQ="(a) Cooling capacity", tW="(b) Shaft power", tT="(c) Discharge temperature"),
    "es": dict(
        semi="Modelo semiempírico (ajustado al catálogo)",
        poly="Polinomios de UNE-EN 12900 (cada punto fuera del ajuste)",
        Q="Error [%]", W="Error [%]",
        Td="Error [K]", x="Temperatura de evaporación [°C]",
        y="Temperatura de condensación [°C]",
        cat="rango del catálogo con el que se ajustó el semiempírico",
        sl="zona sin restricciones", rs="zona que exige refrigerar la culata",
        izq="mitad izquierda: modelo semiempírico (ajustado al catálogo)",
        der="mitad derecha: polinomios de UNE-EN 12900 (cada punto fuera del ajuste)",
        maxe="máx |e|", s_="semi", p_="polin.",
        tQ="(a) Potencia frigorífica", tW="(b) Potencia al eje", tT="(c) Temperatura de descarga"),
}[IDIOMA]

# %% [markdown]
# ## Paleta
#
# Dos series categóricas (rojo, semiempírico; azul, polinomios; validadas con el validador de la
# guía de gráficos, ΔE CVD 25). La lectura no depende del color: lado de la barra y leyenda.

# %%
AZUL = "#2a78d6"
ROJO = "#d03b2f"
TINTA = "#0b0b0b"
TINTA_2 = "#52514e"
GRIS = "#b8b7b2"

mpl.rcParams.update({
    "figure.dpi": 120, "savefig.dpi": 300,
    "font.size": 8, "axes.labelsize": 8, "axes.titlesize": 8.5,
    "xtick.labelsize": 7.5, "ytick.labelsize": 7.5,
    "axes.edgecolor": TINTA_2, "axes.labelcolor": TINTA, "text.color": TINTA,
    "xtick.color": TINTA_2, "ytick.color": TINTA_2,
    "axes.grid": True, "grid.color": GRIS, "grid.linewidth": 0.4, "grid.alpha": 0.6,
    "axes.axisbelow": True, "figure.facecolor": "white", "axes.facecolor": "white",
})

# %% [markdown]
# ## Los datos y las dos predicciones
#
# Potencia frigorífica. Polinomios: el de UNE-EN 12900 para Q0, dejando uno fuera, como los demás.
# Semiempírico: el modelo da el caudal; en el mismo punto (mismas presiones, recalentamiento y
# subenfriamiento de la norma) la diferencia de entalpías es la del fabricante, así que el error
# en potencia frigorífica es el del caudal.

# %%
f = Fluid("Ammonia")
semi = D.compressor(fluid=f, modelo="semiempirico")
pts = [p for p in D.compressor_en12900_points() if p["rpm"] == 1450.0]
catalogo = D.compressor_catalog()

t0 = np.array([p["T0"] - 273.15 for p in pts])
tc = np.array([p["Tc"] - 273.15 for p in pts])
Q = np.array([p["Q0"] for p in pts])
W = np.array([p["W_shaft"] for p in pts])
Td = np.array([p["T_dis"] - 273.15 for p in pts])
zona = np.array([zona_diagrama(p["T0"], p["Tc"]) for p in pts])

err = {"semi": {"Q": [], "W": [], "T": []}, "poly": {"Q": [], "W": [], "T": []}}
for p in pts:
    r = semi.solve(p["P_ad"], p["T_su"], p["P_ex"])
    assert r.converged, p
    err["semi"]["Q"].append((r.m_dot - p["m_dot"]) / p["m_dot"])
    err["semi"]["W"].append((r.W_shaft - p["W_shaft"]) / p["W_shaft"])
    err["semi"]["T"].append(r.T_dis - p["T_dis"])
for i in range(len(pts)):
    k = np.arange(len(pts)) != i
    err["poly"]["Q"].append((evalua(ajusta_polinomio(t0[k], tc[k], Q[k]), t0[i], tc[i]) - Q[i]) / Q[i])
    err["poly"]["W"].append((evalua(ajusta_polinomio(t0[k], tc[k], W[k]), t0[i], tc[i]) - W[i]) / W[i])
    err["poly"]["T"].append(evalua(ajusta_polinomio(t0[k], tc[k], Td[k]), t0[i], tc[i]) - Td[i])
err = {mod: {q: np.array(v) for q, v in d.items()} for mod, d in err.items()}

print(f"{len(pts)} puntos: {np.sum(zona == 'sin_limites')} sin límites, "
      f"{np.sum(zona == 'refrigeracion_suplementaria')} refrigeración suplementaria")
for mod in err:
    for z in ("sin_limites", "refrigeracion_suplementaria"):
        s = zona == z
        e = err[mod]
        print(f"{mod:5s} {z:28s} frigorífica {100*np.abs(e['Q'][s]).max():5.1f} %  "
              f"potencia {100*np.abs(e['W'][s]).max():5.1f} %  "
              f"descarga {np.abs(e['T'][s]).max():5.1f} K")

# %% [markdown]
# ## La figura
#
# Cada punto: una marca gris (error cero) y dos barras, a la izquierda el semiempírico y a la
# derecha los polinomios. Hacia arriba, error positivo. La escala de cada panel está en su
# esquina (barra de referencia).

# %%
diag = D.load("compresor_bock_f2").require("limites.diagrama_aplicacion")
cat_t0 = [p["T0"] - 273.15 for p in catalogo]
cat_tc = [p["Tc"] - 273.15 for p in catalogo]
FILAS = [("Q", 100.0, T["tQ"], "%", 5.0), ("W", 100.0, T["tW"], "%", 10.0),
         ("T", 1.0, T["tT"], "K", 10.0)]
ALTO = 4.2      # K de condensación que ocupa la barra del error máximo de cada panel
ANCHO = 1.2     # K de evaporación de cada barra
SEP = 0.65      # desplazamiento de cada barra respecto al punto

fig, axes = plt.subplots(1, 3, figsize=(7.4, 3.4), sharey=True)
for ax, (q, escala, titulo, unidad, ref) in zip(axes, FILAS):
    lim = max(np.abs(err[m][q]).max() for m in err) * escala
    k_esc = ALTO / lim
    ax.add_patch(Rectangle((min(cat_t0), min(cat_tc)), max(cat_t0) - min(cat_t0),
                           max(cat_tc) - min(cat_tc), facecolor=GRIS, alpha=0.35,
                           edgecolor="none", zorder=0))
    ax.add_patch(Polygon(diag["envolvente_C"], closed=True, fill=False, edgecolor=TINTA_2,
                         linewidth=0.9, linestyle=(0, (3, 2)), zorder=1))
    ax.add_patch(Polygon(diag["sin_limites_C"], closed=True, fill=False, edgecolor=TINTA_2,
                         linewidth=1.1, zorder=1))
    for mod, color, dx in (("semi", ROJO, -SEP), ("poly", AZUL, SEP)):
        e = err[mod][q] * escala * k_esc
        ax.bar(t0 + dx, e, width=ANCHO, bottom=tc, color=color, linewidth=0, zorder=3)
    ax.hlines(tc, t0 - 1.35, t0 + 1.35, color=TINTA, linewidth=0.5, zorder=4)
    # barra de referencia de la escala
    x0, y0 = -32.0, 40.0
    ax.add_patch(Rectangle((x0, y0), ANCHO, ref * k_esc, facecolor=TINTA_2, edgecolor="none"))
    ax.text(x0 + 2.2, y0 + ref * k_esc / 2, f"{ref:g} {unidad}", va="center", fontsize=7,
            color=TINTA)
    ax.text(0.03, 0.97, f"{T['maxe']}\n{T['s_']} {np.abs(err['semi'][q]).max()*escala:.1f} {unidad}\n"
                        f"{T['p_']} {np.abs(err['poly'][q]).max()*escala:.1f} {unidad}",
            transform=ax.transAxes, ha="left", va="top", fontsize=6.8, color=TINTA)
    ax.set_title(titulo, loc="left")
    ax.set_xlim(-35, 18)
    ax.set_ylim(4, 64)
    ax.set_xlabel(T["x"])
axes[0].set_ylabel(T["y"])

fig.legend(handles=[
    Patch(facecolor=ROJO, edgecolor="none", label=T["semi"]),
    Patch(facecolor=AZUL, edgecolor="none", label=T["poly"]),
    Patch(facecolor=GRIS, alpha=0.35, edgecolor="none", label=T["cat"]),
    Line2D([], [], color=TINTA_2, linewidth=1.1, label=T["sl"]),
    Line2D([], [], color=TINTA_2, linewidth=0.9, linestyle=(0, (3, 2)), label=T["rs"]),
], loc="upper center", ncol=2, frameon=False, fontsize=7, bbox_to_anchor=(0.5, 0.04))
fig.tight_layout()

salida = Path("articulo/figuras")
salida.mkdir(parents=True, exist_ok=True)
sufijo = "" if IDIOMA == "en" else "_es"
for ext in ("png", "pdf"):
    fig.savefig(salida / f"fig_semi_vs_poly{sufijo}.{ext}", bbox_inches="tight", facecolor="white")
print("escrito en", salida)
