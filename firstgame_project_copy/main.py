import pygame
import pygame_widgets

from fisk import *
from flock import *
from vectorrettet import *

pygame.init()
screen = pygame.display.set_mode((1280, 700))
clock = pygame.time.Clock()
running = True

flock = Flock(screen)

while running:
    events = pygame.event.get() 
    
    for event in events:
        if event.type == pygame.QUIT:
            running = False
    
    screen.fill((0, 128, 255))

    pygame_widgets.update(events)

    flock.update(screen)
    flock.draw(screen)

    pygame.display.flip()
    clock.tick(60)
pygame.quit()