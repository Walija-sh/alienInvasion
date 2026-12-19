import pygame
from pygame.sprite import Group

from settings import Settings
from ship import Ship
from game_stats import GameStats
from button import Button
from scoreboard import Scoreboard
import game_functions as gf

def run_game():
    # initializes game, settings and create screen object with bg settings
    pygame.init()
    ai_settings=Settings()
    # tuple to set dimensions of game window, create display window called screen
    screen=pygame.display.set_mode((ai_settings.screen_width,ai_settings.screen_height))
    pygame.display.set_caption('Alien Invasion')

    # Make the Play button.
    play_button=Button(ai_settings,screen,'Play')

    # Create an instance to store game statistics. and create a scoreboard
    stats=GameStats(ai_settings)
    sb=Scoreboard(ai_settings,screen,stats)

    # make a ship, not it loop cuz we dont wanna create instance again and again
    ship=Ship(ai_settings,screen)

    # make a group to store bullets in
    bullets=Group()

    # Make group of aliens.
    aliens=Group()

    # Create the fleet of aliens.
    gf.create_fleet(ai_settings,screen,ship,aliens)


    # start the main loop for the game
    while True:
        # watch for keyboard and mouse events and now spacebar event for bullets
        gf.check_events(ai_settings,screen,stats,sb,play_button,ship,aliens,bullets)

        if stats.game_active:
            # manages ship position
            ship.update()

            # update bullets position
            gf.update_bullets(ai_settings,screen,stats,sb,ship,aliens,bullets)

            # update aliens position
            gf.update_aliens(ai_settings, screen,stats,sb, ship, aliens, bullets)
        
        # manages screen and now bullets as well and now aliens fleet
        gf.update_screen(ai_settings,screen,stats,sb,ship,aliens,bullets,play_button)

run_game()