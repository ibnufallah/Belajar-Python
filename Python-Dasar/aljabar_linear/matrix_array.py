import pandas 
import matplotlib 
import numpy 

# Program penjumlahan dua matriks menggunakan array (tanpa library)

# --- Input matriks pertama ---
baris = int(input("Masukkan jumlah baris: "))
kolom = int(input("Masukkan jumlah kolom: "))

print("\nMasukkan elemen-elemen matriks A:")
A = []
for i in range(baris):
    baris_data = []
    for j in range(kolom):
        nilai = int(input(f"A[{i}][{j}] = "))
        baris_data.append(nilai)
    A.append(baris_data)

print("\nMasukkan elemen-elemen matriks B:")
B = []
for i in range(baris):
    baris_data = []
    for j in range(kolom):
        nilai = int(input(f"B[{i}][{j}] = "))
        baris_data.append(nilai)
    B.append(baris_data)

# --- Proses penjumlahan ---
C = []
for i in range(baris):
    baris_data = []
    for j in range(kolom):
        hasil = A[i][j] + B[i][j]
        baris_data.append(hasil)
    C.append(baris_data)

# --- Output hasil ---
print("\nHasil penjumlahan matriks (C = A + B):")
for i in range(baris):
    for j in range(kolom):
        print(C[i][j], end="\t")
    print()
