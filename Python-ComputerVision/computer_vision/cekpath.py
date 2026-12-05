import os

# Menggabungkan dua komponen
# Pada Windows, output: 'folder\subfolder'
# Pada Linux/macOS, output: 'folder/subfolder'
path1 = os.path.join('folder', 'subfolder')
print(path1)

# Menggabungkan beberapa komponen
# Output akan disesuaikan dengan OS yang digunakan
path2 = os.path.join('users', 'admin', 'documents', 'file.txt')
print(path2)

# Menggabungkan dengan path absolut
# Jika salah satu komponen adalah path absolut (dimulai dengan '/' atau 'C:'), 
# maka komponen sebelumnya akan diabaikan.
path3 = os.path.join('C:\\Users\\', 'Desktop', 'file.jpg')
path4 = os.path.join('dir1', '/home/user/dir2')

print(f"Path 3: {path3}") 
print(f"Path 4: {path4}")