#main code

import pygame
from random import randint
from width_height import *
from game_background import make_background
from character import Player
from pillar_movement import Pillars
from score import Score_Text

pygame.init()


screen = pygame.display.set_mode((WIDTH, HEIGHT))
pygame.display.set_caption("Starry Night")
clock = pygame.time.Clock()
running = True

#scores = 
pillars = []
background = make_background()

#player = Player(pillars, background, x=100, y= HEIGHT/2)
player = Player(background,x=100, y= HEIGHT/2)

pillars = Pillars(background, pillar_vx=-3, pillar_vy=0  )


title = Score_Text()

while running:
    # poll for events
    # pygame.QUIT event means the user clicked X to close your window
    for event in pygame.event.get():
        if event.type == pygame.QUIT:
            running = False

        player.check_event(event)
  
    player.update()  # handles movement
    screen.blit(background, (0, 0))
    pillars.draw(screen)
    player.draw(screen)
    title.update()
    title.update_score(player.score)
    title.draw(screen)
    pygame.display.flip()



    clock.tick(60)
  # limits FPS to 60

pygame.quit()

