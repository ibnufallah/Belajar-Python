import matplotlib.pyplot as plt
import numpy as np
from ipywidgets import interact

# Fungsi untuk menggambar vektor dari (0,0) ke (x, y)
def plot_vector(x=2.0, y=3.0):
    plt.figure(figsize=(6,6))
    
    # Garis sumbu
    plt.axhline(0, color='gray', linewidth=1)
    plt.axvline(0, color='gray', linewidth=1)
    
    # Gambar vektor
    plt.quiver(0, 0, x, y, angles='xy', scale_units='xy', scale=1, color='red', width=0.01)
    plt.text(x*1.05, y*1.05, f'({x:.2f}, {y:.2f})', fontsize=12, color='blue')
    
    # Atur tampilan
    plt.xlim(-10, 10)
    plt.ylim(-10, 10)
    plt.grid(True, linestyle='--', alpha=0.5)
    plt.title('Interaktif: Visualisasi Vektor 2D')
    plt.xlabel('Sumbu X')
    plt.ylabel('Sumbu Y')
    plt.gca().set_aspect('equal', adjustable='box')
    plt.show()

# Buat slider interaktif untuk nilai x dan y
interact(plot_vector,
         x=(-10.0, 10.0, 0.5),
         y=(-10.0, 10.0, 0.5))
