import matplotlib.pyplot as plt
import numpy as np
import mdt

# Messung der Sprungantwort
# Eingangsspannungamplitude 2,5V , Offset 2,5V, Frequenz 5 Hz
# Widerstaende 1kOhm, 3kOhm, 5kOhm und 100 nF Kapazitaet


samplingRate=10000
plot_duration =0.002


#data = mdt.dataRead(amplitude =10 , samplingRate =samplingRate, duration =1, channels = [0], resolution = 14, outType = 'Volt', continues=False)
#___________________________________
# Bitte ergaenzen !

#np.save('10khz.npy', data)
data = np.load("10khz.npy")
(f, u_abs) = mdt.spectrum(data, 10000)
print(f)
print(u_abs)
#t =np.arange(len(data))*(1.0/samplingRate) *1000
t=np.linspace(0, plot_duration, int(samplingRate*plot_duration))


# Erstellung Plots:

plt.figure(1)
plt.clf()
#plt.plot(data[0], linewidth=2.0, label='Ausgangssignal')
plt.plot( t,data[:len(t)], linewidth=2.0, label='Ausgangssignal')
plt.ylabel('Volt',fontsize=12)
plt.xlabel('Zeit',fontsize=12)
plt.legend()
plt.grid()
