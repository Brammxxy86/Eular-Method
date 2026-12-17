"""Model Solow sederhana yang diselesaikan dengan Metode Euler (tanpa library solver PDB)."""
import numpy as np


def turunan_modal(t, K, s, alpha, delta, g, A0):
    """dK/dt = s*Y - delta*K, dengan Y = A0 * e^(g*t) * K^alpha."""
    Y = A0 * np.exp(g * t) * K ** alpha
    return s * Y - delta * K


def euler(f, t0, y0, h, durasi, params):
    """y_(n+1) = y_n + h * f(t_n, y_n)"""
    n = int(np.ceil(durasi / h - 1e-9))
    t, y = [t0], [y0]
    for _ in range(n):
        langkah = min(h, t0 + durasi - t[-1])  # langkah terakhir tepat di akhir
        y.append(y[-1] + langkah * f(t[-1], y[-1], *params))
        t.append(t[-1] + langkah)
    return np.array(t), np.array(y)


def simulasi(Y0, durasi, h, s, alpha, delta, g, kappa):
    """Mengembalikan waktu (tahun sejak awal), modal K, dan PDB Y."""
    K0 = kappa * Y0              # asumsi rasio modal/output awal
    A0 = Y0 / K0 ** alpha        # agar Y(0) sama dengan data pertama
    t, K = euler(turunan_modal, 0.0, K0, h, durasi, (s, alpha, delta, g, A0))
    Y = A0 * np.exp(g * t) * K ** alpha
    return t, K, Y


def metrik(asli, prediksi):
    selisih = asli - prediksi
    mse = np.mean(selisih ** 2)
    mape = np.mean(np.abs(selisih / asli)) * 100
    return mse, np.sqrt(mse), mape


def cari_parameter(tahun, asli, h=0.1, s=0.32, alpha=0.35, delta=0.05, kappa=2.5):
    """s, alpha, delta, kappa diasumsikan; hanya g yang dicari (MSE terkecil)."""
    x = tahun - tahun[0]
    hasil = []
    for g in np.arange(0.0, 0.1501, 0.001):
        t, _, Y = simulasi(asli[0], x[-1], h, s, alpha, delta, g, kappa)
        hasil.append((np.mean((asli - np.interp(x, t, Y)) ** 2), round(float(g), 3)))
    return min(hasil)
