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


background = make_background()

#pillars are made over the background.
pillars = make_pillars(background)



<<<<<<< HEAD
#player takes into account the pillar rect and the background
=======
#player = Player(pillars, background, x=100, y= HEIGHT/2)
>>>>>>> bd501c3 (Secured a game over screen and removed the character boundary.)
player = Player(pillars,background)


title = Score_Text()

while running:
    # poll for events
    # pygame.QUIT event means the user clicked X to close your window
    for event in pygame.event.get():
        if event.type == pygame.QUIT:
            running = False

        player.check_event(event) #check if the game is still running.
   
<<<<<<< HEAD
    player.update() 
     # handles movement

=======
    #pillars.update()
    player.update() 
     # handles movement
>>>>>>> bd501c3 (Secured a game over screen and removed the character boundary.)
    
    screen.blit(background, (0, 0))
         #as we are looping over pillars, we want it to update and be drawn onto the screen.
    for p in pillars:
        p.update()
        p.draw(screen)
    
<<<<<<< HEAD
        #draw the player onto our screen 
=======
    #pillars.draw(screen)

>>>>>>> bd501c3 (Secured a game over screen and removed the character boundary.)
    player.draw(screen)

        #update the score according to the players score
    title.update()
    title.update_score(player.score)

    title.draw(screen)

    if player.game_over:
<<<<<<< HEAD
            #if the players rect touches the pillar rect, the pillars looping over will stop moving, and the player will have a falling animation.
            for p in pillars: 
                 p.vx = 0
                 p.vy = 0
            
            player.vx = 0
            player.vy = 10

            if player.game_over:
                 #if the player touches the pillar rect, a final score screen will be displayed.
                 title.update_final_score(player.score)
                 title.draw(screen, game_over = True)
                 player.vy = 10
=======
            for p in pillars: 
                 p.vx = 0
                 p.vy = 0

            player.vx = 0
            player.vy = 10
            if player.game_over:
                 title.update_final_score(player.score)
                 title.draw(screen, game_over = True)
>>>>>>> bd501c3 (Secured a game over screen and removed the character boundary.)

            else:
                 title.draw(screen)
                 
        
    pygame.display.flip()



    clock.tick(60)
  # limits FPS to 60

pygame.quit()

