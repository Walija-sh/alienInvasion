# sys module to exit game when player quits
import sys
import pygame

def run_game():
    # initializes game and create screen object with bg settings
    pygame.init()
    # tuple to set dimensions of game window, create display window called screen
    screen=pygame.display.set_mode((1200,600))
    pygame.display.set_caption('Alien Invasion')

    # setting the background color
    bg_color = (230, 230, 230)

    # start the main loop for the game
    while True:
        # watch for keyboard and mouse events
        # acess the event through pygame.event.get()
        for event in pygame.event.get():
            if event.type == pygame.QUIT:
                sys.exit()
        
        # Redraw the screen during each pass through the loop.
        screen.fill(bg_color)

        # make the most recently drawn screen visibile
        pygame.display.flip()

run_game()