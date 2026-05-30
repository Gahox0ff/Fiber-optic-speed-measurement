import matplotlib.pyplot as plt
import numpy as np

data = {
    "200 MB":  {"segundos": 18.31,  "mbps": 91.6},
    "400 MB":  {"segundos": 35.41,  "mbps": 94.8},
    "600 MB":  {"segundos": 53.18,  "mbps": 94.6},
    "800 MB":  {"segundos": 70.84,  "mbps": 94.7},
    "1000 MB": {"segundos": 91.07,  "mbps": 92.1},
}

colores = ["#378ADD", "#1D9E75", "#BA7517", "#D4537E", "#534AB7"]

nombres  = list(data.keys())
segundos = [data[n]["segundos"] for n in nombres]
x        = np.arange(len(nombres))

fig, ax = plt.subplots(figsize=(10, 6), facecolor="#FAFAFA")
ax.set_facecolor("#FAFAFA")

barras = ax.bar(x, segundos, width=0.5, color=colores, alpha=0.9, zorder=3)

for bar, seg, nombre in zip(barras, segundos, nombres):
    mbps = data[nombre]["mbps"]
    ax.text(bar.get_x() + bar.get_width() / 2,
            bar.get_height() + 0.8,
            f"{seg:.1f} s\n{mbps} Mbps",
            ha="center", va="bottom",
            fontsize=9, color="#2C2C2A", fontweight="bold")

ax.set_xticks(x)
ax.set_xticklabels(nombres, fontsize=11, color="#444441")
ax.set_ylabel("Tiempo de transferencia (segundos)", fontsize=11, color="#444441")
ax.set_xlabel("Tamaño del archivo", fontsize=11, color="#444441")
ax.set_title("Tiempo de transferencia por tamaño de archivo — Iperf3", fontsize=12, color="#2C2C2A", pad=15)
ax.set_ylim(0, 105)
ax.grid(True, axis="y", linestyle="--", linewidth=0.5, color="#D3D1C7", alpha=0.7)
ax.spines["top"].set_visible(False)
ax.spines["right"].set_visible(False)
ax.spines["left"].set_color("#D3D1C7")
ax.spines["bottom"].set_color("#D3D1C7")
ax.tick_params(colors="#888780")

plt.tight_layout()
plt.savefig("grafica2_barras.png", dpi=150, bbox_inches="tight", facecolor="#FAFAFA")
plt.show()
print("Guardada como grafica2_barras.png")