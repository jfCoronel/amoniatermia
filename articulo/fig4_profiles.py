"""Fig. 4 of the paper: temperatures along the three heat exchangers at the M-1 design point.

Extracted from figuras_en.py (profiles) for the public repository. It solves the M-1 design point
with notebooks/04_ejemplo_resuelto_M1.py.

    uv run python articulo/fig4_profiles.py
Output: articulo/figuras/fig_profiles.{png,pdf}.
"""
import importlib.util
from pathlib import Path

import matplotlib as mpl
import matplotlib.pyplot as plt

OUT = Path("articulo/figuras")
AZUL, NARANJA, VERDE, MORADO, OCRE = "#2a78d6", "#eb6834", "#2e9a6b", "#8a5bd6", "#b58b00"
ROJO = "#d03b2f"
TINTA, TINTA_2, GRIS = "#0b0b0b", "#52514e", "#b8b7b2"
MODOS = ["M-1", "M-2", "M-3", "M-4", "M-5"]
COL = dict(zip(MODOS, [AZUL, NARANJA, VERDE, MORADO, OCRE]))
MK = dict(zip(MODOS, ["o", "s", "^", "D", "v"]))
K = 273.15
mpl.rcParams.update({
    "figure.dpi": 120, "savefig.dpi": 300, "font.size": 8, "axes.titlesize": 8.5, "axes.labelsize": 8,
    "legend.fontsize": 7, "xtick.labelsize": 7.5, "ytick.labelsize": 7.5, "axes.edgecolor": GRIS,
    "axes.labelcolor": TINTA, "text.color": TINTA, "xtick.color": TINTA_2, "ytick.color": TINTA_2,
    "axes.grid": True, "grid.color": "#e6e5e1", "grid.linewidth": 0.6, "axes.axisbelow": True,
    "lines.linewidth": 1.5, "figure.facecolor": "white", "axes.facecolor": "white",
    "axes.spines.top": False, "axes.spines.right": False, "legend.frameon": False})



def _modulo(ruta, nombre):
    spec = importlib.util.spec_from_file_location(nombre, ruta)
    m = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(m)
    return m


def save(fig, name):
    OUT.mkdir(parents=True, exist_ok=True)
    for ext in ("png", "pdf"):
        fig.savefig(OUT / f"fig_{name}.{ext}", bbox_inches="tight", facecolor="white")
    plt.close(fig)
    print("escrita", name)



def profiles():
    nb = _modulo("notebooks/04_ejemplo_resuelto_M1.py", "nb04")
    _, s, _ = nb.sec_m1()

    def mitad(A):
        return 0.5 * (A[1:] + A[:-1])
    fig, axes = plt.subplots(1, 3, figsize=(6.6, 2.6))
    paneles = (("desrecalentador", "(a) Desuperheater 16-10H", "T_sec", "DHW water", "T_pared", "Wall"),
               ("bateria", "(b) Air coil CBN-21", "T_aire_sal", "Air (outlet)", "T_sup", "Surface"),
               ("placas_clima", "(c) Evaporator 27-30H", "T_sec", "Chilled water", "T_pared", "Wall"))
    for ax, (k, titulo, sec, nom_sec, par, nom_par) in zip(axes, paneles):
        p = s.components[k].profile
        A = p["A"] / p["A"][-1]
        ax.plot(A, p["T_ref"] - K, color=AZUL, ls="-", label="Refrigerant")
        x_sec = A if len(p[sec]) == len(A) else mitad(A)
        ax.plot(x_sec, p[sec] - K, color=NARANJA, ls="--", label=nom_sec)
        ax.plot(mitad(A), p[par] - K, color=VERDE, ls=":", label=nom_par)
        ax.set_title(titulo, loc="left")
        ax.set_xlabel("Cumulative area / total area")
        ax.set_xlim(0, 1)
    axes[0].set_ylabel("Temperature [°C]")
    for ax, loc in zip(axes, ("upper right", "upper right", "upper left")):
        ax.legend(loc=loc, handlelength=2.2)
    fig.tight_layout()
    save(fig, "profiles")



if __name__ == "__main__":
    profiles()
