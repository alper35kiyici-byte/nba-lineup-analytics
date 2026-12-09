import os
import pandas as pd
import matplotlib.pyplot as plt
import streamlit as st

st.set_page_config(page_title="NBA Lineup & Alperen Şengün Analytics", layout="wide")

BASE_DIR = os.path.dirname(__file__)
df = pd.read_csv(os.path.join(BASE_DIR, "rockets_lineups_raw.csv"))

df["eFG%"] = ((df["FGM"] + 0.5 * df["FG3M"]) / df["FGA"].replace(0, pd.NA)) * 100
df["TOV%"] = (df["TOV"] / (df["FGA"] + 0.44 * df["FTA"] + df["TOV"]).replace(0, pd.NA)) * 100
df["FTr"] = df["FTA"] / df["FGA"].replace(0, pd.NA)
df["PM_per_Min"] = df["PLUS_MINUS"] / df["MIN"].replace(0, pd.NA)

st.title("Houston Rockets — Lineup & Alperen Şengün Analytics")
st.caption("NBA 5-man lineup verimliliği, Four Factors (eFG%, TOV%, FTr) ve Alperen Şengün On/Off etki analizi.")

min_minutes = st.slider("Minimum Birlikte Oynama Süresi (Dakika)", 10, 100, 40, 5)
df_filt = df[df["MIN"] >= min_minutes].copy()

# Alperen Şengün On/Off Analizi
sengun_on = df_filt[df_filt["GROUP_NAME"].str.contains("Sengun", case=False, na=False)]
sengun_off = df_filt[~df_filt["GROUP_NAME"].str.contains("Sengun", case=False, na=False)]

c1, c2, c3, c4 = st.columns(4)
c1.metric("Toplam Beşli (Min >= " + str(min_minutes) + ")", len(df_filt))
c2.metric("Şengün SAHADA (Ort. PM/Dk)", f"{sengun_on['PM_per_Min'].mean():+.2f}" if len(sengun_on) else "N/A")
c3.metric("Şengün KENARDA (Ort. PM/Dk)", f"{sengun_off['PM_per_Min'].mean():+.2f}" if len(sengun_off) else "N/A")
c4.metric("Şengün SAHADA (Ort. eFG%)", f"%{sengun_on['eFG%'].mean():.1f}" if len(sengun_on) else "N/A")

tab1, tab2 = st.tabs(["Beşli Verimliliği Grafiği", "Alperen Şengün On/Off & Tablo"])

with tab1:
    plot_df = df_filt.sort_values("PM_per_Min", ascending=True)
    if len(plot_df) > 0:
        short_names = [" - ".join([p.split()[-1] for p in n.split(" - ")]) for n in plot_df["GROUP_NAME"]]
        colors = ["#CE1141" if v >= 0 else "#4A5568" for v in plot_df["PM_per_Min"]]
        fig, ax = plt.subplots(figsize=(11, max(5.5, len(plot_df) * 0.42)))
        bars = ax.barh(short_names, plot_df["PM_per_Min"], color=colors, height=0.65)
        ax.axvline(0, color="black", linewidth=0.9, linestyle="--")
        ax.set_title(f"Houston Rockets Beşli Verimliliği (Min >= {min_minutes} Dk)", fontweight="bold")
        ax.set_xlabel("Dakika Başına +/- (PM/Min)")
        ax.grid(axis="x", linestyle=":", alpha=0.6)
        min_v, max_v = plot_df["PM_per_Min"].min(), plot_df["PM_per_Min"].max()
        ax.set_xlim(min_v - 0.35, max_v + 0.35)
        for bar, (_, row) in zip(bars, plot_df.iterrows()):
            xv = bar.get_width()
            ax.text(xv + (0.015 if xv >= 0 else -0.015), bar.get_y() + bar.get_height() / 2, f"{xv:+.2f} (eFG: %{row['eFG%']:.1f})", va="center", ha="left" if xv >= 0 else "right", fontsize=8.5)
        plt.tight_layout()
        st.pyplot(fig)
        plt.close(fig)
    else:
        st.warning("Bu dakika filtresine uyan beşli bulunamadı.")

with tab2:
    cols = ["GROUP_NAME", "GP", "MIN", "PLUS_MINUS", "PM_per_Min", "eFG%", "TOV%", "FTr"]
    st.subheader("Alperen Şengün'lü Beşliler")
    st.dataframe(sengun_on[cols].sort_values("PM_per_Min", ascending=False), use_container_width=True, hide_index=True)
    st.subheader("Alperen Şengün'süz Beşliler")
    st.dataframe(sengun_off[cols].sort_values("PM_per_Min", ascending=False), use_container_width=True, hide_index=True)
