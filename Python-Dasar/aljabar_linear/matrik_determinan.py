import numpy as np

def hitung_determinan(matriks):
    """
    Menghitung determinan dari sebuah matriks menggunakan NumPy.

    :param matriks: Matriks yang akan dihitung determinannya (dalam bentuk list of lists).
    :return: Nilai determinan dari matriks.
    """
    try:
        # Mengubah list of lists menjadi array NumPy
        np_matriks = np.array(matriks)

        # Memastikan matriks adalah matriks persegi
        baris, kolom = np_matriks.shape
        if baris != kolom:
            return "Error: Matriks harus matriks persegi (jumlah baris = jumlah kolom)."

        # Menghitung determinan menggunakan np.linalg.det()
        determinan = np.linalg.det(np_matriks)
        return determinan
    except Exception as e:
        return f"Terjadi kesalahan: {e}"

# --- Contoh Penggunaan ---

# 1. Matriks 2x2
matriks_2x2 = [
    [4, 6],
    [3, 8]
]
det_2x2 = hitung_determinan(matriks_2x2)

# 2. Matriks 3x3
# matriks_3x3 = [
#     [2, -1, 4],
#     [-4, 3, 0],
#     [5, -2, 1]
# ]

matriks_3x3 = [
    [2, 1, 3],
    [1, 4, 2],
    [3, 1, 2]
]

det_3x3 = hitung_determinan(matriks_3x3)

# 3. Matriks non-persegi (untuk menguji error handling)
matriks_non_persegi = [
    [1, 2, 3],
    [4, 5, 6]
]
det_non_persegi = hitung_determinan(matriks_non_persegi)

# --- Menampilkan Hasil ---
print(f"Matriks 2x2:\n{np.array(matriks_2x2)}")
print(f"Determinan 2x2: {det_2x2}\n")

print(f"Matriks 3x3:\n{np.array(matriks_3x3)}")
print(f"Determinan 3x3: {det_3x3}\n")

print(f"Matriks Non-Persegi:\n{np.array(matriks_non_persegi)}")
print(f"Determinan Non-Persegi: **{det_non_persegi}**")