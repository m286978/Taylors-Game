
import pygame
from game_background import *
from random import randint, choice
from width_height import *
from character import Player

class Pillars(pygame.sprite.Sprite):
    def __init__(self, background, x=0, y=HEIGHT - HEIGHT/2):
        pygame.sprite.Sprite.__init__(self)
        self.x= x
        self.y = y
        self.vy = 0
        self.vx= 3
        self.start_game = False
      
        self.base_image = pygame.image.load('assets/PNG/rockIce.png')
        self.base_image = pygame.transform.scale_by(self.base_image, 1.18)
        self.image= pygame.transform.flip(self.base_image, 0,1)
        self.inverted_image = pygame.transform.flip(self.image, 0, 1)
        self.rect = self.image.get_rect(center=(self.x,self.y))

    
    def update(self):
        Player.update(self)
        if self.start_game:
            self.vy = 1
        else:
            self.vy =0

    def check_event(self,event):
        if event.type == pygame.KEYDOWN: #key must be pressed
            if event.key in (pygame.K_SPACE, pygame.K_w):
                self.start_game = True #if key pressed is W
                self.vx

    def draw(self, screen):
         self.rect = self.image.get_rect(center=self.rect.center)
         screen.blit(self.image, self.rect)