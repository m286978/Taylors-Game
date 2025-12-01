#main code

import pygame
from random import randint
from width_height import *
from game_background import make_background
from character import Player
from pillar_group import make_pillars 
from score import Score_Text

pygame.init()


screen = pygame.display.set_mode((WIDTH, HEIGHT))
pygame.display.set_caption("Starry Night")
clock = pygame.time.Clock()
running = True

#scores = 
background = make_background()


pillars = make_pillars(background)



#player = Player(pillars, background, x=100, y= HEIGHT/2)
player = Player(pillars,background)


title = Score_Text()

while running:
    # poll for events
    # pygame.QUIT event means the user clicked X to close your window
    for event in pygame.event.get():
        if event.type == pygame.QUIT:
            running = False

        player.check_event(event)
   
    #pillars.update()
    player.update() 
     # handles movement
    
    screen.blit(background, (0, 0))
    for p in pillars:
        p.update()
        p.draw(screen)
    
    #pillars.draw(screen)

    player.draw(screen)

    title.update()
    title.update_score(player.score)

    title.draw(screen)

    if player.game_over:
            for p in pillars: 
                 p.vx = 0
                 p.vy = 0

            player.vx = 0
            player.vy = 10
            if player.game_over:
                 title.update_final_score(player.score)
                 title.draw(screen, game_over = True)

            else:
                 title.draw(screen)
                 
        
    pygame.display.flip()



    clock.tick(60)
  # limits FPS to 60

pygame.quit()

