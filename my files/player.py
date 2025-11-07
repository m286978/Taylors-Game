import pygame
from game_background import *
from width_height import *
import math 
from pillar_movement import Pillars

class Player(pygame.sprite.Sprite):
    def __init__(self, pillars , background, x = 100, y= HEIGHT /2 ):
        super().__init__()
        pygame.sprite.Sprite.__init__(self)
        self.x = x
        self.y = y
        self.pillars = pillars
        self.vx = 1
        self.vy = 3

        self.base_image = pygame.image.load('assets/kenney_space-shooter-redux/PNG/playerShip1_blue.png')
        self.base_image = pygame.transform.flip(self.base_image, 1,1)
        self.image = pygame.transform.rotozoom(self.base_image, 0, 1)
        self.rect = self.image.get_rect(center =(self.x,self.y))

        self.score = 0
        self.score_sound = pygame.mixer.Sound('assets/kenney_space-shooter-redux/Bonus/sfx_zap.ogg')
        self.hit_sound = pygame.mixer.Sound('assets/kenney_space-shooter-redux/Bonus/sfx_twoTone.ogg')
        self.theta = 0
        self.background = background

    def get_theta(self):
        # get our theta based on our vx and vy
        self.theta = math.atan2(-self.vy,self.vx)

    def check_boundaries(self):
        # make sure the fish remains in boundaries
        y_bounds = (0,HEIGHT)
        x_bounds = (0,WIDTH)

    def update(self):
        self.x += self.vx
        gravity = 0.5
        self.vy += gravity
        self.y += self.vy
        # update the rect
        self.rect.center = (self.x, self.y)

        # check bounds
        self.check_boundaries()

        # update the rotation
        self.get_theta()

        # check for good collision
        colliding_bird = pygame.sprite.spritecollide(self,self.pillars,0)
        # check and see if a collision occured
        if colliding_bird:
            # play sound
            self.score_sound.play()
            self.score +=10
            # move the collided fish to the right of the screen
            for f in colliding_bird:
                f.x = WIDTH+100
                f.y = randint(0,HEIGHT)
        

    def check_event(self, event):
        # pass an event and check for key moves
        if event.type == pygame.KEYDOWN:
            if event.key in (pygame.K_SPACE, pygame.K_w):
                self.vy = -5
    
            # we got a keydown event
            #check and see if it was W key
        1 
        
            
                # player goes up
            # check and see if it was a S key
            #if event.key == pygame.K_s:
                # player goes down
               # self.vy  += 0.5
            # move left and right
            #if event.key == pygame.K_a:
                # player goes back
                #self.vx += 4
            #if event.key == pygame.K_d:
                # player goes forward
                #self.vx += 0.5

    def draw(self, screen):
        #self.rect = self.image.get_rect(center=self.rect.center)
        screen.blit(self.image, self.rect)



        