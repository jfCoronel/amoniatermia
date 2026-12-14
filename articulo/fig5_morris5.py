# -*- coding: utf-8 -*-
"""Fig. 5 del articulo redibujada con el quinto factor (desplazamiento de la descarga), con el
mismo estilo que la original, a partir de morris5.json."""
import json, sys
import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt

r = json.load(open(sys.argv[1]))["resultado"]
out = sys.argv[2]
FAC = [("eta_electromecanico", r"$\eta_{mot}{\cdot}\eta_{tr}$"),
       ("dT_descarga", r"Discharge $T$ shift"),
       ("Phi_placas", r"Plate $\Phi$"),
       ("C1_aire", r"Air-side $C_1$"),
       ("phi_md", r"Coil $\varphi_{md}$")]
MODOS = [("M-1", "#2a78d6", "o"), ("M-2", "#ee6538", "s"), ("M-3", "#2e9a6e", "^"),
         ("M-4", "#8a55d8", "D"), ("M-5", "#b88f00", "v")]
plt.rcParams.update({"font.size": 10.5, "axes.edgecolor": "#b0b0a8", "xtick.color": "#555555",
                     "ytick.color": "#555555", "axes.labelcolor": "#222222"})
fig, ax = plt.subplots(figsize=(8.25, 4.55), dpi=200)
n = len(FAC)
for k, (m, col, mk) in enumerate(MODOS):
    off = (k - 2) * 0.125
    for i, (f, _) in enumerate(FAC):
        e = r[m]["efectos"][f]["indicador"]
        y = (n - 1 - i) + 0.25 - off * 2 * 0.5 - 0.0
        y = (n - 1 - i) - (k - 2) * 0.125
        mu, sg = 100 * e["mu_estrella"], 100 * (e["sigma"] or 0)
        ax.errorbar(mu, y, xerr=sg, fmt=mk, color=col, ms=6.5, lw=1.6, capsize=0,
                    label=m if i == 0 else None, zorder=3)
ax.set_yticks(range(n))
ax.set_yticklabels([lab for _, lab in FAC][::-1], fontsize=11)
ax.set_ylim(-0.45, n - 0.55)
ax.set_xlim(0, 7.4)
ax.grid(True, color="#e6e6e6", lw=0.8, zorder=0)
for s in ("top", "right"):
    ax.spines[s].set_visible(False)
ax.set_xlabel(r"$\mu^*$ of the service efficiency indicator [% of nominal, full factor range]; bars: $\pm\sigma$", fontsize=10.5)
ax.legend(loc="lower right", ncol=5, frameon=False, fontsize=10, handletextpad=0.6, columnspacing=1.6,
          bbox_to_anchor=(1.0, -0.02))
fig.tight_layout()
fig.savefig(out, facecolor="white")
print("ok")
