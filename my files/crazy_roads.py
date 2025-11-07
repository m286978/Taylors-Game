#main code

import pygame
from random import randint
from width_height import *
from game_background import make_background
##from player import Player
from pillar_movement import Pillars

pygame.init()


screen = pygame.display.set_mode((WIDTH, HEIGHT))
pygame.display.set_caption("Starry Night")
clock = pygame.time.Clock()
running = True

#player = Player(pillars, background, x=100, y= HEIGHT/2)


background = make_background()
while running:
    # poll for events
    # pygame.QUIT event means the user clicked X to close your window
    for event in pygame.event.get():
        if event.type == pygame.QUIT:
            running = False

 #simplifies the process of loading tiles, by using a var


    screen.blit(background, (0,0))
    pygame.display.flip()

    clock.tick(60)
  # limits FPS to 60

pygame.quit()

