import matplotlib.pyplot as plt
import matplotlib.patches as mpatches
import numpy as np

paquetes = ["1k", "2k", "4k", "8k", "16k", "32k"]
tx_kb = [11361.77, 11472.4, 11423.9, 11579.45, 11575.68, 11613.96]
rx_kb = [11323.53, 11308.91, 11531.87, 11527.76, 11528.21, 11566.69]

tx_mbps = [round(v * 8 / 1000, 1) for v in tx_kb]
rx_mbps = [round(v * 8 / 1000, 1) for v in rx_kb]

x = np.arange(len(paquetes))

fig, ax = plt.subplots(figsize=(11, 6), facecolor="#FAFAFA")
ax.set_facecolor("#FAFAFA")

ax.plot(x, tx_mbps, color="#378ADD", linewidth=2, marker="o", markersize=7, label="TX ↑ (envío)", zorder=3)
ax.plot(x, rx_mbps, color="#1D9E75", linewidth=2, marker="s", markersize=7, label="RX ↓ (recepción)", zorder=3)

for i, (t, r) in enumerate(zip(tx_mbps, rx_mbps)):
    ax.annotate(f"{t}", xy=(i, t), xytext=(0, 8), textcoords="offset points",
                ha="center", fontsize=8, color="#378ADD", fontweight="bold")
    ax.annotate(f"{r}", xy=(i, r), xytext=(0, -14), textcoords="offset points",
                ha="center", fontsize=8, color="#1D9E75", fontweight="bold")

ax.axhline(y=100, color="#888780", linewidth=1, linestyle="--", alpha=0.6)

prom_tx = round(np.mean(tx_mbps), 1)
prom_rx = round(np.mean(rx_mbps), 1)
ax.axhline(y=prom_tx, color="#378ADD", linewidth=0.8, linestyle=":", alpha=0.5)
ax.axhline(y=prom_rx, color="#1D9E75", linewidth=0.8, linestyle=":", alpha=0.5)

ax.set_xticks(x)
ax.set_xticklabels(paquetes, fontsize=11, color="#444441")
ax.set_xlabel("Tamaño de paquete", fontsize=11, color="#444441")
ax.set_ylabel("Velocidad (Mbits/sec)", fontsize=11, color="#444441")
ax.set_title("Velocidad TX y RX por tamaño de paquete — NetIO", fontsize=12, color="#2C2C2A", pad=15)
ax.set_ylim(88, 96)
ax.grid(True, linestyle="--", linewidth=0.5, color="#D3D1C7", alpha=0.7)
ax.spines["top"].set_visible(False)
ax.spines["right"].set_visible(False)
ax.spines["left"].set_color("#D3D1C7")
ax.spines["bottom"].set_color("#D3D1C7")
ax.tick_params(colors="#888780")

parches = [
    mpatches.Patch(color="#378ADD", label=f"TX ↑ (envío) — prom. {prom_tx} Mbps"),
    mpatches.Patch(color="#1D9E75", label=f"RX ↓ (recepción) — prom. {prom_rx} Mbps"),
    mpatches.Patch(color="#888780", label="Límite teórico 100 Mbps"),
]
ax.legend(handles=parches, fontsize=9, framealpha=0.8, edgecolor="#D3D1C7")

plt.tight_layout()
plt.savefig("grafica6_netio_lineas.png", dpi=150, bbox_inches="tight", facecolor="#FAFAFA")
plt.show()
print("Guardada como grafica6_netio_lineas.png")