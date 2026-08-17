import numpy as np
import matplotlib.pyplot as plt

u_e = np.array([-10,-8,-6,-4,-2,0,2,4,6,8,10])
u_a = np.array([-9.964,-7.977,-5.990,-4.003,-2.016,-0.021,
                1.958,3.940,5.928,7.918,9.907])

ideal_u_e = np.array([-10,10])
ideal_u_a = np.array([-10,10])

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
