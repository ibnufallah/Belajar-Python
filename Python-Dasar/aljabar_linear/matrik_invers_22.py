import numpy as np

# 1. Definisikan Matriks A (2x2)
A = np.array([[4, 7], 
              [2, 6]])

print("Matriks A:")
print(A)

# 2. Hitung Invers Matriks A
# Matriks harus non-singular (determinan != 0)
try:
    A_inv = np.linalg.inv(A)

    print("\nInvers dari Matriks A (A_inv):")
    print(A_inv)

    # 3. Verifikasi (A * A_inv = Matriks Identitas)
    Identity_matrix = A @ A_inv
    
    # Gunakan np.round untuk mengatasi error floating point kecil
    print("\nVerifikasi (A @ A_inv):")
    print(np.round(Identity_matrix))
    # 

#[Image of 2x2 Identity Matrix]


except np.linalg.LinAlgError as e:
    print(f"\nKesalahan: Tidak dapat menghitung invers. {e}")
    print("Matriks mungkin singular (determinan nol).")