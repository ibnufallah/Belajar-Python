# import library
import numpy as np
from sympy import Matrix, pprint, init_printing

# agar output ditampilkan dalam format matriks (LaTeX-like)
init_printing(use_latex=True)

# Membuat matriks A (3x2) dan B (3x2)
A = Matrix([
    [10,20],
    [30,40],
    [50,60] 
])

B = Matrix([
    [1, 2],
    [3, 4],
    [5, 6]
])


# Operasi perkalian matriks
C = A - B    
 
print("PENGURANGAN MATRIKS \n")
# Tampilkan hasil
print("Matriks A (3x2): \n")
pprint(A)

print("\nMatriks B (3x2): \n")
pprint(B)

print("\nHasil Perkalian A + B (3x2):\n")
pprint(C)

