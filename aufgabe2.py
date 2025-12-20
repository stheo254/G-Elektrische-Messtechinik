import numpy as np
import matplotlib.pyplot as plt
from scipy import signal, stats

u_e = np.array([-10,-8,-6,-4,-2,0,2,4,6,8,10])
u_a = np.array([-9.964,-7.977,-5.990,-4.003,-2.016,-0.021,1.958,3.940,5.928,7.918,9.907])

ideal_u_e = np.array([-10,10])
ideal_u_a = np.array([-10,10])

r = np.array([1000,3000,5000])
t_A = np.array([240e-06,681e-6,1.15e-3])

slope, intercept, r_value, p_value, std_err = stats.linregress(u_e,u_a)
print(f"u_a = {slope:.4f} * Ue +{intercept:.4f}")

fig, ax = plt.subplots()
ax.set_xlabel(r"$U_E$/V")
ax.set_ylabel(r"$U_A$/V")
line1 = ax.plot(u_e,u_a, label='real', marker='o', linestyle='-')[0]
line2 = ax.plot(ideal_u_e, ideal_u_a, label='ideal', marker='o', linestyle='-')[0]

lines = [line1, line2]
labels = [l.get_label() for l in lines]
ax.legend(lines, labels, loc='lower right')
plt.show()
plt.close()

c = 100e-9

systems = []
for R in r:
    num = [1.0]              
    den = [R*c, 1.0]        
    sys = signal.TransferFunction(num, den)
    systems.append(sys)

t = np.linspace(0, 5e-3, 1000)

xd = ["R = 1 kΩ", "R = 3 kΩ", "R = 5 kΩ"]
zeit_konst=[]
grenzfreq = []

fig2, ax2 = plt.subplots()
ax2.set_xlabel(r"$t$/s")
ax2.set_ylabel(r"$U$/V")
lines_2 = []
for sys, xdd in zip(systems, xd):
    tout, yout = signal.step(sys, T=t)
    dx = ax2.plot(tout, yout, label=xdd)[0]
    lines_2.append(dx)

for sys, xdd in zip(systems, xd):
    tout, yout = signal.step(sys, T=t)
    y_final = yout[-1]
    y_10 = 0.1 * y_final
    y_90 = 0.9 * y_final
    idx_10 = np.where(yout >= y_10)[0][0]
    idx_90 = np.where(yout >= y_90)[0][0]
    t_r = tout[idx_90] - tout[idx_10]
    print(xdd, "t_r =", t_r, "s")

for x in r:
    tmp = x * c
    tmp_2 = 1/(2*np.pi*tmp)
    zeit_konst.append(tmp)
    grenzfreq.append(tmp_2)

print(f"zeit konst: {zeit_konst}")
print(f"grenz freq: {grenzfreq}")

labels_2 = [l.get_label() for l in lines_2]
print(labels_2)
ax2.legend(lines_2, labels_2, loc='lower right')
plt.show()
plt.close()



