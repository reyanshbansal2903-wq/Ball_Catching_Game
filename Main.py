import pygame
import random
import sys

# Initialize Pygame
pygame.init()

# Screen settings
WIDTH = 600
HEIGHT = 400
screen = pygame.display.set_mode((WIDTH, HEIGHT))
pygame.display.set_caption("Catch the Falling Object")

# Colours
WHITE = (255, 255, 255)
RED = (255, 0, 0)
BROWN = (139, 69, 19)
BLACK = (0, 0, 0)

# Game variables
basket_width = 100
basket_height = 20
basket_x = WIDTH // 2 - basket_width // 2
basket_y = HEIGHT - basket_height - 10
basket_speed = 7

apple_radius = 20
apple_x = random.randint(apple_radius, WIDTH - apple_radius)
apple_y = -apple_radius
apple_speed = 5

score = 0
lives = 3