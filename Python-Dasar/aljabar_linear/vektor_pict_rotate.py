import pygame
import numpy as np
import math

pygame.init()

# --- Window setup ---
WIDTH, HEIGHT = 900, 600
screen = pygame.display.set_mode((WIDTH, HEIGHT))
pygame.display.set_caption("Zoom & Rotation (Matrix Transform)")

# --- Colors ---
WHITE = (255, 255, 255)
GRAY = (50, 50, 50)
BLUE = (80, 150, 255)
RED = (255, 80, 80)
GREEN = (100, 220, 100)

# --- Load Image ---
image = pygame.image.load("tiger.jpg")  # ganti dengan gambar Anda
orig_w, orig_h = image.get_size()

# Scaling
scale = 1.0
target_scale = 1.0

# Rotation (in degrees)
angle = 0
target_angle = 0

clock = pygame.time.Clock()

# --- Buttons ---
zoom_in_btn  = pygame.Rect(50, 500, 150, 60)
zoom_out_btn = pygame.Rect(250, 500, 150, 60)
rot_left_btn = pygame.Rect(500, 500, 150, 60)
rot_right_btn = pygame.Rect(700, 500, 150, 60)

font = pygame.font.SysFont("Arial", 26)

def draw_button(rect, text, color):
    pygame.draw.rect(screen, color, rect, border_radius=10)
    label = font.render(text, True, WHITE)
    screen.blit(label, (rect.x + 15, rect.y + 15))

running = True
while running:
    for event in pygame.event.get():
        if event.type == pygame.QUIT:
            running = False

        if event.type == pygame.MOUSEBUTTONDOWN:
            if zoom_in_btn.collidepoint(event.pos):
                target_scale += 0.2
            if zoom_out_btn.collidepoint(event.pos):
                target_scale -= 0.2
                if target_scale < 0.2:
                    target_scale = 0.2

            if rot_left_btn.collidepoint(event.pos):
                target_angle += 15  # putar kiri 15°
            if rot_right_btn.collidepoint(event.pos):
                target_angle -= 15  # putar kanan 15°

    # --- Smooth scaling animation ---
    scale += (target_scale - scale) * 0.1

    # --- Smooth rotation animation ---
    angle += (target_angle - angle) * 0.2

    # --- MATRIX ROTATION ---
    theta = math.radians(angle)
    R = np.array([
        [math.cos(theta), -math.sin(theta)],
        [math.sin(theta),  math.cos(theta)]
    ])

    # Hanya untuk menunjukkan matematikanya:
    # Titik (1,0) setelah rotasi
    rotated_point = R @ np.array([1, 0])

    # --- Apply scaling using matrix ---
    S = np.array([[scale, 0], [0, scale]])
    new_size = S @ np.array([orig_w, orig_h])
    new_w, new_h = int(new_size[0]), int(new_size[1])

    # --- Apply visual transform ---
    scaled_image = pygame.transform.scale(image, (new_w, new_h))
    rotated_image = pygame.transform.rotate(scaled_image, angle)

    screen.fill(GRAY)

    # Center the rotated image
    rect = rotated_image.get_rect(center=(WIDTH // 2, HEIGHT // 2 - 30))
    screen.blit(rotated_image, rect)

    # Draw buttons
    draw_button(zoom_in_btn, "Zoom In", BLUE)
    draw_button(zoom_out_btn, "Zoom Out", RED)
    draw_button(rot_left_btn, "Rotate Left", GREEN)
    draw_button(rot_right_btn, "Rotate Right", GREEN)

    pygame.display.flip()
    clock.tick(60)

pygame.quit()
