# sys module to exit game when player quits
import sys
import pygame

def check_keydown_events(event,ship):
    """respond to keypresses"""
    # checking if pressed key is right arrow key
    if event.key == pygame.K_RIGHT:
        ship.moving_right=True
    elif event.key == pygame.K_LEFT:
        ship.moving_left=True

def check_keyup_events(event,ship):
    """respond to keyreleases"""
    if event.key == pygame.K_RIGHT:
        ship.moving_right=False
    elif event.key == pygame.K_LEFT:
        ship.moving_left=False

def check_events(ship):
     """Respond to keypresses and mouse events."""
    # acesss the event through pygame.event.get()
     for event in pygame.event.get():
        if event.type == pygame.QUIT:
            sys.exit()

        elif event.type == pygame.KEYDOWN:
           check_keydown_events(event,ship)

        elif event.type == pygame.KEYUP:
            check_keyup_events(event,ship)
            


def update_screen(ai_settings,screen,ship):
    """Update images on the screen and flip to the new screen."""
    # Redraw the screen during each pass through the loop.
    screen.fill(ai_settings.bg_color)
    # draw ship on screen
    # call after display bg, so it comes above bg
    ship.blitMe()

    # make the most recently drawn screen visibile
    pygame.display.flip()
    