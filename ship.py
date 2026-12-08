import pygame

class Ship():
    """Initialize the ship and set its starting position."""
    #  self ref and screen where we will draw ship
    def __init__(self,screen):
        self.screen=screen

        # load the ship image and get it rect
        # returns surface representing ship
        self.image=pygame.image.load('images/ship.bmp')
        # access the image(ship) surface rect attribute
        self.rect=self.image.get_rect()
        self.screen_rect=screen.get_rect()

        # Start each new ship at the bottom center of the screen.
        # positioning the ship
        self.rect.centerx=self.screen_rect.centerx
        self.rect.bottom=self.screen_rect.bottom

    def blitMe(self):
        """Draw the ship at its current location.,position which we set above"""
        # blit(game_element_surface,position/location)
        self.screen.blit(self.image,self.rect)

