###https://github.com/ImKennyYip/flappy-bird-python/blob/master/flappybird.py
import pygame
from game_background import *
from width_height import *
import math 
#from pillar_movement import Pillars

class Player(pygame.sprite.Sprite):
    def __init__(self, pillars, background, x = 100, y= HEIGHT /2):
        super().__init__()
        self.x = x
        self.y = y
        self.vx = 0
        self.vy = 0
        self.gravity = 0.4
        self.jump = -4
        self.start_game = False

        self.base_image = pygame.image.load('assets/kenney_space-shooter-redux/PNG/playerShip1_blue.png')
        self.base_image = pygame.transform.rotate(self.base_image, 270)
        self.image = pygame.transform.rotozoom(self.base_image, 0, 0.8)
        self.rect = self.image.get_rect(center =(self.x,self.y))
        self.score=0
        self.score_sound = pygame.mixer.Sound('assets/kenney_space-shooter-redux/Bonus/sfx_zap.ogg')
        self.hit_sound = pygame.mixer.Sound('assets/kenney_space-shooter-redux/Bonus/sfx_twoTone.ogg')
        self.theta = 0
        self.background = background

        self.pillars = pillars


    def get_theta(self):
        # get our theta based on our vx and vy
        self.theta = math.atan2(-self.vy,self.vx)

    def check_boundaries(self):
        # make sure the fish remains in boundaries
        if self.y > HEIGHT:
            self.y = HEIGHT
            self.vy = 0
        if self.x > WIDTH:
            self.x = WIDTH
            self.vx = 0

    def update(self):
        if self.start_game:
            gravity = 0.4
            self.vy += gravity
            self.y += self.vy
        # update the rect
        self.rect.center = (self.x, self.y)

        # check bounds
        self.check_boundaries()

        # update the rotation
        self.get_theta()

        # check for good collision
        # if pygame.sprite.spritecollide(self, self.pillars,True):
        #     self.hit_sound.play()
        # # check and see if a collision occured
        # for pillar in self.pillars:
        #     if pillar.scored == False and self.x > pillar.x:
        #         self.score += 1
        #         pillar.scored = True 
        #         self.score_sound.play()


        #return pygame.sprite.collide_mask(self.rect_player, self.pillars, False)

    def check_event(self, event):
        # pass an event and check for key moves

        if event.type == pygame.KEYDOWN: #key must be pressed
            if event.key in (pygame.K_SPACE, pygame.K_w):
                self.start_game = True #if key pressed is W
                self.vy = -4
                
                
    def draw(self, screen):
        #self.rect = self.image.get_rect(center=self.rect.center)
        screen.blit(self.image, self.rect)



        