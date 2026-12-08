# sys module to exit game when player quits
import sys
import pygame

def check_events():
     """Respond to keypresses and mouse events."""
    # acess the event through pygame.event.get()
     for event in pygame.event.get():
          if event.type == pygame.QUIT:
               sys.exit()

def update_screen(ai_settings,screen,ship):
    """Update images on the screen and flip to the new screen."""
    # Redraw the screen during each pass through the loop.
    screen.fill(ai_settings.bg_color)
    # draw ship on screen
    # call after display bg, so it comes above bg
    ship.blitMe()

    # make the most recently drawn screen visibile
    pygame.display.flip()
    