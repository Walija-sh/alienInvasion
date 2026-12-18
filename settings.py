class Settings():
    """A class to store all settings for Alien Invasion."""
    def __init__(self):
        """Initialize the game settings"""
        self.screen_width=1200
        self.screen_height=600
        # orginal grey 230,230,230
        self.bg_color=(19,38,92)
        # settings
        self.ship_speed_factor = 1.5
        self.ship_limit = 3

        # bullet settings
        self.bullet_speed_factor=2
        self.bullet_height=15
        self.bullet_width=3
        self.bullet_color=(255, 127, 0)
        self.bullets_allowed = 3

        # alien settings
        self.alien_speed_factor=0.5
        self.fleet_drop_speed=4
        # fleet_direction of 1 represents right; -1 represents left.
        self.fleet_direction=1
        

        