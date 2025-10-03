import pygame
import sys


pygame.init()

screen_width = 800
screen_height = 600

screen = pygame.display.set_mode((screen_width, screen_height))

pygame.display.set_caption("My First Game Screen")

background_color = (30, 144, 255)  # Dodger Blue

running = True
while running:

    for event in pygame.event.get():
        if event.type == pygame.QUIT:
            running = False
    screen.fill(background_color)
    pygame.display.flip()

pygame.quit()
sys.exit()

