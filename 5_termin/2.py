import numpy as np
import matplotlib.pylab as plt
# LR, ES, GL
i = [3.828, 0.425,3.078]
u = [4.755, 4.683, 4.759]
p = [13.2, 2.65, 17.8]
q = [36,8.341,16.0]

Vu= 566/10
Iu= 0.9/10

i_eff = np.array(i)*Iu
u_eff = np.array(u) *Vu
s_eff = i_eff * u_eff
p_eff = [29.24,7.32,72.12]
q_eff = [88.15,2.57,0.674]
q_eff_ber = np.sqrt(np.array(s_eff)**2 - np.array(p_eff)**2)

print("lr, es, gl")
print(f"i {i_eff}")
print(f"u {u_eff}")
print(f"s_eff {s_eff}")
print(f"p_eff {p_eff}")
print(f"q_eff_mess {q_eff}")
print(f"q_eff_ber {q_eff_ber}")
