import math
import numpy
#import pandas 
import matplotlib.pyplot as plt
from mpl_toolkits.mplot3d import Axes3D

class Vector3D:
    def __init__(self, x, y, z):
        self.x = x
        self.y = y
        self.z = z

    def __repr__(self):
        return f"Vector3D({self.x}, {self.y}, {self.z})"

    # Penjumlahan
    def __add__(self, other):
        return Vector3D(self.x + other.x, self.y + other.y, self.z + other.z)

    # Pengurangan
    def __sub__(self, other):
        return Vector3D(self.x - other.x, self.y - other.y, self.z - other.z)

    # Perkalian skalar
    def __mul__(self, scalar):
        return Vector3D(self.x * scalar, self.y * scalar, self.z * scalar)

    # Dot product
    def dot(self, other):
        return self.x * other.x + self.y * other.y + self.z * other.z

    # Cross product
    def cross(self, other):
        return Vector3D(
            self.y * other.z - self.z * other.y,
            self.z * other.x - self.x * other.z,
            self.x * other.y - self.y * other.x
        )

    # Panjang vektor
    def magnitude(self):
        return math.sqrt(self.x**2 + self.y**2 + self.z**2)

    # Normalisasi
    def normalize(self):
        mag = self.magnitude()
        if mag == 0:
            return Vector3D(self.x, self.y, self.z)
        return Vector3D(self.x / mag, self.y / mag, self.z / mag)

# ====================================================
# Visualisasi Vektor R3
# ====================================================
def plot_vector_3d(vectors, colors=None):
    if colors is None:
        colors = ['blue'] * len(vectors)

    fig = plt.figure(figsize=(8, 8))
    ax = fig.add_subplot(111, projection='3d')

    for v, c in zip(vectors, colors):
        ax.quiver(0, 0, 0, v.x, v.y, v.z, color=c)

    ax.set_xlim([-5, 5])
    ax.set_ylim([-5, 5])
    ax.set_zlim([-5, 5])
    ax.set_xlabel('X')
    ax.set_ylabel('Y')
    ax.set_zlabel('Z')
    ax.set_title("Visualisasi Vektor R3")

    plt.show()

# ====================================================
# Contoh Penggunaan
# ====================================================
if __name__ == "__main__":
    v1 = Vector3D(1, 2, 1)
    v2 = Vector3D(2, 0, 3)
    v_cross = v1.cross(v2)

    print("v1 =", v1)
    print("v2 =", v2)
    print("v1 + v2 =", v1 + v2)
    print("Dot product =", v1.dot(v2))
    print("Cross product =", v_cross)
    print("Panjang v1 =", v1.magnitude())
    print("Normalisasi v1 =", v1.normalize())

    plot_vector_3d([v1, v2, v_cross], colors=['blue', 'green', 'red'])
