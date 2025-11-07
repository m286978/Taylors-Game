import pygame
from game_background import *
from random import randint, choice
from width_height import *

class Pillars():
    def __init__(self, pillar_vx, pillar_vy = 0):
        pillar_vx = randint(-4,-1)
        pillar_vy = 0
        self.vx = pillar_vx
        self.vy = pillar_vy
        self.rect = self.image.get_rect()


    def draw(self, screen):
        self.rect = self.image.get_rect(center=self.rect.center)
        screen.blit(self.image, self.rect)