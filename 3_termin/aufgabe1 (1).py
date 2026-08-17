import numpy as np
import matplotlib.pyplot as plt

zweileiterKurz = 0.038
vierleiterKurz = 0.0136
zweileiterLang = 0.055
vierleiterLang = 0.011

shuntSpannung = 0.0205
stromAmperemeter = 1.705

ausgangsignalspannnung = np.array([8.903,7.812,6.697,5.589,4.497,3.382,2.291,1.187,
                                   0.06768,-1.076,-2.178, -3.281, -4.384, -5.491, -6.591,
                                   -7.699, -8.789])

strom = np.array([0.8, 0.7 ,0.6 ,0.5 ,0.4 ,0.3 ,0.2 ,0.1 ,0, -0.1, -0.2, -0.3, -0.4, 
                  -0.5, -0.6, -0.7, -0.8])
ideal = np.array([[-10,10],[-0.9,0.9]])

print("""
2.4.1
zweileiter kurz is kleiner als zweileiter lang, weil je länger die kabel ist, desto größer 
ist der Widerstand.
      ???
""")

stromShunt_zweiK = shuntSpannung / zweileiterKurz
stromShunt_zweiL = shuntSpannung / zweileiterLang
stromShunt_vierK = shuntSpannung / vierleiterKurz
stromShunt_vierL = shuntSpannung / vierleiterLang

print(f"""2.4.2.3
      strom von shunt mit zweileiter kurz {stromShunt_zweiK}
      strom von shunt mit zweileiter lang {stromShunt_zweiL}
      strom von shunt mit vierleiter kurz {stromShunt_vierK}
      strom von shunt mit vierlieter lang {stromShunt_vierL}
      strom von amperemeter {stromAmperemeter}
      """)
fig, ax = plt.subplots()
ax.set_xlabel("strom")
ax.set_ylabel("spannung")
line1 = ax.plot(strom,ausgangsignalspannnung, label='real', marker='o', linestyle='-')[0]
line2 = ax.plot(ideal[1],ideal[0], label = 'ideal')[0]

lines = [line1,line2]
labels = [l.get_label() for l in lines]
ax.legend(lines, labels, loc='lower right')
