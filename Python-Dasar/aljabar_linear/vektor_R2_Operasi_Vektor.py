import math
import matplotlib.pyplot as plt

class Vector2D:
    def __init__(self, x, y):
        self.x = x
        self.y = y

    def __repr__(self):
        return f"Vector2D({self.x}, {self.y})"

    # Penjumlahan vektor
    def __add__(self, other):
        return Vector2D(self.x + other.x, self.y + other.y)

    # Pengurangan vektor
    def __sub__(self, other):
        return Vector2D(self.x - other.x, self.y - other.y)

    # Perkalian skalar
    def __mul__(self, scalar):
        return Vector2D(self.x * scalar, self.y * scalar)

    # Dot product
    def dot(self, other):
        return self.x * other.x + self.y * other.y

    # Panjang vektor
    def magnitude(self):
        return math.sqrt(self.x**2 + self.y**2)

    # Normalisasi vektor
    def normalize(self):
        mag = self.magnitude()
        if mag == 0:
            return Vector2D(self.x, self.y)
        return Vector2D(self.x / mag, self.y / mag)

# ===============================================
# Visualisasi Vektor R2
# ===============================================
def plot_vector_2d(vectors, colors=None):
    if colors is None:
        colors = ['blue'] * len(vectors)

    plt.figure(figsize=(6, 6))
    ax = plt.gca()

    for v, c in zip(vectors, colors):
        ax.arrow(0, 0, v.x, v.y,
                 head_width=0.1, head_length=0.1,
                 fc=c, ec=c)

    plt.xlim(-5, 5)
    plt.ylim(-5, 5)
    plt.axhline(0, color='black', linewidth=1)
    plt.axvline(0, color='black', linewidth=1)
    plt.grid(True)
    plt.title("Visualisasi Vektor R2")
    plt.show()

# ===============================================
# Contoh Penggunaan
# ===============================================
if __name__ == "__main__":
    v1 = Vector2D(3, 1)
    v2 = Vector2D(-2, 2)
    v_sum = v1 + v2

    print("v1 =", v1)
    print("v2 =", v2)
    print("v1 + v2 =", v_sum)
    print("Dot product =", v1.dot(v2))
    print("Panjang v1 =", v1.magnitude())
    print("Normalisasi v1 =", v1.normalize())

    plot_vector_2d([v1, v2, v_sum], colors=['blue', 'green', 'red'])
