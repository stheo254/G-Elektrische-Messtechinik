import matplotlib.pyplot as plt
import numpy as np

samplingRate=40000
plot_duration =1.025

data = np.load("aufgabe_4.4.2.npy")
t=np.linspace(-5, 5, int(samplingRate*plot_duration))

# Measured data (example)
# vin_meas: measured input voltages
# code_meas: corresponding measured codes
# vin_meas, code_meas = ...

# 1) Measured characteristic (can also use stairs if you have bin edges)

# 2) Ideal 4‑bit staircase (n = 16)
n_bits = 4
N = 2**n_bits                      # 16 codes
Vmin, Vmax = -5, 5                 # adjust to your lab range
edges = np.linspace(Vmin, Vmax, N + 1)   # code transition voltages
codes = np.arange(N)              # 0..15

plt.stairs(codes, edges, label='Ideal n=16')  # staircase transfer function [web:31][web:32]

# 3) Ideal straight line (n → ∞)
vin_line = np.linspace(Vmin, Vmax, 500)
code_line = (vin_line - Vmin) * (N - 1) / (Vmax - Vmin)  # linear mapping [web:37][web:48]
plt.plot(vin_line, code_line, 'k--', label='Ideal n→∞')
plt.plot( t[552:len(t)],data[552:len(t)], linewidth=2.0, label='Ausgangssignal')

plt.xlabel('Eingangsspannung [V]')
plt.ylabel('Code')
plt.grid(True)
plt.legend()
plt.show()
