import pygame
from game_background import *
from width_height import *
import math 
from pillar_movement import Pillars

class Player(pygame.sprite.Sprite):
    def __init__(self, pillars , background, x = 100, y= HEIGHT /2 ):
        super().__init__(pillars,)
        pygame.sprite.Sprite.__init__(self)
        self.x = x
        self.y = y
        pillars = Pillars
        self.pillars = pillars
        self.vx = 0
        self.vy = 0 
        self.base_image = pygame.image.load('assets/kenney_space-shooter-redux/PNG/playerShip1_blue.png')
        self.image = pygame.transform.rotozoom(self.base_image, 0, 1.2)
        self.rect = self.image.get_rect()
        self.score = 0
        self.score_sound = pygame.mixer.Sound('assets/kenney_space-shooter-redux/Bonus/sfx_zap.ogg')
        self.hit_sound = pygame.mixer.Sound('assets/kenney_space-shooter-redux/Bonus/sfx_twoTone.ogg')
        self.theta=0
        self.background = background

    def check_event(self, event):
        # pass an event and check for key moves
        if event.type == pygame.KEYDOWN:
            # we got a keydown event
            # check and see if it was W key
            if event.key == pygame.K_w:
                self.vy += -2
                # player goes up
            # check and see if it was a S key
            if event.key == pygame.K_s:
                # player goes down
                self.vy  += 2
            # move left and right
            if event.key == pygame.K_a:
                # player goes back
                self.vx += -2
            if event.key == pygame.K_d:
                # player goes forward
                self.vx += 2

    def get_theta(self):
        # get our theta based on our vx and vy
        self.theta = math.atan2(-self.vy,self.vx)

    def check_boundaries(self):
        # make sure the fish remains in boundaries
        y_bounds = (0,HEIGHT)
        x_bounds = (0,WIDTH)
        
    def draw(self, screen):
        self.rect = self.image.get_rect(center=self.rect.center)
        screen.blit(self.image, self.rect)



        