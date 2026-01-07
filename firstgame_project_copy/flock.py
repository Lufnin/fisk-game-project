import pygame
from fisk import *
from vectorrettet import *

class Flock:
    def __init__(self, screen, min_fisk=20, max_fisk=100):
        self.fisk = []
        for _ in range(random.randint(min_fisk, max_fisk)):
            d = random.randint(5, 50)
            fisk = Fisk(
                random.randint(d, screen.get_width() - d - fisk_img.get_width()),
                random.randint(d, screen.get_height() - d - fisk_img.get_height()), 
                d,
                random.choice([-1, 1]),
                random.choice([-1, 1]),
            )
            self.fisk.append(fisk)

    def update(self, screen):
        for fisk in self.fisk:
            fisk.update(screen, self.fisk)

    def draw(self, screen):
        for fisk in self.fisk:
            fisk.draw(screen)

    def getfisk(self):
        return self.fisk