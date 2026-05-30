import matplotlib.pyplot as plt
import numpy as np

data = [
    {"nombre": "AUTOAPRENDIZAJE.pdf",       "bytes": 2_299_829,       "segundos": 1},
    {"nombre": "BGP_IPv4-IPv6.zip",          "bytes": 151_336_687,     "segundos": 28},
    {"nombre": "Downloads.rar",              "bytes": 466_882_871,     "segundos": 39},
    {"nombre": "IOS GNS3.rar",              "bytes": 777_259_806,     "segundos": 65},
    {"nombre": "Banda Dificil.rar",          "bytes": 3_157_364_649,   "segundos": 266},
]

colores = ["#378ADD", "#1D9E75", "#BA7517", "#D4537E", "#534AB7"]

nombres  = [d["nombre"]   for d in data]
segundos = [d["segundos"] for d in data]
mbps     = [round((d["bytes"] * 8) / d["segundos"] / 1_000_000, 1) for d in data]
mb       = [round(d["bytes"] / 1_000_000, 2) for d in data]

x = np.arange(len(data))

fig, ax = plt.subplots(figsize=(12, 6), facecolor="#FAFAFA")
ax.set_facecolor("#FAFAFA")

barras = ax.bar(x, segundos, width=0.5, color=colores, alpha=0.9, zorder=3)

for bar, seg, speed, size in zip(barras, segundos, mbps, mb):
    ax.text(bar.get_x() + bar.get_width() / 2,
            bar.get_height() + 3,
            f"{seg} s\n{size} MB\n{speed} Mbps",
            ha="center", va="bottom",
            fontsize=8.5, color="#2C2C2A", fontweight="bold", linespacing=1.5)

ax.set_xticks(x)
ax.set_xticklabels(nombres, fontsize=9.5, color="#444441", rotation=10, ha="right")
ax.set_ylabel("Tiempo de transferencia (segundos)", fontsize=11, color="#444441")
ax.set_xlabel("Archivo", fontsize=11, color="#444441")
ax.set_title("Tiempo de transferencia por archivo — FTP (FileZilla)", fontsize=12, color="#2C2C2A", pad=15)
ax.set_ylim(0, max(segundos) * 1.25)
ax.grid(True, axis="y", linestyle="--", linewidth=0.5, color="#D3D1C7", alpha=0.7)
ax.spines["top"].set_visible(False)
ax.spines["right"].set_visible(False)
ax.spines["left"].set_color("#D3D1C7")
ax.spines["bottom"].set_color("#D3D1C7")
ax.tick_params(colors="#888780")

plt.tight_layout()
plt.savefig("grafica3_filezilla.png", dpi=150, bbox_inches="tight", facecolor="#FAFAFA")
plt.show()
print("Guardada como grafica3_filezilla.png")