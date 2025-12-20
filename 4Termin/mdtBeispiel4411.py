import matplotlib.pyplot as plt
import numpy as np
import mdt

# Messung der Sprungantwort
# Eingangsspannungamplitude 2,5V , Offset 2,5V, Frequenz 5 Hz
# Widerstaende 1kOhm, 3kOhm, 5kOhm und 100 nF Kapazitaet


samplingRate=100
plot_duration =10/10000
data = mdt.dataRead(amplitude = 5, samplingRate =samplingRate, duration =2, channels = [0], resolution = 4, outType = 'Codes', continues=True)
#___________________________________
# Bitte ergaenzen !

np.save('aufgabe_4.4.1.npy', data)
#t =np.arange(len(data))*(1.0/samplingRate) *1000
t=np.linspace(0, plot_duration, int(samplingRate*plot_duration))


# Erstellung Plots:

plt.figure(1)
plt.clf()
#plt.plot(data[0], linewidth=2.0, label='Ausgangssignal')
plt.plot( t,data[:len(t)], linewidth=2.0, label='Ausgangssignal')
plt.ylabel('Codes',fontsize=12)
plt.xlabel('Zeit',fontsize=12)
plt.legend()
plt.grid()