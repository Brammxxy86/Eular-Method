"""Simulator PDB Indonesia: Model Solow + Metode Euler (Streamlit)."""
import matplotlib.pyplot as plt
import numpy as np
import pandas as pd
import streamlit as st

from model import cari_parameter, metrik, simulasi

st.set_page_config(page_title="Simulator Solow - Euler", layout="wide")


@st.cache_data
def muat_data():
    return pd.read_csv("dataset.csv")


@st.cache_data
def g_optimal(tahun, asli):
    return cari_parameter(tahun, asli)[1]


data = muat_data()
tahun = data["Year"].values
asli = data["GDP_Miliar_USD"].values

st.title("Simulasi Pertumbuhan Ekonomi Indonesia")
st.write("Model Solow sederhana diselesaikan dengan **Metode Euler**.")
st.latex(r"\frac{dK}{dt}=sY-\delta K,\qquad Y=A_0e^{gt}K^{\alpha}")

# --- Input parameter ---
st.sidebar.header("Parameter")
s = st.sidebar.slider("Tingkat tabungan/investasi (s)", 0.10, 0.50, 0.32, 0.01)
alpha = st.sidebar.slider("Elastisitas modal (alpha)", 0.20, 0.60, 0.35, 0.01)
delta = st.sidebar.slider("Laju depresiasi (delta)", 0.01, 0.15, 0.05, 0.005, format="%.3f")
g = st.sidebar.slider("Laju teknologi (g)", 0.0, 0.15, g_optimal(tahun, asli), 0.001, format="%.3f")
kappa = st.sidebar.slider("Rasio modal awal K0/Y0", 1.0, 5.0, 2.5, 0.1)
h = st.sidebar.select_slider("Step size h (tahun)", [0.05, 0.1, 0.25, 0.5, 1.0, 2.0, 5.0], value=0.1)
prediksi_tambahan = st.sidebar.slider("Prediksi ke depan (tahun)", 0, 20, 5)

# --- Simulasi ---
x = tahun - tahun[0]
t, K, Y = simulasi(asli[0], x[-1] + prediksi_tambahan, h, s, alpha, delta, g, kappa)
mse, rmse, mape = metrik(asli, np.interp(x, t, Y))

# --- Metrik error ---
c1, c2, c3 = st.columns(3)
c1.metric("MSE (miliar USD²)", f"{mse:,.0f}")
c2.metric("RMSE (miliar USD)", f"{rmse:,.1f}")
c3.metric("MAPE", f"{mape:.2f}%")

# --- Grafik: data asli vs simulasi ---
fig, ax = plt.subplots(figsize=(10, 4.5))
ax.plot(tahun, asli, "o-", label="Data asli")
ax.plot(tahun[0] + t, Y, "--", label=f"Simulasi Euler (h={h})")
ax.set_xlabel("Tahun")
ax.set_ylabel("PDB (miliar USD, harga berlaku)")
ax.legend()
ax.grid(alpha=0.3)
st.pyplot(fig)

with st.expander("Tabel hasil pada titik tahun"):
    xs = np.arange(0, x[-1] + prediksi_tambahan + 1)
    tabel = pd.DataFrame({"Tahun": tahun[0] + xs, "Simulasi": np.interp(xs, t, Y)})
    st.dataframe(tabel.merge(data, how="left", left_on="Tahun", right_on="Year").drop(columns="Year"),
                 hide_index=True)
