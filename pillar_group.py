#make a pillar group from the singular pillar in pillar_movement
import pygame
from game_background import *
from pillar_movement import Pillars
from width_height import *
from random import choice, randint

def make_pillars(background):
    pillars=pygame.sprite.Group()
    spacing = 150
    num_pillars = 100
    player_gap_min = 100
    player_gap_max = 200

    for i in range(num_pillars):
        gap_height = randint(player_gap_min, player_gap_max)
        bottom_height = randint(HEIGHT + gap_height, player_gap_max)
        top_height =  randint(HEIGHT-gap_height,player_gap_min)

        pillar_x = 1000 + i * spacing #i= each loop, we will multiply the loop num by 150 to create spacing. 150 pixels * loop num (i) = spacing for each pillar.
        top_pillar = Pillars(background, pillar_x, y=0)
        top_pillar.rect = top_pillar.image.get_rect(midbottom=(pillar_x, top_height))
        pillars.add(top_pillar)
       
       
        #Create bottom pillar

       
        bottom_pillar_x = 1000 + i * spacing
        bottom_pillar = Pillars(background, bottom_pillar_x, y=0)
        bottom_pillar.image = pygame.transform.flip(bottom_pillar.image, False, True)  # flip vertically
        bottom_pillar.rect = bottom_pillar.image.get_rect(bottomleft=(pillar_x, bottom_height))
        pillars.add(bottom_pillar)

    return pillars 

