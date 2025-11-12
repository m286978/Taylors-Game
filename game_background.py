import pygame
from width_height import *
from random import choice, randint

def make_background():
    background_file = 'assets/Backgrounds/black.png' #gives path in files
    background_load = pygame.image.load(background_file)
    tile_width = background_load.get_width()
    tile_height = background_load.get_height()
    background = pygame.Surface((WIDTH,HEIGHT))

    # loop over the background and place tiles on it
    for x in range(0,WIDTH,tile_width):
        for y in range(0,HEIGHT,tile_height):
            background.blit(background_load, (x,y))
    

#add some stars 
    gold_star_file = 'assets/PNG/starGold.png'
    gold_star_load = pygame.image.load(gold_star_file)

    silver_star_file = 'assets/PNG/starSilver.png'
    silver_star_load = pygame.image.load(silver_star_file)

    stars = [gold_star_load, silver_star_load]
    for i in range(7):
        s = choice(stars)
        x_stars = randint(0, WIDTH - s.get_width())
        y_stars = randint(0, HEIGHT - s.get_height())
        background.blit(s,(x_stars, y_stars))



#Blit the planets!

    purple_planet_file = 'assets/kenney_planets/Planets/planet09.png'
    purple_planet_load = pygame.image.load(purple_planet_file).convert_alpha()
    purple_planet_load = pygame.transform.scale_by(purple_planet_load, 0.35)


    blue_green_planet = 'assets/kenney_planets/Planets/planet03.png'
    blue_green_planet_load = pygame.image.load(blue_green_planet).convert_alpha()
    blue_green_planet_load = pygame.transform.scale_by(blue_green_planet_load, 0.25)

    grey_planet = 'assets/kenney_planets/Planets/planet07.png'
    grey_planet_load = pygame.image.load(grey_planet).convert_alpha()
    grey_planet_load = pygame.transform.scale_by(grey_planet_load, 0.10)


    planets = [purple_planet_load, blue_green_planet_load, grey_planet_load]
    for i in range(3):
    #randomly place planets along the screen. not keeping them strictly within the screen parameters.
        p = choice(planets)
        x_planet = randint(0, WIDTH - p.get_width())
        y_planet = randint(0, HEIGHT - p.get_height())
        background.blit(p,(x_planet,y_planet))

    #now, we add the pillars. we will be using vx to move these in the game file.
   # rock_file_up = 'assets/PNG/rockIce.png'
    #rock_up_load = pygame.image.load(rock_file_up).convert_alpha()
    #rock_up_load = pygame.transform.scale_by(rock_up_load,1.18)

    #rock_up_load = pygame.transform.flip(rock_up_load, 0,1)

    #rock_file_down = pygame.transform.flip(rock_up_load, 0, 1)
    return background

    