# import library
import numpy as np
from sympy import Matrix, pprint, init_printing

# agar output ditampilkan dalam format matriks (LaTeX-like)
init_printing(use_latex=True)

# Membuat matriks A (3x2) dan B (2x3)
A = Matrix([
    [4, 1],
    [5, 4],
    [3, 2]
])

B = Matrix([
    [1, 4, 3],
    [2, 5, 2]
])

# Operasi perkalian matriks
C = A * B

# Tampilkan hasil
print("Matriks A (3x2):")
pprint(A)

print("\nMatriks B (2x3):")
pprint(B)

print("\nHasil Perkalian A × B (3x3):")
pprint(C)
