#make a pillar group from the singular pillar in pillar_movement
import pygame
from game_background import *
from pillar_movement import Pillars
from width_height import *
from random import choice, randint

def make_pillars(background):
    """Loops over our pillar sprite group."""
    pillars=pygame.sprite.Group()
<<<<<<< HEAD
=======

    spacing = 250
>>>>>>> bd501c3 (Secured a game over screen and removed the character boundary.)
    num_pillars = 100
    x_pos = WIDTH

    for i in range(num_pillars):
        pillar_group = Pillars(x=x_pos)
        pillars.add(pillar_group)
        x_pos += randint(200 , 350)
    return pillars 

