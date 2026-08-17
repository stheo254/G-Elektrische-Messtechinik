import matplotlib.pyplot as plt
import numpy as np
#import mdt

# Messung der Sprungantwort
# Eingangsspannungamplitude 2,5V , Offset 2,5V, Frequenz 5 Hz
# Widerstaende 1kOhm, 3kOhm, 5kOhm und 100 nF Kapazitaet


samplingRate=40000
plot_duration =1
#data = mdt.dataRead(amplitude = 5, samplingRate =samplingRate, duration =1, channels = [0], resolution = 4, outType = 'Volt', continues=False)
#___________________________________
# Bitte ergaenzen !

#`np.save('aufgabe_4.4.2.3.npy', data)
data = np.load('aufgabe_4.4.2.3.npy')
#t =np.arange(len(data))*(1.0/samplingRate) *1000
t=np.linspace(0, plot_duration, int(samplingRate*plot_duration))
x = 5*np.sin(2*np.pi*10*(t- 0.025))
diff = data - x

sigma = np.std(diff, ddof=0)   # Effektivwert (Standardabweichung)
signal = 5/np.sqrt(2)
SNR_prak = 20*np.log10(signal/sigma)
print(f"U_effRausch : {sigma}")
print(f"U_effSignal : {signal}")
print(f"SNR_prak : {20*np.log10(signal/sigma)}")
print(f"SNR_theorie : {20*np.log10(np.sqrt(3/2)*(2**4-1))}")
print(f"bitanzahl : {np.log2(1+(np.sqrt(2/3)*10**(SNR_prak/20)))}")

# Erstellung Plots:

plt.figure(1)
plt.clf()
#plt.plot(data[0], linewidth=2.0, label='Ausgangssignal')
plt.plot( t[:int(len(t)/5)],data[:int(len(t)/5)], linewidth=1.0, label='Gemessen')
plt.plot( t[:int(len(t)/5)],x[:int(len(t)/5)], linewidth=1.0, label='Ideal', alpha=0.7)
#plt.plot( t[:int(len(t)/5)],diff[:int(len(t)/5)], linewidth=1.0, label='Differenz')
#plt.plot( t[:int(len(t))],data[:int(len(t))], linewidth=1.0, label='Gemessen')
#plt.plot( t[:int(len(t))],x[:int(len(t))], linewidth=1.0, label='Ideal', alpha=0.7)
plt.ylabel('Spannung/V',fontsize=12)
plt.xlabel('Zeit/s',fontsize=12)
plt.legend()
plt.grid()
