import numpy as np

# Aksioma 1: Tertutup terhadap Penjumlahan (Closure under Addition)
def closure_addition(u, v):
    """
    Menghitung u + v. Karena NumPy mengembalikan np.array,
    dan semua vektor di sini adalah np.array dengan 3 elemen,
    maka ia tertutup dalam R^3.
    """
    result = u + v
    print(f"Hasil Penjumlahan u + v: {result}")
    return result

# Aksioma 2: Komutatif (Commutativity)
def commutativity(u, v):
    """
    Memeriksa apakah u + v sama dengan v + u.
    """
    uv = u + v
    vu = v + u
    is_equal = np.array_equal(uv, vu)
    print(f"u + v = {uv}, v + u = {vu}")
    print(f"Aksioma Komutatif terpenuhi: {is_equal}")
    return is_equal

# Aksioma 4: Identitas Aditif (Additive Identity)
def additive_identity(u):
    """
    Menghitung u + 0. Vektor nol untuk R^3 adalah [0, 0, 0].
    """
    zero_vector = np.array([0, 0, 0])
    result = u + zero_vector
    is_identity = np.array_equal(result, u)
    print(f"u + [0, 0, 0] = {result}")
    print(f"Aksioma Identitas Aditif terpenuhi: {is_identity}")
    return is_identity

# Aksioma 5: Invers Aditif (Additive Inverse)
def additive_inverse(u):
    """
    Menghitung u + (-u) yang harus menghasilkan vektor nol.
    """
    neg_u = -u
    result = u + neg_u
    zero_vector = np.array([0, 0, 0])
    is_zero = np.array_equal(result, zero_vector)
    print(f"u: {u}, Invers (-u): {neg_u}")
    print(f"u + (-u) = {result}")
    print(f"Aksioma Invers Aditif terpenuhi: {is_zero}")
    return is_zero

# Aksioma 6: Tertutup terhadap Perkalian Skalar (Closure under Scalar Multiplication)
def closure_scalar(k, u):
    """
    Menghitung k * u. Sama seperti penjumlahan, NumPy menjamin
    bahwa hasilnya adalah vektor 3-dimensi.
    """
    result = k * u
    print(f"Hasil Perkalian Skalar {k} * u: {result}")
    return result

# --- Contoh Penggunaan ---

# Definisikan Vektor dan Skalar
vector_u = np.array([1, 2, 3])
vector_v = np.array([-4, 0, 5])
scalar_k = 2.5

print("## Ilustrasi Aksioma Ruang Vektor (dengan R^3 dan NumPy) ##")
print(f"Vektor u: {vector_u}")
print(f"Vektor v: {vector_v}")
print(f"Skalar k: {scalar_k}\n")

# Penjumlahan
print("--- Penjumlahan Vektor ---")
closure_addition(vector_u, vector_v)
print("-" * 20)
commutativity(vector_u, vector_v)
print("-" * 20)
additive_identity(vector_u)
print("-" * 20)
additive_inverse(vector_u)
print("-" * 20)

# Perkalian Skalar
print("--- Perkalian Skalar ---")
closure_scalar(scalar_k, vector_u)