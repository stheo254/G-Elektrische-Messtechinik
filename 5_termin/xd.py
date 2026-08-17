import numpy as np
import matplotlib.pylab as plt
import os

plot_duration= 2
samplingRate = 24000

here = os.path.dirname(os.path.abspath(__file__))
data_name_spannung = []
data_name_strom =[]

for name in os.listdir(here):
    full = os.path.join(here, name)
    if os.path.isfile(full) and name.endswith(".npy") and name.startswith("spannung"):
        print(name)
        data_name_spannung.append(name)

for name in os.listdir(here):
    full = os.path.join(here, name)
    if os.path.isfile(full) and name.endswith(".npy") and name.startswith("strom"):
        print(name)
        data_name_strom.append(name)

data_spannung = {}
data_strom = {}

for x in data_name_spannung:
    tmp = np.load(x)
    data_spannung[x] = tmp

for x in data_name_strom:
    tmp = np.load(x)
    data_strom[x] = tmp


t=np.linspace(0, plot_duration, int(samplingRate*plot_duration))
t_small = t[:int(len(t)/100*3)]
Vu= 10/566
Iu= 10/0.9

def Spannung(x):
    return x/Vu 
def Strom(y):
    return y/Iu


x_ticks = np.arange(t_small[0], t_small[-1], 0.005) 
for x in range(5):
    if x == 0:
        continue
    spannung_x = f"spannung-gluhlampeDimmer{x}.npy"
    strom_x = f"strom-gluhlampeDimmer{x}.npy"
    fig, (ax, ax2) = plt.subplots(2)
    ax.set_title(f"gluhlampeDimmer{x}")
    ax.plot( t_small,Spannung(data_spannung[spannung_x][:len(t_small)]), linewidth=2.0, label='Ausgangssignal')
    ax.set_ylabel('Volt',fontsize=12)
    ax.set_xlabel('Zeit',fontsize=12)
    ax.set_xticks(x_ticks)
    ax.tick_params(axis='both', labelsize=5)
    ax2.plot(t_small, Strom(data_strom[strom_x][:len(t_small)]), linewidth= 2.0)
    ax2.set_ylabel('Strom',fontsize=12)
    ax2.set_xlabel('Zeit',fontsize=12)
    ax2.tick_params(axis='both', labelsize=5)
    ax2.set_xticks(x_ticks)

    ax.grid()
    ax2.grid()

    plt.tight_layout()
    plt.savefig(f"xd{x}.png")
    plt.show()
    plt.close()

dT1 = 0.0074
dT2 = 0.00625
dT3 = 0.0051
dT4 = 0.0011

dT = {}
dT[1] = dT1 * 360 / 0.02
dT[2] = dT2 * 360 / 0.02
dT[3] = dT3 * 360 / 0.02
dT[4] = dT4 * 360 / 0.02
u_rms = {}
i_rms = {}
v_avg = {}
v_rms = {}
q_data = {}

for x in range(5):
    if x == 0:
        continue
    spannung_x = f"spannung-gluhlampeDimmer{x}.npy"
    strom_x = f"strom-gluhlampeDimmer{x}.npy"
    u_rms[x] = np.sqrt(np.sum(Spannung(data_spannung[spannung_x])**2)/len(data_spannung[spannung_x]))
    i_rms[x] = np.sqrt(np.sum(Strom(data_strom[strom_x])**2)/len(data_strom[strom_x]))
    tmp = Spannung(data_spannung[spannung_x]) * Strom(data_strom[strom_x])
    v_rms[x] = np.sqrt(np.sum(tmp**2)/len(tmp))
    v_avg[x] = np.sum(tmp)/len(tmp)
    print(v_rms[x])
    print(v_rms[x]**2)
    q_data[x] = np.sqrt(v_rms[x]**2 - v_avg[x]**2)

plt.figure(1)
plt.clf()
plt.plot( list(dT.values()),list(v_rms.values()), 'x', color = 'blue', label='Real S')
plt.plot( list(dT.values()),list(v_avg.values()), 'x', color = 'green', label='Real P')
plt.plot( list(dT.values()),list(q_data.values()), 'x', color = 'orange',label = 'Real Q')

plt.ylabel('Scheinleistung',fontsize=12)
plt.xlabel('Winkel',fontsize=12)
plt.legend()
plt.grid()
plt.show()
plt.close()


def calculate_power(u_hat, i_hat, vartheta_deg):
    vartheta_rad = np.radians(vartheta_deg)
    
    P = (u_hat * i_hat) / (2 * np.pi) * (np.pi - vartheta_rad + 0.5 * np.sin(2 * vartheta_rad))
    return P

def calculate_scheinleistung(u_hat, i_hat, vartheta_deg):
    vartheta_rad = np.radians(vartheta_deg)
    S = u_hat * i_hat * np.sqrt(-vartheta_rad + np.sin(vartheta_rad) * np.cos(vartheta_rad) + np.pi) / (2 * np.sqrt(np.pi))
    return S

def calculate_blindleistung(u_hat, i_hat, vartheta_deg):
    P = calculate_power(u_hat, i_hat, vartheta_deg)
    S = calculate_scheinleistung(u_hat, i_hat, vartheta_deg)
    Q = np.sqrt(S**2 - P**2)
    return Q


u_hat = 367
i_hat = 0.5

vartheta = np.linspace(0, 180, 500)

P = calculate_power(u_hat, i_hat, vartheta)
S = calculate_scheinleistung(u_hat, i_hat, vartheta)
B = calculate_blindleistung(u_hat, i_hat, vartheta)


plt.figure(1)
plt.clf()
plt.plot( list(dT.values()),list(v_rms.values()), 'x', color = 'blue', label='Real S')
plt.plot( list(dT.values()),list(v_avg.values()), 'x', color = 'green', label='Real P')
plt.plot( list(dT.values()),list(q_data.values()), 'x', color = 'orange',label = 'Real Q')
plt.plot(vartheta, P, linewidth=1, color='green', label='Theoretisch P')
plt.plot(vartheta, S, linewidth=1, color='blue', label='Theoretisch S')
plt.plot(vartheta, B, linewidth=1, color='orange', label='Theoretisch Q')
plt.ylabel('Scheinleistung',fontsize=12)
plt.xlabel('Winkel',fontsize=12)
plt.legend()
plt.grid()
plt.show()
plt.close()

plt.figure(1)
plt.clf()
plt.plot(vartheta, P, linewidth=1, color='green', label='Theoretisch P')
plt.plot(vartheta, S, linewidth=1, color='blue', label='Theoretisch S')
plt.plot(vartheta, B, linewidth=1, color='orange', label='Theoretisch Q')
plt.ylabel('Scheinleistung',fontsize=12)
plt.xlabel('Winkel',fontsize=12)
plt.legend()
plt.grid()
plt.show()
plt.close()
