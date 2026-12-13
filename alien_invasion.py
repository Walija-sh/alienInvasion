import pygame
from pygame.sprite import Group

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

    # make a group to store bullets in
    bullets=Group()

    # start the main loop for the game
    while True:
        # watch for keyboard and mouse events and now spacebar event for bullets
        gf.check_events(ai_settings,screen,ship,bullets)

        # manages ship position
        ship.update()

        # manages bullet position, calling update on group auto call update on each sprite aka single instance
        bullets.update()

        # Get rid of bullets that have disappeared.
        for bullet in bullets.copy():
            if bullet.rect.bottom <= 0:
                bullets.remove(bullet)
        # print(len(bullets))
        
        # manages screen and now bullets as well
        gf.update_screen(ai_settings,screen,ship,bullets)

run_game()