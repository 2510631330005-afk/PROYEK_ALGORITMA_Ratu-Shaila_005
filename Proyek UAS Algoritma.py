import matplotlib.pyplot as plt

g = 9.8 
t_akhir = 5

waktu = []
posisi = []

for t in range (t_akhir + 1):
  y = -0.5 * g * t**2

  if t == 0:
    print (f"Waktu {t}s Benda mulai jatuh.")
  else: 
    print (f"Waktu {t}s Posisi benda: {y:.2f} meter")

  waktu.append (t)
  posisi.append (y)

plt.plot (waktu, posisi, marker='o', color='blue')
plt.title ("Grafik Gerak Jatuh Bebas (Arah ke bawah)")
plt.xlabel ("Waktu (detik)")
plt.ylabel ("Posisi (meter)")
plt.grid (True)
plt.show()
