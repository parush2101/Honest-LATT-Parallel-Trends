"""Figure: why selection shifts the estimate and which values could have been kept.
One cohort, one pre-treatment coefficient b ~ N(2,1), one estimated effect y ~ N(0,1), correlation 0.8, threshold 1."""
import os
import numpy as np
from math import erf, exp, pi, sqrt
import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt

RHO, B0, C = 0.8, 2.0, 1.0
YOBS, BOBS = -2.0, 0.4
Phi = lambda x: 0.5 * (1 + erf(x / sqrt(2)))
phi = lambda x: exp(-x * x / 2) / sqrt(2 * pi)
lo, hi = -C - B0, C - B0
share = Phi(hi) - Phi(lo)
mean_kept = RHO * (phi(lo) - phi(hi)) / share
r = BOBS - RHO * YOBS                      # part of b independent of y
v = ((-C - r) / RHO, (C - r) / RHO)        # values of y for which the cohort is kept

rng = np.random.default_rng(7)
y = rng.standard_normal(1500)
b = B0 + RHO * y + sqrt(1 - RHO**2) * rng.standard_normal(1500)
k = np.abs(b) <= C
yy = rng.standard_normal(2_000_000)
bb = B0 + RHO * yy + sqrt(1 - RHO**2) * rng.standard_normal(yy.size)
kk = np.abs(bb) <= C
print("share kept", round(share, 4), "sim", kk.mean().round(4))
print("mean of kept", round(mean_kept, 4), "sim", yy[kk].mean().round(4))
print("coverage of usual interval when kept", (np.abs(yy[kk]) <= 1.96).mean().round(4))
print("window", v)

BLUE, RED, GREY = "#3b6ea5", "#c44e52", "#c4c4c4"
fig, ax = plt.subplots(1, 2, figsize=(9.6, 4.0), sharey=True)
for a in ax:
    a.axhspan(-C, C, color=BLUE, alpha=0.13, lw=0)
    for s in (-C, C):
        a.axhline(s, color="k", ls="--", lw=0.9)
    a.scatter(y[~k], b[~k], s=5, color=GREY, lw=0, label="dropped")
    a.set_xlim(-4.2, 3.6); a.set_ylim(-2.2, 5.4)
    a.set_xlabel("estimated effect")
    a.text(3.5, C + 0.1, "$c$", ha="right"); a.text(3.5, -C - 0.42, "$-c$", ha="right")
ax[0].set_ylabel("estimated pre-trend")
ax[0].set_title("(a) Samples in which the cohort is kept", fontsize=11)
ax[1].set_title("(b) Values the estimate could have taken", fontsize=11)
ax[0].scatter(y[k], b[k], s=9, color=BLUE, marker="^", lw=0, label="kept")
ax[0].axvline(0, color="k", lw=1)
ax[0].axvline(mean_kept, color=RED, lw=1.6, ls="-.")
ax[0].text(0.1, -1.95, "truth", ha="left")
ax[0].text(mean_kept - 0.1, 4.0, "average\nwhen kept", color=RED, ha="right")
ax[0].legend(loc="upper left", frameon=False, fontsize=9, markerscale=1.8, handletextpad=0.2)
ax[1].scatter(y[k], b[k], s=9, color=BLUE, marker="^", lw=0, alpha=0.35)
g = np.array([-4.2, 3.6])
ax[1].plot(g, r + RHO * g, color="k", lw=1)
ax[1].plot(v, [-C, C], color=RED, lw=3)
for e, s in zip(v, (-C, C)):
    ax[1].plot([e, e], [-1.75, s], color=RED, ls=":", lw=1.2)
ax[1].annotate("", (v[0], -1.75), (v[1], -1.75), arrowprops=dict(arrowstyle="<->", color=RED, lw=1.4))
ax[1].text(v[1] + 0.12, -1.88, r"possible values, $\mathcal{V}$", color=RED)
ax[1].plot(YOBS, BOBS, "o", ms=8, mfc="w", mec="k", mew=1.8, zorder=5)
ax[1].annotate("observed", (YOBS, BOBS), (-3.6, 2.1), arrowprops=dict(arrowstyle="-", lw=0.8, shrinkB=5))
fig.tight_layout()
out = os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "figures", "selection_truncation.pdf")
fig.savefig(out); fig.savefig(os.environ.get("PNG", "/dev/null"), dpi=130, format="png")
