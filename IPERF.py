import matplotlib.pyplot as plt
import matplotlib.patches as mpatches
import numpy as np

data = {
    "200 MB": [94.9,93.6,74.3,85.0,94.2,92.0,81.9,92.4,94.9,94.8,94.7,94.8,94.4,94.2,90.3,93.7,93.2,94.8,94.9],
    "400 MB": [95.4,94.4,94.8,94.3,95.2,94.6,93.9,94.9,94.7,94.7,95.0,94.5,95.2,94.5,94.6,94.9,94.9,94.4,95.2,94.9,94.8,94.3,95.2,94.8,94.7,94.4,94.8,95.3,94.8,94.8,94.6,94.8,94.5,94.7,94.9,94.9],
    "600 MB": [95.6,94.7,94.5,95.2,94.8,94.8,94.6,94.9,94.7,94.8,94.8,94.8,94.8,94.8,94.8,94.9,94.8,94.6,94.3,94.9,93.7,94.5,93.6,94.6,95.1,94.3,94.1,95.0,94.5,94.5,94.7,94.7,94.2,95.0,94.4,95.0,94.4,94.8,94.7,94.9,94.6,94.4,94.2,95.0,94.5,95.0,94.4,94.8,94.7,94.9,94.6,94.4,94.6,94.3],
    "800 MB": [94.4,94.8,94.8,94.9,94.7,94.8,94.7,95.0,94.9,94.8,94.7,94.8,94.9,94.5,94.8,94.9,94.3,94.8,94.2,94.4,94.5,94.6,95.2,94.5,95.1,94.7,94.7,94.8,94.9,94.8,94.8,94.8,94.9,94.7,94.9,94.7,94.8,94.4,94.2,95.0,94.8,94.9,94.8,94.8,94.9,94.8,94.4,95.3,94.8,94.7,94.9,94.8,94.0,94.8,94.4,95.3,94.6,94.6,94.3,94.8,94.8,94.6,94.8,94.6,95.1,94.2,95.3,94.7,94.7,95.0,94.4],
    "1000 MB":[94.7,94.8,94.6,95.1,94.7,92.1,94.3,91.4,93.3,89.4,94.0,89.2,90.8,90.3,92.6,93.7,92.5,92.9,90.1,91.4,93.7,94.3,95.3,94.7,92.2,92.7,94.7,90.0,90.6,90.7,90.4,94.4,95.1,90.8,84.7,89.5,85.6,92.1,84.6,92.3,88.5,94.3,92.4,78.9,89.6,91.8,94.8,91.9,90.5,92.7,89.2,94.0,91.7,91.8,82.8,80.9,92.2,91.7,94.9,83.6,86.3,91.2,94.5,95.3,87.8,86.2,91.8,92.0,94.6,94.4,95.0,94.7,94.5,94.5,94.9,94.7,94.7,94.8,94.8,94.8,94.4,94.1,94.9,94.7,94.9,94.8,94.5,94.8,94.5,94.7,94.8],
}

colores = {
    "200 MB":  "#378ADD",
    "400 MB":  "#1D9E75",
    "600 MB":  "#BA7517",
    "800 MB":  "#D4537E",
    "1000 MB": "#534AB7",
}

fig, ax = plt.subplots(figsize=(14, 6), facecolor="#FAFAFA")
ax.set_facecolor("#FAFAFA")

for nombre, valores in data.items():
    tiempos = list(range(1, len(valores) + 1))
    ax.plot(tiempos, valores, color=colores[nombre], linewidth=1.5, alpha=0.9)
    promedio = np.mean(valores)
    ax.annotate(
        f"{promedio:.1f}",
        xy=(len(valores), valores[-1]),
        xytext=(5, 0),
        textcoords="offset points",
        color=colores[nombre],
        fontsize=8, va="center", fontweight="bold",
    )

ax.axhline(y=100, color="#888780", linewidth=1, linestyle="--", alpha=0.6)
ax.set_xlim(left=1)
ax.set_ylim(70, 102)
ax.set_xlabel("Tiempo (segundos)", fontsize=11, color="#444441")
ax.set_ylabel("Velocidad (Mbits/sec)", fontsize=11, color="#444441")
ax.set_title("Velocidad por segundo — Iperf3", fontsize=12, color="#2C2C2A", pad=15)
ax.grid(True, linestyle="--", linewidth=0.5, color="#D3D1C7", alpha=0.7)
ax.spines["top"].set_visible(False)
ax.spines["right"].set_visible(False)
ax.spines["left"].set_color("#D3D1C7")
ax.spines["bottom"].set_color("#D3D1C7")
ax.tick_params(colors="#888780")

parches = [mpatches.Patch(color=c, label=n) for n, c in colores.items()]
parches.append(mpatches.Patch(color="#888780", label="Límite teórico 100 Mbps"))
ax.legend(handles=parches, loc="lower right", fontsize=9, framealpha=0.8, edgecolor="#D3D1C7")

plt.tight_layout()
plt.savefig("grafica1_lineas.png", dpi=150, bbox_inches="tight", facecolor="#FAFAFA")
plt.show()
print("Guardada como grafica1_lineas.png")