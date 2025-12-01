#make a pillar group from the singular pillar in pillar_movement
import pygame
from game_background import *
from pillar_movement import Pillars
from width_height import *
from random import choice, randint

def make_pillars(background):
    pillars=pygame.sprite.Group()

    spacing = 250
    num_pillars = 100
    gap_size = 150

    for i in range(num_pillars):
        x_pos = WIDTH + i * spacing
        y_pos= gap_size
        pillar_group = Pillars(x=x_pos)
        pillars.add(pillar_group)
    return pillars 

