import os 
import cv2 

# read image (img)
# img = cv2.imread('biawak.jpg')
input_path = os.path.join('c:\lab\python\computer_vision','biawak.jpg')
img = cv2.imread(input_path)

# --- Tambahkan pengecekan ini! ---
if img is None:
    print(f"Error: Gagal memuat gambar dari path: {input_path}")
    print("Silakan periksa apakah file tersebut ada dan path-nya benar.")
else:
    # Jika gambar berhasil dimuat, baru simpan ke file output
    # write image
    output_path = os.path.join('c:\lab\python\computer_vision', 'biawak_out.jpg')
    cv2.imwrite(output_path, img)
    print(f"Gambar berhasil disimpan ke: {output_path}")
 
# visualize image 
cv2.imshow('Patung Biawak', img)
cv2.waitKey(5000)   #5000 = 5 detik
