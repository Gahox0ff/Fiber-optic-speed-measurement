import matplotlib.pyplot as plt
import numpy as np

paquetes = ["1k", "2k", "4k", "8k", "16k", "32k"]
tx = [11361.77, 11472.4, 11423.9, 11579.45, 11575.68, 11613.96]
rx = [11323.53, 11308.91, 11531.87, 11527.76, 11528.21, 11566.69]

tx_mbps = [round(v * 8 / 1000, 1) for v in tx]
rx_mbps = [round(v * 8 / 1000, 1) for v in rx]

x     = np.arange(len(paquetes))
ancho = 0.35

fig, ax = plt.subplots(figsize=(11, 6), facecolor="#FAFAFA")
ax.set_facecolor("#FAFAFA")

barras_tx = ax.bar(x - ancho/2, tx_mbps, width=ancho, color="#378ADD", alpha=0.9, label="TX ↑ (envío)", zorder=3)
barras_rx = ax.bar(x + ancho/2, rx_mbps, width=ancho, color="#1D9E75", alpha=0.9, label="RX ↓ (recepción)", zorder=3)

for bar, val in zip(barras_tx, tx_mbps):
    ax.text(bar.get_x() + bar.get_width()/2, bar.get_height() + 0.1,
            f"{val}", ha="center", va="bottom", fontsize=8, color="#2C2C2A", fontweight="bold")

for bar, val in zip(barras_rx, rx_mbps):
    ax.text(bar.get_x() + bar.get_width()/2, bar.get_height() + 0.1,
            f"{val}", ha="center", va="bottom", fontsize=8, color="#2C2C2A", fontweight="bold")

ax.axhline(y=100, color="#888780", linewidth=1, linestyle="--", alpha=0.6, label="Límite teórico 100 Mbps")
ax.set_xticks(x)
ax.set_xticklabels(paquetes, fontsize=11, color="#444441")
ax.set_xlabel("Tamaño de paquete", fontsize=11, color="#444441")
ax.set_ylabel("Velocidad (Mbits/sec)", fontsize=11, color="#444441")
ax.set_title("Velocidad TX y RX por tamaño de paquete — NetIO", fontsize=12, color="#2C2C2A", pad=15)
ax.set_ylim(88, 96)
ax.grid(True, axis="y", linestyle="--", linewidth=0.5, color="#D3D1C7", alpha=0.7)
ax.spines["top"].set_visible(False)
ax.spines["right"].set_visible(False)
ax.spines["left"].set_color("#D3D1C7")
ax.spines["bottom"].set_color("#D3D1C7")
ax.tick_params(colors="#888780")
ax.legend(fontsize=9, framealpha=0.8, edgecolor="#D3D1C7")

plt.tight_layout()
plt.savefig("grafica5_netio_barras.png", dpi=150, bbox_inches="tight", facecolor="#FAFAFA")
plt.show()
print("Guardada como grafica5_netio_barras.png")