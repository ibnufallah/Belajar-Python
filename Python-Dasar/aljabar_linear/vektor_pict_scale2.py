import pygame
import numpy as np

pygame.init()

# --- Window setup ---
WIDTH, HEIGHT = 900, 600
screen = pygame.display.set_mode((WIDTH, HEIGHT))
pygame.display.set_caption("GUI Zoom Image (Matrix Transform)")

# --- Colors ---
WHITE = (255, 255, 255)
GRAY = (50, 50, 50)
BLUE = (80, 150, 255)
RED = (255, 80, 80)

# --- Load Image ---
image = pygame.image.load("tiger.jpg")  # ganti dengan gambar Anda
orig_w, orig_h = image.get_size()

# Scaling value
scale = 1.0
target_scale = 1.0
scale_speed = 0.05

clock = pygame.time.Clock()

# --- Button rectangles ---
zoom_in_btn = pygame.Rect(50, 500, 150, 60)
zoom_out_btn = pygame.Rect(250, 500, 150, 60)

font = pygame.font.SysFont("Arial", 28)

def draw_button(rect, text, color):
    pygame.draw.rect(screen, color, rect, border_radius=10)
    label = font.render(text, True, WHITE)
    screen.blit(label, (rect.x + 20, rect.y + 15))

running = True
while running:
    for event in pygame.event.get():
        if event.type == pygame.QUIT:
            running = False

        if event.type == pygame.MOUSEBUTTONDOWN:
            if zoom_in_btn.collidepoint(event.pos):
                target_scale += 0.2  # tambah target
            if zoom_out_btn.collidepoint(event.pos):
                target_scale -= 0.2
                if target_scale < 0.2:
                    target_scale = 0.2  # batas minimum

    # --- Smooth animation (lerp) ---
    if abs(scale - target_scale) > 0.01:
        scale += (target_scale - scale) * 0.1

    # --- Matriks scaling ---
    S = np.array([
        [scale, 0],
        [0, scale]
    ])

    new_size = S @ np.array([orig_w, orig_h])
    new_w, new_h = int(new_size[0]), int(new_size[1])

    scaled_image = pygame.transform.scale(image, (new_w, new_h))

    # Clear screen
    screen.fill(GRAY)

    # Draw image at center
    x = (WIDTH - new_w) // 2
    y = (HEIGHT - new_h) // 2 - 40
    screen.blit(scaled_image, (x, y))

    # Draw buttons
    draw_button(zoom_in_btn, "Zoom In", BLUE)
    draw_button(zoom_out_btn, "Zoom Out", RED)

    pygame.display.flip()
    clock.tick(60)

pygame.quit()
