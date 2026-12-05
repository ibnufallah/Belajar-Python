# import library
import numpy as np
from sympy import Matrix, pprint, init_printing

# agar output ditampilkan dalam format matriks (LaTeX-like)
init_printing(use_latex=True)

# Membuat matriks A (3x2) dan B (2x3)
A = Matrix([
    [1, 2],
    [3, 4],
    [5, 6]
])

B = Matrix([
    [10,20],
    [30,40],
    [50,60] 
])

# Operasi perkalian matriks
C = A + B

# Tampilkan hasil
print("PENJUMLAHANMATRIKS \n")
print("Matriks A (3x2): \n")
pprint(A)

print("\nMatriks B (3x2): \n")
pprint(B)

print("\nHasil Perkalian A + B (3x2):\n")
pprint(C)
