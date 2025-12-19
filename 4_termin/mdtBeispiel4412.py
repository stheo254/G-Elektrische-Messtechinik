import matplotlib.pyplot as plt
import numpy as np

# Messung der Sprungantwort
# Eingangsspannungamplitude 2,5V , Offset 2,5V, Frequenz 5 Hz
# Widerstaende 1kOhm, 3kOhm, 5kOhm und 100 nF Kapazitaet


samplingRate=40000
plot_duration =1.025

#data = mdt.dataRead(amplitude = 5, samplingRate =samplingRate, duration =2, channels = [0], resolution = 4, outType = 'Codes', continues=False)
data = np.load("aufgabe_4.4.2.npy")

#___________________________________
# Bitte ergaenzen !

np.save('aufgabe_4.4.1.npy', data)
#t =np.arange(len(data))*(1.0/samplingRate) *1000
t=np.linspace(0, plot_duration, int(samplingRate*plot_duration))


# Erstellung Plots:

plt.figure(1)
plt.clf()
#plt.plot(data[0], linewidth=2.0, label='Ausgangssignal')
plt.plot( t[552:len(t)],data[552:len(t)], linewidth=2.0, label='Ausgangssignal')
plt.ylabel('Codes',fontsize=12)
plt.xlabel('Zeit',fontsize=12)
plt.legend()
plt.grid()
