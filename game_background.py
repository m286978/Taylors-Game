import pygame
from width_height import *
from random import choice, randint

def make_background():
    background_file = 'Backgrounds/black.png' #gives path in files
    background_load = pygame.image.load(background_file)
    tile_width = background_load.get_width()
    tile_height = background_load.get_height()

    background = pygame.Surface((WIDTH,HEIGHT))

    # loop over the background and place tiles on it
    for x in range(0,WIDTH,tile_width):
        for y in range(0,HEIGHT,tile_height):
            background.blit(background_load, (x,y))


    #brown_meteors_file = 'assets/kenney_space-shooter-redux/PNG/Meteors/meteorBrown_med1.png' 
    #brown_meteors_load = pygame.image.load(brown_meteors_file)
    
    #grey_meteors_file = 'assets/kenney_space-shooter-redux/PNG/Meteors/meteorGrey_med1.png'
    #grey_meteors_load = pygame.image.load(grey_meteors_file)

#created a list to simplify the same blit process for both meteors
    #meteors = [grey_meteors_load]
    #for i in range(10):
        #randomly place 10 meteors on the screen, retrieving file width/height and subtracting it from the screen parameters 
        #m = choice(meteors)
        #x_meteor = randint(0, WIDTH -m.get_width()) #gets height from file !
        #y_meteor = randint(0, HEIGHT - m.get_height())
        # blit the meteor
        #background.blit(m,(x_meteor,y_meteor))

#add some stars 
    gold_star_file = 'PNG/starGold.png'
    gold_star_load = pygame.image.load(gold_star_file)

    silver_star_file = 'PNG/starSilver.png'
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

    grey_planet = 'assets\kenney_planets\Planets\planet07.png'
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
    rock_file_up = 'PNG/rockIce.png'
    rock_up_load = pygame.image.load(rock_file_up).convert_alpha()
    rock_up_load = pygame.transform.scale_by(rock_up_load,1.18)

    rock_up_load = pygame.transform.flip(rock_up_load, 0,1)

    rock_file_down = pygame.transform.flip(rock_up_load, 0, 1)

    num_rocks = 5
    player_gap = 180
    rock_width = rock_up_load.get_width()
    pillar_gap = 50


    tot_width = num_rocks * rock_width + (num_rocks -1) * pillar_gap
    start_pillar = (WIDTH - tot_width ) // 2

   

    for i in range(num_rocks):
        #rnadomize height for ice
        x = start_pillar + i * (rock_width + pillar_gap)
        top_height = randint(100, HEIGHT - player_gap - 100)
        bottom_height =  HEIGHT - (top_height + player_gap)
        y_top = 0
        y_bottom = (top_height + player_gap)
        
        rock_up_scaled = pygame.transform.scale(rock_up_load, (rock_width, top_height))
        rock_down_scaled = pygame.transform.scale(rock_file_down, (rock_width, bottom_height))

        background.blit(rock_up_scaled, (x, y_top))
        background.blit(rock_down_scaled, (x, y_bottom))
    return background

