# sys module to exit game when player quits
import sys
import pygame

from bullet import Bullet

def fire_bullet(ai_settings,screen,ship,bullets):
    """Fire a bullet if limit not reached yet."""
    # create a new bullet instance and add it to group only when under limit
    if len(bullets) < ai_settings.bullets_allowed:
        new_bullet=Bullet(ai_settings,screen,ship)
        bullets.add(new_bullet)

def check_keydown_events(event,ai_settings,screen,ship,bullets):
    """respond to keypresses"""
    # checking if pressed key is right arrow key
    if event.key == pygame.K_RIGHT:
        ship.moving_right=True
    elif event.key == pygame.K_LEFT:
        ship.moving_left=True
    elif event.key == pygame.K_SPACE:
        fire_bullet(ai_settings,screen,ship,bullets)
        

def check_keyup_events(event,ship):
    """respond to keyreleases"""
    if event.key == pygame.K_RIGHT:
        ship.moving_right=False
    elif event.key == pygame.K_LEFT:
        ship.moving_left=False

def check_events(ai_settings,screen,ship,bullets):
     """Respond to keypresses and mouse events."""
    # acesss the event through pygame.event.get()
     for event in pygame.event.get():
        if event.type == pygame.QUIT:
            sys.exit()

        elif event.type == pygame.KEYDOWN:
        #    now passing bullets here
           check_keydown_events(event,ai_settings,screen,ship,bullets)

        elif event.type == pygame.KEYUP:
            check_keyup_events(event,ship)
            


def update_screen(ai_settings,screen,ship,bullets):
    """Update images on the screen and flip to the new screen."""
    # Redraw the screen during each pass through the loop.
    screen.fill(ai_settings.bg_color)

    # redraw all the bullets behind ship and aliens
    # sprite returns list of all sprites in bullets group
    for bullet in bullets.sprites():
        bullet.draw_bullet()

    # draw ship on screen
    # call after display bg, so it comes above bg
    ship.blitMe()

    # make the most recently drawn screen visibile
    pygame.display.flip()

def update_bullets(bullets):
    """Update position of bullets and get rid of old bullets."""
    # manages bullet position, calling update on group auto call update on each sprite aka single instance
    bullets.update()

    # Get rid of bullets that have disappeared.
    for bullet in bullets.copy():
        if bullet.rect.bottom <= 0:
            bullets.remove(bullet)
    # print(len(bullets))