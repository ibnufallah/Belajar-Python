import pygame
import numpy as np

pygame.init()

# --- Window setup ---
WIDTH, HEIGHT = 800, 600
screen = pygame.display.set_mode((WIDTH, HEIGHT))
pygame.display.set_caption("Animasi Scaling Gambar (Matrix Transform)")

# --- Load Image ---
image = pygame.image.load("tiger.jpg")   # ganti dengan gambar Anda
orig_w, orig_h = image.get_size()

# --- Scaling variables ---
scale = 1.0
scale_speed = 0.001
scale_direction = 1   # 1 = membesar, -1 = mengecil

clock = pygame.time.Clock()

running = True
while running:
    for event in pygame.event.get():
        if event.type == pygame.QUIT:
            running = False

    # --- Update scale factor ---
    scale += scale_speed * scale_direction

    # Balik arah jika terlalu besar/kecil
    if scale > 2.5:
        scale_direction = -1
    elif scale < 0.5:
        scale_direction = 1

    # --- Hitung skala menggunakan matriks ---
    S = np.array([
        [scale, 0],
        [0, scale]
    ])

    # Hitung ukuran baru (width, height)
    new_size = S @ np.array([orig_w, orig_h])
    new_w, new_h = int(new_size[0]), int(new_size[1])

    # --- Transformasi gambar ---
    scaled_image = pygame.transform.scale(image, (new_w, new_h))

    # --- Render ---
    screen.fill((40, 40, 40))

    # Tampilkan di tengah layar
    x = (WIDTH - new_w) // 2
    y = (HEIGHT - new_h) // 2
    screen.blit(scaled_image, (x, y))

    pygame.display.flip()
    clock.tick(60)

pygame.quit()
