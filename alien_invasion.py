import pygame

from settings import Settings
from ship import Ship
import game_functions as gf

def run_game():
    # initializes game, settings and create screen object with bg settings
    pygame.init()
    ai_settings=Settings()
    # tuple to set dimensions of game window, create display window called screen
    screen=pygame.display.set_mode((ai_settings.screen_width,ai_settings.screen_height))
    pygame.display.set_caption('Alien Invasion')

    # make a ship, not it loop cuz we dont wanna create instance again and again
    ship=Ship(ai_settings,screen)

    # start the main loop for the game
    while True:
        # watch for keyboard and mouse events
        gf.check_events(ship)

        # manages ship position
        ship.update()
        
        # manages screen
        gf.update_screen(ai_settings,screen,ship)

run_game()