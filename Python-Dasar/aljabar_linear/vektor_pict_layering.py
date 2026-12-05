import pygame
import numpy as np
import math

pygame.init()

# --- Window setup ---
WIDTH, HEIGHT = 1000, 650
screen = pygame.display.set_mode((WIDTH, HEIGHT))
pygame.display.set_caption("Zoom, Rotate & Layering (Matrix Transform)")

# --- Colors ---
WHITE = (255, 255, 255)
GRAY = (40, 40, 40)
BLUE = (90, 150, 255)
RED = (255, 80, 80)
GREEN = (120, 220, 120)
YELLOW = (255, 220, 100)

# --- Load Multiple Images (Layers) ---
layer_files = ["tiger.png", "cat.png", "zebra.png"]  # ganti sesuai file Anda
layers = []

for f in layer_files:
    try:
        img = pygame.image.load(f)
        w, h = img.get_size()
        layers.append({
            "image": img,
            "orig_w": w,
            "orig_h": h,
            "scale": 1.0,
            "target_scale": 1.0,
            "angle": 0,
            "target_angle": 0,
            "offset": np.array([0, 0], dtype=float)  # offset posisi layer (translate)
        })
    except:
        pass

clock = pygame.time.Clock()
font = pygame.font.SysFont("Arial", 24)

# Active layer index
active_layer = 0

# --- Buttons ---
zoom_in_btn  = pygame.Rect(50, 550, 160, 60)
zoom_out_btn = pygame.Rect(230, 550, 160, 60)
rot_left_btn = pygame.Rect(420, 550, 160, 60)
rot_right_btn = pygame.Rect(600, 550, 160, 60)
next_layer_btn = pygame.Rect(800, 550, 160, 60)


def draw_button(rect, text, color):
    pygame.draw.rect(screen, color, rect, border_radius=10)
    label = font.render(text, True, WHITE)
    screen.blit(label, (rect.x + 10, rect.y + 15))

running = True
while running:
    for event in pygame.event.get():
        if event.type == pygame.QUIT:
            running = False

        if event.type == pygame.MOUSEBUTTONDOWN:
            if zoom_in_btn.collidepoint(event.pos):
                layers[active_layer]["target_scale"] += 0.2
            if zoom_out_btn.collidepoint(event.pos):
                layers[active_layer]["target_scale"] -= 0.2
                if layers[active_layer]["target_scale"] < 0.2:
                    layers[active_layer]["target_scale"] = 0.2

            if rot_left_btn.collidepoint(event.pos):
                layers[active_layer]["target_angle"] += 15
            if rot_right_btn.collidepoint(event.pos):
                layers[active_layer]["target_angle"] -= 15

            if next_layer_btn.collidepoint(event.pos):
                active_layer = (active_layer + 1) % len(layers)

    screen.fill(GRAY)

    # Draw all layers
    for i, L in enumerate(layers):
        # Smooth Lerp
        L["scale"] += (L["target_scale"] - L["scale"]) * 0.1
        L["angle"] += (L["target_angle"] - L["angle"]) * 0.2

        # Matrix Rotation
        theta = math.radians(L["angle"])
        R = np.array([
            [math.cos(theta), -math.sin(theta)],
            [math.sin(theta),  math.cos(theta)]
        ])

        # Matrix Scaling
        S = np.array([
            [L["scale"], 0],
            [0, L["scale"]]
        ])

        new_size = S @ np.array([L["orig_w"], L["orig_h"]])
        new_w, new_h = int(new_size[0]), int(new_size[1])

        # Apply transform visually
        scaled_image = pygame.transform.scale(L["image"], (new_w, new_h))
        rotated_image = pygame.transform.rotate(scaled_image, L["angle"])

        rect = rotated_image.get_rect(center=(WIDTH // 2 + int(L["offset"][0]), HEIGHT // 2 - 50 + int(L["offset"][1])))

        # Active layer highlight
        if i == active_layer:
            pygame.draw.rect(screen, (255, 255, 255), rect, 2)

        screen.blit(rotated_image, rect)

    # Draw UI buttons
    draw_button(zoom_in_btn, "Zoom In", BLUE)
    draw_button(zoom_out_btn, "Zoom Out", RED)
    draw_button(rot_left_btn, "Rotate Left", GREEN)
    draw_button(rot_right_btn, "Rotate Right", GREEN)
    draw_button(next_layer_btn, "Next Layer", YELLOW)

    # Active layer label
    label = font.render(f"Active Layer: {active_layer+1}/{len(layers)}", True, WHITE)
    screen.blit(label, (800, 510))

    pygame.display.flip()
    clock.tick(60)

pygame.quit()