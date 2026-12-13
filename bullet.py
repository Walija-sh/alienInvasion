import pygame
from pygame.sprite import Sprite

class Bullet(Sprite):
    """A class to manage bullets fired from the ship"""
    def __init__(self, ai_settings,screen,ship):
        """Create a bullet object at the ship's current position."""
        super().__init__()
        self.screen=screen

        # Create a bullet rect at (0, 0) and then set correct position.
        # not based on image, made from scratch using Rect
        self.rect=pygame.Rect(0,0,ai_settings.bullet_width,ai_settings.bullet_height)
        # bullet position relative to ship 
        self.rect.centerx=ship.rect.centerx
        self.rect.top=ship.rect.top

        # Store the bullet's position as a decimal value.
        self.y=float(self.rect.y)

        self.color=ai_settings.bullet_color
        # require to increase speed as game progress
        self.speed_factor=ai_settings.bullet_speed_factor

    # updating bullet y position, moving up by descreasing y
    def update(self):
        """Move the bullet up the screen."""
        #  Update the decimal position of the bullet.
        self.y-=self.speed_factor
        # Update the rect position.
        self.rect.y=self.y

    def draw_bullet(self):
        """Draw the bullet to the screen."""
        # rect takes surface, color and object to draw on surface
        # . The draw.rect() function fills the part of the screen defined by the bullet’s rect with the color stored in self.color 
        pygame.draw.rect(self.screen,self.color,self.rect)
            
