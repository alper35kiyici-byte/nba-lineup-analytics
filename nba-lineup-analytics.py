import pandas as pd
import matplotlib.pyplot as plt

# 1. Yerel CSV dosyasından gerçek Rockets verisini oku
df = pd.read_csv("rockets_lineups_raw.csv")

# 2. Gürültüyü azaltmak için en az 40 dakika birlikte oynamış beşlileri filtrele
df_filtered = df[df["MIN"] >= 40].copy()

# 3. Kulüp seviyesinde metrikleri hesapla
df_filtered["eFG%"] = ((df_filtered["FGM"] + 0.5 * df_filtered["FG3M"]) / df_filtered["FGA"]) * 100
df_filtered["TOV%"] = (df_filtered["TOV"] / (df_filtered["FGA"] + 0.44 * df_filtered["FTA"] + df_filtered["TOV"])) * 100
df_filtered["FTr"] = df_filtered["FTA"] / df_filtered["FGA"]
df_filtered["PM_per_Min"] = df_filtered["PLUS_MINUS"] / df_filtered["MIN"]

# Konsol tablosu için büyükten küçüğe sırala
df_sorted_desc = df_filtered.sort_values(by="PM_per_Min", ascending=False)
cols = ["GROUP_NAME", "GP", "MIN", "PLUS_MINUS", "PM_per_Min", "eFG%", "TOV%", "FTr"]
print(df_sorted_desc[cols].to_string(index=False, float_format=lambda x: f"{x:.2f}"))

# Grafik için küçükten büyüğe sırala (üstte en yüksek değer görünür)
plot_df = df_filtered.sort_values(by="PM_per_Min", ascending=True)
short_names = [
    " - ".join([p.split()[-1] for p in name.split(" - ")])
    for name in plot_df["GROUP_NAME"]
]
colors = ["#CE1141" if val >= 0 else "#4A5568" for val in plot_df["PM_per_Min"]]

fig_height = max(6.5, len(plot_df) * 0.42)
fig, ax = plt.subplots(figsize=(12, fig_height))
bars = ax.barh(short_names, plot_df["PM_per_Min"], color=colors, height=0.65)
ax.axvline(0, color="black", linewidth=0.9, linestyle="--")

ax.set_title(
    "Houston Rockets Beşli Verimliliği (Min >= 40 Dk | Dakika Başına +/-)",
    fontsize=12.5,
    fontweight="bold",
    pad=12,
)
ax.set_xlabel("Dakika Başına Artı/Eksi (Plus-Minus / Min)")
ax.grid(axis="x", linestyle=":", alpha=0.6)

# Etiketlerin taşmaması için yatay eksen sınırlarını genişlet
min_val = plot_df["PM_per_Min"].min()
max_val = plot_df["PM_per_Min"].max()
ax.set_xlim(min_val - 0.35, max_val + 0.35)

for bar, (_, row) in zip(bars, plot_df.iterrows()):
    x_val = bar.get_width()
    if x_val >= 0:
        x_pos = x_val + 0.015
        ha = "left"
    else:
        x_pos = x_val - 0.015
        ha = "right"

    ax.text(
        x_pos,
        bar.get_y() + bar.get_height() / 2,
        f"{x_val:+.2f} (eFG: %{row['eFG%']:.1f})",
        va="center",
        ha=ha,
        fontsize=8.5,
    )

plt.tight_layout()
plt.savefig("rockets_lineup_efficiency.png", dpi=300)
plt.show()