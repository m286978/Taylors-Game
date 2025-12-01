
import pygame
from game_background import *
from random import randint, choice
from width_height import *


class Pillars(pygame.sprite.Sprite):
    def __init__(self, x):
        super().__init__()
        self.x= x
        self.vx = 2

        self.start_game = True
        self.scored = False

        self.top_image = pygame.image.load('assets/PNG/rockIceDown.png').convert_alpha()
        self.bottom_image = pygame.image.load('assets/PNG/rockIce.png').convert_alpha()

        gap_y =300
        gap_size = 150

        self.top_rect = self.top_image.get_rect(bottomright=(x,gap_y - gap_size// 2))
        self.bottom_rect = self.bottom_image.get_rect(topright=(x, gap_y + gap_size // 2))
    
        self.image = self.top_image
        self.rect = self.top_rect.copy()

    
    
    def update(self):
        if self.start_game:
            self.top_rect.x -= self.vx
            self.bottom_rect.x -= self.vx
            self.rect.x = self.top_rect.x

        else:
            self.vx = 0

    def check_event(self,event):
        if event.type == pygame.KEYDOWN: #key must be pressed
            if event.key in (pygame.K_SPACE, pygame.K_w):
                self.start_game = True #if key pressed is W
                self.vx = 4

    def draw(self, screen):
         screen.blit(self.top_image, self.top_rect)
         screen.blit(self.bottom_image, self.bottom_rect)