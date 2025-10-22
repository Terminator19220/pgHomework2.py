import pygame
import sys

# Initialize Pygame
pygame.init()

# Screen dimensions
WIDTH, HEIGHT = 800, 600
screen = pygame.display.set_mode((WIDTH, HEIGHT))
pygame.display.set_caption("Rectangle Sprite Game")

# Colors
WHITE = (255, 255, 255)
RED = (255, 0, 0)
BLUE = (0, 0, 255)

# Sprite dimensions
RECT_WIDTH, RECT_HEIGHT = 50, 50

# Initial positions
player_pos = pygame.Rect(100, 100, RECT_WIDTH, RECT_HEIGHT)
static_pos = pygame.Rect(300, 300, RECT_WIDTH, RECT_HEIGHT)

# Movement speed
speed = 5

# Game loop
clock = pygame.time.Clock()
running = True
while running:
    clock.tick(60)  # Limit to 60 FPS
    for event in pygame.event.get():
        if event.type == pygame.QUIT:
            running = False

    # Key presses
    keys = pygame.key.get_pressed()
    if keys[pygame.K_LEFT]:
        player_pos.x -= speed
    if keys[pygame.K_RIGHT]:
        player_pos.x += speed
    if keys[pygame.K_UP]:
        player_pos.y -= speed
    if keys[pygame.K_DOWN]:
        player_pos.y += speed

    # Drawing
    screen.fill(WHITE)
    pygame.draw.rect(screen, RED, player_pos)
    pygame.draw.rect(screen, BLUE, static_pos)
    pygame.display.flip()

# Quit Pygame
pygame.quit()
sys.exit()
