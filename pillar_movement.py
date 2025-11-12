
import pygame
from game_background import *
from random import randint, choice
from width_height import *
from character import Player

class Pillars(pygame.surface.Surface):
    def __init__(self, pillar_vx, pillar_vy = 0, pil_x= WIDTH-200, pil_y=0):
        self.vx = pillar_vx
        self.vy = pillar_vy
        pillar_vx = randint(-4,-1)
        pillar_vy = 0
        self.pil_x =
        self.image = pygame.image.load('assets/PNG/rockIce.png')
        self.rect = self.image.get_rect(center=(self.x,self.y))

        
        self.image = pygame.image.load(self.rect).convert_alpha()
        self.image = pygame.transform.scale_by(self.image,1.18)
        self.image= pygame.transform.flip(self.image, 0,1)
        self.inverted_image = pygame.transform.flip(self.image, 0, 1)

    
    
    def update(self):
        Player.update(self)
        if self.start_game:
            pillar_vx
        else:
            pillar_vx =0

    

    # def pillars_movement():
    #     num_rocks = 5
    #     player_gap = 180
    #     rock_width = self.image.get_width()
    #     pillar_gap = 50


    #     tot_width = num_rocks * rock_width + (num_rocks - 1) * pillar_gap
    #     start_pillar = (WIDTH - tot_width ) // 2

   

    #     for i in range(num_rocks):
    #     #rnadomize height for ice
    #         x = start_pillar + i * (rock_width + pillar_gap)
    #         top_height = randint(100, HEIGHT - player_gap - 100)
    #         bottom_height =  HEIGHT - (top_height + player_gap)
    #         y_top = 0
    #         y_bottom = (top_height + player_gap)
        
    #         rock_up_scaled = pygame.transform.scale(self.image, (rock_width, top_height))
    #         rock_down_scaled = pygame.transform.scale(self.image, (rock_width, bottom_height))

    #         background.blit(rock_up_scaled, (x, y_top))
    #         background.blit(rock_down_scaled, (x, y_bottom))
    #         return background




    def draw(self, screen):
         self.rect = self.image.get_rect(center=self.rect.center)
         screen.blit(self.image, self.rect)