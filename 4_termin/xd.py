import matplotlib.pyplot as plt
import numpy as np

samplingRate=40000
plot_duration =1.025

data = np.load("aufgabe_4.4.2.npy")
t=np.linspace(-5, 5, int(samplingRate*plot_duration))

n_bits = 4
N = 2**n_bits                  
Vmin, Vmax = -5, 5              
edges = np.linspace(Vmin, Vmax, N + 1)
codes = np.arange(N)             

plt.stairs(codes, edges, label='Ideal n=16')

vin_line = np.linspace(Vmin, Vmax, 500)
code_line = (vin_line - Vmin) * (N - 1) / (Vmax - Vmin) 
plt.plot(vin_line, code_line, 'k--', label='Ideal n→∞')
plt.plot( t[552:len(t)],data[552:len(t)], linewidth=2.0, label='Ausgangssignal')

plt.xlabel('Eingangsspannung [V]')
plt.ylabel('Code')
plt.grid(True)
plt.legend()
plt.show()
