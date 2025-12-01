
import pygame
from game_background import *
from width_height import *
import math 
from pillar_movement import Pillars
from pillar_group import *
from score import Score_Text

class Player(pygame.sprite.Sprite):
    """Character for the game. Uses W/Space Bar to be played. It's rect is tracked to end the game upon collision with pillar rect, or add to score if passing pillar rect."""
    def __init__(self, pillars, background, x = 100, y= HEIGHT /2):
        super().__init__()
        self.pillars = pillars 
        self.x = x
        self.y = y
        self.vx = 0
        self.vy = 0
        self.gravity = 0.4
        self.jump = -5
        self.start_game = False
        self.game_over = False

        self.base_image = pygame.image.load('assets/kenney_space-shooter-redux/PNG/playerShip1_blue.png')
        self.base_image = pygame.transform.rotate(self.base_image, 270)
        self.image = pygame.transform.rotozoom(self.base_image, 0, 0.8)
        self.rect = self.image.get_rect(topright =(self.x,self.y))
<<<<<<< HEAD
        self.rect_hit = self.rect.inflate(-30, -20)
=======
>>>>>>> bd501c3 (Secured a game over screen and removed the character boundary.)
        self.score=0
        self.score_sound = pygame.mixer.Sound('assets/kenney_space-shooter-redux/Bonus/sfx_zap.ogg')
        self.hit_sound = pygame.mixer.Sound('assets/kenney_space-shooter-redux/Bonus/sfx_twoTone.ogg')
        self.theta = 0
        self.background = background
   

    


    def get_theta(self):
        # get our theta based on our vx and vy
    #     self.theta = math.atan2(-self.vy,self.vx)
        closest_pillar = None
        closest_distance = None
        for p in self.pillars:
            distance = self.rect.x - self.x

<<<<<<< HEAD
            if closest_distance is None or distance < closest_distance:
                closest_distance = distance
                closest_pillar = p 
        
=======
    # def check_boundaries(self):
    #     # make sure the fish remains in boundaries
    #     if self.y > HEIGHT:
    #         self.y = HEIGHT
    #         self.vy = 0
    #     if self.x > WIDTH:
    #         self.x = WIDTH
    #         self.vx = 0
>>>>>>> bd501c3 (Secured a game over screen and removed the character boundary.)



    
    def update(self):
        if self.start_game:
            gravity = 0.4
            self.vy += gravity
            self.y += self.vy
        # update the rect

<<<<<<< HEAD
=======
        # check bounds
        #self.check_boundaries()
>>>>>>> bd501c3 (Secured a game over screen and removed the character boundary.)

        # update the rotation
        self.get_theta()

<<<<<<< HEAD
        for pillar in self.pillars:
             if self.rect_hit.colliderect(pillar.top_rect) or self.rect_hit.colliderect(pillar.bottom_rect):
        # collision happened
                self.hit_sound.play()
                self.start_game = False
                self.vx = 0
                self.vy = -10
                self.game_over = True
                return
             
        self.rect.topright = (self.x, self.y)
        self.rect_hit.center = self.rect.center

=======
        pillar_collision = pygame.sprite.spritecollideany(self, self.pillars)

        # check and see if a collision occured

        #IF CHARACTER RECT HITS PILLAR.. = KILL SPRITE
        if pillar_collision:
            # play sound
            print("GAME OVER!")
            self.start_game = True
            self.vx = 0
            self.game_over = True
            self.hit_sound.play()
            return
>>>>>>> bd501c3 (Secured a game over screen and removed the character boundary.)
    
        
        #PASSING A PILLAR = SCORE + 1 
        for pillar in self.pillars:
            if not pillar.scored and self.x > pillar.rect.right: 
                pillar.scored = True
                self.score += 1
                self.score_sound.play()

    def check_event(self, event):
        # pass an event and check for key moves

        if event.type == pygame.KEYDOWN: #key must be pressed
            if event.key in (pygame.K_SPACE, pygame.K_w):
                self.start_game = True #if key pressed is W
<<<<<<< HEAD
                self.vy = -6
     
    def draw(self, screen):
         screen.blit(self.image, self.rect)
         pygame.draw.rect(screen, (255, 0, 0), self.rect_hit, 2)  # 2 is the border thickness

=======
                self.vy = -4
     
    def draw(self, screen):
         screen.blit(self.image, self.rect)
>>>>>>> bd501c3 (Secured a game over screen and removed the character boundary.)
