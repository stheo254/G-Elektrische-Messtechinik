import numpy as np
import matplotlib.pylab as plt

plot_duration= 2
samplingRate = 24000
i = []
u = []
i_GL = np.load("5.4.1.i-GL.npy")
i.append(i_GL)
u_Gl = np.load("5.4.1.u-GL.npy")
u.append(u_Gl)

i_ES = np.load("5.4.1.i-ES.npy")
i.append(i_ES)
u_ES = np.load("5.4.1.u-ES.npy")
u.append(u_ES)

i_LR = np.load("5.4.1.i-LR.npy")
i.append(i_LR)
u_LR = np.load("5.4.1.u-LR.npy")
u.append(u_LR)

xd = ["Gluehlampe","LED", "Leuchtstofflampe"]

t=np.linspace(0, plot_duration, int(samplingRate*plot_duration))
t_small = t[:int(len(t)/100*3)]
Vu= 10/566
Iu= 10/0.9

def Spannung(x):
    return x/Vu 
def Strom(y):
    return y/Iu


for x in range(3):
    fig, (ax, ax2) = plt.subplots(2)
    ax.set_title(xd[x])
    ax.plot( t_small,Spannung(u[x][:len(t_small)]), linewidth=2.0, label='Ausgangssignal')
    ax.set_ylabel('Volt',fontsize=12)
    ax.set_xlabel('Zeit',fontsize=12)
    ax2.plot(t_small, Strom(i[x][:len(t_small)]), linewidth= 2.0)
    ax2.set_ylabel('Strom',fontsize=12)
    ax2.set_xlabel('Zeit',fontsize=12)

    ax.grid()
    ax2.grid()

    plt.tight_layout()
    #plt.savefig(f"plot{xd[x]}.png")
    plt.show()
    plt.close()

def leistung(spannung, strom):
    u_rms = np.sqrt(np.sum(spannung**2)/len(spannung))
    i_rms = np.sqrt(np.sum(strom**2)/len(strom))
    temp = spannung * strom
    p = np.sum(temp)/len(temp)
    s = u_rms * i_rms
    q = np.sqrt(s**2 - p**2)
    print(f"u_rms = {u_rms} | i _rms = {i_rms} | S = {s} | P = {p} | Q = {q}")
    return p
LED = 0
GL = 0
for x in range(3):
    print(xd[x])
    wirk = float(leistung(Spannung(u[x]),Strom(i[x])))
    if xd[x] == "LED":
        tmp = 5 * 0.4 * wirk/1000
        print(f"{xd[x]} kostet {tmp} für ein tag")
        LED = tmp
    elif xd[x] == "Gluehlampe":
        tmp = 5 * 0.4 * wirk/1000
        print(f"{xd[x]} kostet {tmp} für ein tag")
        GL = tmp
    print("")

for x in range(100):
    LED_total = 10 + x * LED
    GL_total = 2 + x * GL
    if LED_total < GL_total:
        print(f"in {x} tage wird der Einsatz einer LED-Lampe gegenüber einer Glühlampe amortisiert")
        break
