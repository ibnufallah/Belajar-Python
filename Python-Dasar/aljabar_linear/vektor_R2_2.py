import matplotlib.pyplot as plt
import numpy as np

# Daftar vektor (x, y)
vectors = [
    (2, 3),
    (4, 1),
    (-2, 2),
    (1, -3)
]

# Buat figure
plt.figure(figsize=(12,7))
plt.axhline(0, color='gray', linewidth=1)   # menggambar grs horizontal pada nilai Y tertenu
plt.axvline(0, color='gray', linewidth=1)   # menggambar grs vertical pada nilai X tertenu
plt.grid(True, linestyle='--', alpha=0.5)   # grid muncul, 0,5=setengah transparan

# Gambar tiap vektor
for v in vectors:
    plt.quiver(0, 0, v[0], v[1],                         #v[0] = komponen X dari vektor 
               angles='xy', scale_units='xy', scale=1,   #v[1] = komponen Y dari vektor 
               color=np.random.rand(3,), width=0.005)    #plt.quiver(x_awal, y_awal, dx, dy)--menggambar panah vektor
    plt.text(v[0]*1.05, v[1]*1.05, f'{v}', fontsize=12)

# Atur tampilan
plt.xlim(-5, 5)
plt.ylim(-5, 5)
plt.title('Visualisasi Vektor 2D')
plt.xlabel('Sumbu X')
plt.ylabel('Sumbu Y')
plt.gca().set_aspect('equal', adjustable='box')

plt.show()
