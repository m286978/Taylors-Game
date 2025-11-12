import pygame
from width_height import *


class Score_Text():
    def __init__(self):
        # load up a font
        self.title_font = pygame.font.Font('assets/kenney_space-shooter-redux/Bonus/kenvector_future_thin.ttf', 100)
        self.text_font = pygame.font.Font('assets/kenney_space-shooter-redux/Bonus/kenvector_future_thin.ttf', 50)

        self.blue = (82, 250, 255)
        # make a STARRY BIRD TITLE surface
        self.title_surface = self.title_font.render('STARRY BIRD', 1, self.blue)
        self.text_surface = self.text_font.render("PRESS 'W' TO PLAY",0.5,self.blue)
        self.title_rect = self.title_surface.get_rect()
        self.text_rect = self.text_surface.get_rect()
        self.title_rect.center = (WIDTH//2, HEIGHT//2)
        self.text_rect.center = (WIDTH//2, HEIGHT //1.5)
        self.birth_time = pygame.time.get_ticks()
        self.death_time = 5000

        # make a score font / surface
        self.score_font = pygame.font.Font('assets/kenney_space-shooter-redux/Bonus/kenvector_future_thin.ttf', 40)

        self.black = (80,0,200)
        self.score_surface = self.score_font.render('0',1,self.black)

    def update_score(self, score):
        self.score_surface = self.score_font.render(f"{score}",1,self.black)


    def update(self):
        # adjust the alpha based on the age of our text
        current_age = pygame.time.get_ticks() - self.birth_time
        current_age_percent = current_age/self.death_time
        # set the correct alpha
        self.title_surface.set_alpha(255 - current_age_percent * 255)
        self.text_surface.set_alpha(255 - current_age_percent * 255)



    def draw(self, screen):
        screen.blit(self.title_surface, self.title_rect)
        screen.blit(self.text_surface, self.text_rect)
        screen.blit(self.score_surface, (20,20))