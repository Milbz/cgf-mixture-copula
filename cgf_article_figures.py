# ===== 11. Figures of the article (Figures 1-4) =====
# Needs Sections 1-5 (the fits). The error and p-values of Figure 3 and the simulation RMSEs of
# Figure 1 are the values printed in Sections 6 and 10 of this notebook and in cgf_estimation.ipynb.
import numpy as np, matplotlib.pyplot as plt
from matplotlib.lines import Line2D
plt.rcParams.update({"font.size": 9, "axes.labelsize": 9, "axes.titlesize": 9, "xtick.labelsize": 7, "ytick.labelsize": 7,
                     "legend.fontsize": 8, "legend.frameon": False, "axes.spines.top": False, "axes.spines.right": False,
                     "axes.titlelocation": "left", "pdf.fonttype": 42, "savefig.bbox": "tight", "savefig.dpi": 400})
W, FOCAL, BLUE, GREY = 5.0, "#c0392b", "#4a6fa5", "#8c8c8c"

# Figure 1: RMSE of the three estimators against n (cgf_estimation.ipynb, Table 3)
NS = np.array([250, 500, 1000, 3000, 5000])
RM = {"MPL": {"w1": [0.1494,0.1140,0.0843,0.0490,0.0395], "w2": [0.2074,0.1604,0.1252,0.0778,0.0629], "w3": [0.2210,0.1900,0.1526,0.0985,0.0821], "theta1": [3.9973,2.5481,0.6327,0.2889,0.2209], "theta2": [2.7573,0.8409,0.8153,0.1218,0.1010], "theta3": [11.2534,9.9619,8.0009,4.0138,3.1771],
              "rho_S": [0.0452,0.0321,0.0221,0.0137,0.0095], "lambda_L": [0.0956,0.0744,0.0552,0.0315,0.0249], "lambda_U": [0.1040,0.0794,0.0592,0.0350,0.0272]},
      "LS":  {"w1": [0.1710,0.1376,0.1017,0.0641,0.0507], "w2": [0.2245,0.1791,0.1368,0.0998,0.0767], "w3": [0.2307,0.2107,0.1722,0.1290,0.1018], "theta1": [1.1762,1.4038,0.7323,0.3963,0.3285], "theta2": [1.1592,0.3391,0.2504,0.1393,0.1162], "theta3": [8.6344,8.0554,5.6515,3.6957,2.0096],
              "rho_S": [0.0489,0.0339,0.0228,0.0139,0.0096], "lambda_L": [0.1105,0.0861,0.0651,0.0399,0.0322], "lambda_U": [0.1247,0.0948,0.0681,0.0445,0.0343]},
      "MM":  {"w1": [0.2311,0.1887,0.1517,0.1163,0.0902], "w2": [0.3439,0.2882,0.2434,0.1827,0.1485], "w3": [0.3898,0.3514,0.3114,0.2512,0.1969], "theta1": [6.2777,4.6231,3.2459,2.3122,0.7770], "theta2": [4.1276,3.5381,2.0365,0.8833,0.2111], "theta3": [17.1954,18.0325,16.6125,15.3603,12.4536],
              "rho_S": [0.0485,0.0338,0.0229,0.0140,0.0097], "lambda_L": [0.1526,0.1287,0.1046,0.0772,0.0625], "lambda_U": [0.1826,0.1542,0.1297,0.0968,0.0767]}}
LAB = {"w1": r"$w_1$", "w2": r"$w_2$", "w3": r"$w_3$", "theta1": r"$\theta_1$", "theta2": r"$\theta_2$", "theta3": r"$\theta_3$", "rho_S": r"$\rho_S$", "lambda_L": r"$\lambda_L$", "lambda_U": r"$\lambda_U$"}
STY = {"MPL": dict(color=FOCAL, marker="o", lw=1.6), "LS": dict(color=BLUE, marker="s", lw=1.1), "MM": dict(color=GREY, marker="^", lw=1.1)}
NAMES = {"MPL": "Max. pseudo-likelihood", "LS": "Least squares", "MM": "Method of moments"}
fig, axs = plt.subplots(3, 3, figsize=(W, 5.3), sharex=True)
for ax, q in zip(axs.flat, LAB):
    for m in ("MM", "LS", "MPL"):
        ax.plot(NS, RM[m][q], ms=3.5, label=NAMES[m], **STY[m])
    ax.plot(NS, RM["MPL"][q][0] * np.sqrt(250 / NS), ls="--", color="#bbbbbb", lw=0.8, zorder=0)
    ax.set_xscale("log"); ax.set_yscale("log")
    ax.set_xticks([250, 1000, 5000]); ax.set_xticklabels(["250", "1k", "5k"]); ax.minorticks_off()
    ax.set_title(LAB[q]); ax.margins(0.06)
    lo, hi = ax.get_ylim(); ticks = [t for t in (0.01, 0.02, 0.05, 0.1, 0.2, 0.5, 1, 2, 5, 10, 20) if lo <= t <= hi]
    ax.set_yticks(ticks); ax.set_yticklabels([f"{t:g}" for t in ticks])
for ax in axs[2]: ax.set_xlabel("Sample size $n$")
for ax in axs[:, 0]: ax.set_ylabel("RMSE")
h, l = axs[0, 0].get_legend_handles_labels()
fig.legend(h[::-1], l[::-1], loc="lower center", ncol=3, bbox_to_anchor=(0.5, 1.0))
fig.tight_layout(w_pad=0.6, h_pad=0.8); fig.savefig("fig_sim_rmse.pdf"); plt.show()

# Figure 2: pseudo-observations of the filtered residuals
fig, axs = plt.subplots(1, 2, figsize=(W, 2.65))
for ax, key, xl, yl, tt in ((axs[0], "DS1 peso per dollar", "PSEi", "USD/PHP", "Data set 1"),
                            (axs[1], "DS2 sectors", "Financials", "Property", "Data set 2")):
    uu, vv = U[key]
    ax.scatter(uu, vv, s=4 if key.startswith("DS2") else 7, color=BLUE, alpha=0.45, edgecolors="none")
    ax.set_xlim(0, 1); ax.set_ylim(0, 1); ax.set_aspect("equal")
    ax.set_xticks([0, 0.5, 1]); ax.set_yticks([0, 0.5, 1]); ax.set_xticklabels(["0", "0.5", "1"]); ax.set_yticklabels(["0", "0.5", "1"])
    ax.set_xlabel(rf"$\hat u$ ({xl})"); ax.set_ylabel(rf"$\hat v$ ({yl})")
    ax.set_title(f"{tt}: $\\hat\\tau={stats.kendalltau(uu, vv)[0]:.2f}$")
    for sp in ("top", "right"): ax.spines[sp].set_visible(True)
fig.tight_layout(w_pad=2.0); fig.savefig("fig_pseudo.pdf"); plt.show()

# Figure 3: error criteria (Sections 6 and 10; data set 1 in the peso-value orientation)
ORDER = ["Clayton", "Gumbel", "Frank", "Survival Clayton", "Survival Gumbel", "Gaussian", "Student t", "Clayton-Gumbel", "Clayton-Frank", "Gumbel-Frank", "CGF mixture"]
E = {"DS1": dict(rmse=[14.2793,10.5840,6.2657,13.3301,10.8899,7.2817,7.3108,8.0692,6.4436,6.3811,6.4843],
                 cv=[14.4155,10.6774,6.5090,13.3561,11.0523,7.4617,7.4908,8.3065,6.7185,6.6218,6.7615],
                 p=[0.0015,0.0195,0.7517,0.0005,0.0255,0.4451,0.3871,0.1444,0.6429,0.6349,0.5669], win="Frank"),
     "DS2": dict(rmse=[11.4233,10.2046,7.2257,17.6193,4.9539,4.7619,4.4000,3.2187,4.9678,7.3345,3.2019],
                 cv=[11.4276,10.2217,7.2515,17.6270,4.9736,4.8029,4.4386,3.2676,5.0265,7.3491,3.2638],
                 p=[0.0005,0.0005,0.0005,0.0005,0.0165,0.0175,0.0355,0.3092,0.0005,0.0005,0.2203], win="CGF mixture")}
yy = np.arange(len(ORDER))[::-1]
fig, axs = plt.subplots(1, 2, figsize=(4.55, 3.3), sharey=True)
for ax, ds, tt in ((axs[0], "DS1", "Data set 1"), (axs[1], "DS2", "Data set 2")):
    d = E[ds]
    for i, m in enumerate(ORDER):
        ok, win = d["p"][i] > 0.05, m == d["win"]
        col = FOCAL if win else (BLUE if ok else "#b0b0b0")
        ax.plot([d["rmse"][i], d["cv"][i]], [yy[i]] * 2, color=col, lw=0.8, zorder=1)
        ax.scatter(d["rmse"][i], yy[i], s=26 if win else 16, zorder=3, facecolors=col if ok else "white", edgecolors=col, linewidths=1.0)
        ax.scatter(d["cv"][i], yy[i], s=22 if win else 14, marker="D", zorder=3, facecolors="white", edgecolors=col, linewidths=1.0)
    ax.set_xscale("log"); ax.set_xticks([3, 5, 10, 15]); ax.set_xticklabels(["3", "5", "10", "15"]); ax.minorticks_off()
    ax.set_xlabel(r"Error $\times10^{3}$ (lower = better)"); ax.set_title(tt); ax.margins(x=0.06)
axs[0].set_yticks(yy); axs[0].set_yticklabels([o.replace("-", "–").replace("Student t", "Student $t$").replace("Survival", "Surv.") for o in ORDER])
hand = [Line2D([], [], marker="o", ls="", mfc=BLUE, mec=BLUE, ms=4.5, label="RMSE, retained"),
        Line2D([], [], marker="o", ls="", mfc="white", mec="#b0b0b0", ms=4.5, label="RMSE, rejected"),
        Line2D([], [], marker="D", ls="", mfc="white", mec=BLUE, ms=4, label="CV-RMSE"),
        Line2D([], [], marker="o", ls="", mfc=FOCAL, mec=FOCAL, ms=5, label="Selected")]
fig.legend(handles=hand, loc="lower center", ncol=4, bbox_to_anchor=(0.5, -0.01), handletextpad=0.2, columnspacing=0.8)
fig.tight_layout(w_pad=0.6, rect=(0, 0.07, 1, 1)); fig.savefig("fig_errors.pdf"); plt.show()

# Figure 4: empirical and fitted tail ratios, data set 2
uu, vv = U["DS2 sectors"]; t = np.linspace(0.02, 0.5, 49)
emp_L = np.array([np.mean((uu <= s) & (vv <= s)) / s for s in t])
emp_U = np.array([np.mean((uu > 1 - s) & (vv > 1 - s)) / s for s in t])
fig, axs = plt.subplots(1, 2, figsize=(W, 2.75), sharey=True)
for ax, side in zip(axs, ("L", "U")):
    ax.scatter(t, emp_L if side == "L" else emp_U, s=9, color="black", zorder=3, label="Empirical", edgecolors="none")
    for name, col, lw, ls in (("CGF mixture", FOCAL, 1.8, "-"), ("Student t", BLUE, 1.1, "--"), ("Gaussian", GREY, 1.1, ":")):
        f = FITS["DS2 sectors"][name]
        y = model_cdf(f, t, t) / t if side == "L" else (2 * t - 1 + model_cdf(f, 1 - t, 1 - t)) / t
        ax.plot(t, y, color=col, lw=lw, ls=ls, label=name.replace("Student t", "Student $t$"))
    lam = FITS["DS2 sectors"]["CGF mixture"]["lamL" if side == "L" else "lamU"]
    ax.axhline(lam, color=FOCAL, lw=0.7, ls=":", zorder=0)
    ax.text(0.5, lam - 0.015, rf"CGF $\lambda_{side}={lam:.2f}$", color=FOCAL, ha="right", va="top", fontsize=7)
    ax.set_xlabel("$t$"); ax.margins(x=0.03)
    ax.set_title("Lower tail: $C(t,t)/t$" if side == "L" else r"Upper tail: $\hat C(t,t)/t$")
axs[0].set_ylabel("Tail ratio"); axs[0].set_ylim(0, 0.75)
h, l = axs[0].get_legend_handles_labels()
fig.legend(h, l, loc="lower center", ncol=4, bbox_to_anchor=(0.5, -0.01))
fig.tight_layout(w_pad=1.0, rect=(0, 0.08, 1, 1)); fig.savefig("fig_tails.pdf"); plt.show()
