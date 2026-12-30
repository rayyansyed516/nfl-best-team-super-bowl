"""Draws the two charts in the README."""
import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt

from ratings import NOW, RANK, champion

BLUE, GRAY, ORANGE = "#2f55d4", "#c3c7d1", "#d9730d"
plt.rcParams.update({"font.size": 11, "axes.spines.top": False, "axes.spines.right": False})

years = list(RANK)
fig, ax = plt.subplots(figsize=(10, 4.6))
ax.bar(years, [RANK[y] for y in years], color=[BLUE if RANK[y] == 1 else GRAY for y in years])
for y in years:
    ax.text(y, RANK[y] + 0.2, champion(y), ha="center", fontsize=8.5)
ax.set_title("The top-rated team won 7 of 27 Super Bowls", loc="left", fontweight="bold", pad=14)
ax.set_ylabel("Champion's rating rank (1 = best)")
ax.set_xlabel("Season (blue = the champion was rated No. 1)")
ax.set_xticks(range(1999, 2026, 2))
fig.tight_layout()
fig.savefig("images/champions.png", dpi=160)

fig, ax = plt.subplots(figsize=(10, 7.2))
r = NOW.sort_values()
ax.barh(r.index, r.values, color=[ORANGE if t == "SEA" else BLUE if v > 0 else GRAY for t, v in r.items()])
ax.axvline(0, color="#333", lw=1)
ax.set_title("2026 ratings through Dec 27 (Seattle in orange)", loc="left", fontweight="bold", pad=14)
ax.set_xlabel("Points better or worse than an average team")
ax.tick_params(axis="y", labelsize=9)
fig.tight_layout()
fig.savefig("images/ratings_2026.png", dpi=160)
