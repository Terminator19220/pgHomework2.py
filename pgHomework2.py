import pygame
import sys

# Initialize Pygame
pygame.init()

# Screen dimensions
WIDTH, HEIGHT = 800, 600
screen = pygame.display.set_mode((WIDTH, HEIGHT))
pygame.display.set_caption("Rectangle and Text Example")

# Colors
WHITE = (255, 255, 255)
GREEN = (0, 200, 0)
BLACK = (0, 0, 0)

# Font setup
font = pygame.font.SysFont(None, 48)
text_surface = font.render("Hello, Pygame!", True, BLACK)

# Rectangle setup
rect_x, rect_y = 300, 250
rect_width, rect_height = 200, 100
rectangle = pygame.Rect(rect_x, rect_y, rect_width, rect_height)

# Game loop
clock = pygame.time.Clock()
running = True
while running:
    clock.tick(60)  # 60 FPS
    for event in pygame.event.get():
        if event.type == pygame.QUIT:
            running = False

    # Drawing
    screen.fill(WHITE)
    pygame.draw.rect(screen, GREEN, rectangle)
    screen.blit(text_surface, (rect_x + 10, rect_y + 30))  # Position text inside rectangle
    pygame.display.flip()

# Quit Pygame
pygame.quit()
sys.exit()
