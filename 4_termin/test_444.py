import os
import matplotlib.pyplot as plt
import numpy as np
import mdt



here = os.path.dirname(os.path.abspath(__file__))
data_set_name = []

for name in os.listdir(here):
    full = os.path.join(here, name)
    if os.path.isfile(full) and name.endswith(".npy") and name.startswith("444"):
        print(name)
        data_set_name.append(name)

data_set = {}
for x in data_set_name:
    tmp = np.load(x)
    data_set[x] = tmp

print(data_set)
samplingRate=10000
plot_duration =0.008


#t =np.arange(len(data))*(1.0/samplingRate) *1000
t=np.linspace(0, plot_duration, int(samplingRate*plot_duration))


# Erstellung Plots:
for key,data in data_set.items():
    number_str = key.replace('.npy', '').replace('hz', '').replace('444_', '').replace('_mit', '').replace('_ohne','')
    # Convert '30k' to 30000
    if 'k' in number_str:
        if ',' in number_str:
            value = int(number_str.replace(',','').replace('k',''))*100
        else:
            value = int(number_str.replace('k', '')) * 1000
    else:
        value = int(number_str)
    print(value)
    (f,a) = mdt.spectrum(data,value)
    print(f"f = {f} a = {a}")
    fig, (ax, ax2) = plt.subplots(2)
    ax.set_title(key.replace('444_', '').replace('_', ' ').replace('.npy',' filter'))
    #plt.plot(data[0], linewidth=2.0, label='Ausgangssignal')
    ax.plot( t,data[:len(t)], linewidth=2.0, label='Ausgangssignal')
    ax.set_ylabel('Volt',fontsize=12)
    ax.set_xlabel('Zeit',fontsize=12)
    ax2.plot(f, a, linewidth= 2.0)
    ax2.set_ylabel('amp',fontsize=12)
    ax2.set_xlabel('freq',fontsize=12)

    ax.grid()
    
    plt.tight_layout()
    plt.savefig(key.replace('.npy', '.png'))
    plt.show()
    plt.close()


