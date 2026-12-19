"""Rigenera i due grafici da risultati.csv con Matplotlib."""
import csv
from pathlib import Path

import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
from matplotlib.ticker import PercentFormatter

folder = Path(__file__).parent
with open(folder / "risultati.csv", encoding="utf-8") as file:
    rows = {(r["confronto"], r["metrica"]): r for r in csv.DictReader(file)}

ink, teal, red, grey = "#172943", "#00776B", "#BD4029", "#51647C"
plt.rcParams.update({"font.size": 12, "text.color": ink, "ytick.color": grey, "xtick.color": grey,
                     "axes.spines.top": False, "axes.spines.bottom": False,
                     "axes.spines.left": False, "axes.spines.right": False,
                     "xtick.major.size": 0, "ytick.major.size": 0})


def frame(title, subtitle):
    fig, ax = plt.subplots(figsize=(10, 4))
    fig.subplots_adjust(left=.085, right=.965, bottom=.16, top=.74)
    fig.text(.045, .89, title, size=17, weight="bold")
    fig.text(.045, .805, subtitle, color=grey)
    return fig, ax


fig, ax = frame("Le vittorie calano nell’ultima partita prima della pausa",
                "1.498 pause di almeno 72 ore nel Cammino · 1.335 giocatori con cinque partite per lato")
positions = [-5, -4, -3, -2, -1, 1, 2, 3, 4, 5]
rates = [float(rows[f"finestra_{i:+}", "win"]["test"]) for i in positions]
base = float(rows["finestra_+1", "win"]["base"])
ax.axvspan(-.65, .65, color="#EEF2F6")
ax.text(0, .607, "Pausa", color=grey, ha="center")
ax.axhline(base, ls="--", color=grey, lw=1.1)
for sl, color in [(slice(0, 5), ink), (slice(5, 10), teal)]:
    ax.plot(positions[sl], rates[sl], "o-", color=color, lw=2.4, ms=7)
for x, y in zip(positions, rates):
    ax.text(x, y + (.012 if x in (-5, -4, -2, 1, 5) else -.018), f"{100*y:.1f}%".replace(".", ","), ha="center",
            color=teal if x > 0 else ink, weight="bold" if abs(x) == 1 else "normal")
ax.set_xticks(positions, [f"{i:+}" for i in positions])
ax.set_yticks([.55, .60, .65, .70])
ax.yaxis.set_major_formatter(PercentFormatter(1, decimals=0))
ax.set_ylim(.54, .70)
fig.text(.5, .025, "La linea tratteggiata indica la media dalla partita −5 alla −2 (64,4%).",
         ha="center", size=10, color=grey)
fig.savefig(folder / "pause.png", dpi=150)

fig, ax = frame("Dopo le sconfitte si incontrano più presunti bot",
                "Dopo almeno due sconfitte rispetto ad almeno due vittorie · differenza in punti percentuali")
ax.axvline(0, color=grey, lw=1)
for prefix, metric, offset, color, label in [
    ("serie_tutti", "bot", .23, teal, "Presunti bot"),
    ("serie_bot", "win", 0, ink, "Vittorie contro presunti bot"),
    ("simulazione", "win", -.23, red, "Vittorie simulate a difficoltà fissa"),
]:
    for j, width in enumerate([200, 100, 50]):
        row = rows[f"{prefix}_{width}", metric]
        val, upper = [float(row[k])*100 for k in ("differenza", "ic95_max")]
        y = 2 - j + offset
        ax.errorbar(val, y, xerr=upper-val, fmt="o", color=color, lw=2, capsize=3,
                    label=label if j == 0 else None)
        ax.text(upper + (2.95 if -5 < val < 0 else .8), y, f"{val:+.1f}".replace(".", ","), va="center", color=color, size=10)
ax.set_yticks([2, 1, 0], ["200 trofei", "100 trofei", "50 trofei"])
ax.set_xlim(-24, 28)
ax.set_ylim(-.5, 2.5)
ax.legend(loc="upper center", bbox_to_anchor=(.5, -.14), ncol=3, frameon=False, fontsize=10)
fig.subplots_adjust(left=.14, right=.975, bottom=.21)
fig.savefig(folder / "serie.png", dpi=150)
