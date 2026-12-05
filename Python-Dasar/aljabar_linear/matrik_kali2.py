# import library
import numpy as np
from sympy import Matrix, pprint, init_printing

# agar output ditampilkan dalam format matriks (LaTeX-like)
init_printing(use_latex=True)

# Membuat matriks A (3x2) dan B (2x3)
A = Matrix([
    [1, 3, 2],
    [2, 4, 7],
    [5, 1, 6],
    [10,4, 8]

])

B = Matrix([
    [0, 3, 2, 4],
    [1,-2, 5, 2], 
    [5, 8, 3, 6]
])

# Operasi perkalian matriks
C = A * B

# Tampilkan hasil
print("Matriks A (2x3):")
pprint(A)

print("\nMatriks B (3x2):")
pprint(B)

print("\nHasil Perkalian A × B (2x2):")
pprint(C)
