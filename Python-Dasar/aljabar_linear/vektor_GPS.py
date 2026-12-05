import numpy as np
import matplotlib.pyplot as plt

# Posisi awal robot (x, y)
pos_awal = np.array([2, 3])

# Vektor perpindahan
perpindahan = np.array([4, -1])

# Hitung posisi akhir
pos_akhir = pos_awal + perpindahan

# Hitung jarak perpindahan (norma vektor)
jarak = np.linalg.norm(perpindahan)

print("Posisi awal     :", pos_awal)
print("Vektor gerak    :", perpindahan)
print("Posisi akhir    :", pos_akhir)
print("Jarak tempuh    :", jarak)

# Visualisasi
plt.figure(figsize=(6,6))
plt.axis("equal")
plt.grid(True)

# Plot titik awal dan akhir
plt.scatter(pos_awal[0], pos_awal[1], color='blue', label='Posisi Awal')
plt.scatter(pos_akhir[0], pos_akhir[1], color='red', label='Posisi Akhir')

# Gambarkan panah (vektor perpindahan)
plt.arrow(pos_awal[0], pos_awal[1],
          perpindahan[0], perpindahan[1],
          head_width=0.2, head_length=0.3, length_includes_head=True,
          color='green')

plt.title("Simulasi Navigasi Robot Menggunakan Vektor")
plt.xlabel("X")
plt.ylabel("Y")
plt.legend()
plt.show()
