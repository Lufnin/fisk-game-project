import pygame
import random
import os
from vectorrettet import *

baselocation = os.path.dirname(__file__)
fisk_img = pygame.image.load(os.path.join(baselocation, 'fisk.png'))
fisk_img = pygame.transform.scale(fisk_img, (10, 10))

class Fisk:
    def __init__(self, x, y, d, vx, vy):
        self.__position = Vector(x, y)
        self.__velocity = Vector(vx, vy)
        self.d = d

    @property
    def position(self):
        return self.__position

    @position.setter
    def position(self, value):
        self.__position = value

    @property
    def velocity(self):
        return self.__velocity

    @velocity.setter
    def velocity(self, value):
        self.__velocity = value

    def draw(self, screen):
        screen.blit(fisk_img, (self.__position.x, self.__position.y))

    def screenConfinementBounce(self, screen):
        velocity = self.__velocity

        if self.__position.x < 0 or self.__position.x > screen.get_width() - fisk_img.get_width():
            velocity.x *= -1

        if self.__position.y < 0 or self.__position.y > screen.get_height() - fisk_img.get_height():
            velocity.y *= -1

        return velocity
    
    def screenConfinementNatural(self,screen):
        velocity = self.__velocity
        position = self.__position
        d = self.d

        if position.x < d:
            velocity.x += (1 - position.x/d)

        elif position.x > screen.get_width() - d - fisk_img.get_width():
            velocity.x += (-1 + (screen.get_width() - position.x - fisk_img.get_width())/d)

        if position.y < d:
            velocity.y += (1 - position.y/d)

        elif position.y > screen.get_height() - d - fisk_img.get_height():
            velocity.y += (-1 + (screen.get_height() - position.y - fisk_img.get_height())/d)
        
        return velocity

    def screenConfinementSqaured(self, screen):
        velocity = self.__velocity
        position = self.__position
        d = self.d

        højredistance = screen.get_width() - position.x - fisk_img.get_width()
        bunddistance = screen.get_height() - position.y - fisk_img.get_height()

        if position.x < d:
            velocity.x += (1 - (position.x/d)**2)

        elif position.x > screen.get_width() - d - fisk_img.get_width():
            velocity.x += (-1 + (højredistance/d)**2)

        if position.y < d:
            velocity.y += (1 - (position.y/d)**2)

        elif position.y > screen.get_height() - d - fisk_img.get_height():
            velocity.y += (-1 + (bunddistance/d)**2)
        
        return velocity
    
    def screenConfinementAlternative(self, screen):
        position = self.__position
        
        if position.x < 0 - fisk_img.get_width():
            position.x = screen.get_width()

        elif position.x > screen.get_width():
            position.x = 0 - fisk_img.get_width()

        if position.y < 0 - fisk_img.get_height():
            position.y = screen.get_height()
        
        elif position.y > screen.get_height():
            position.y = 0 - fisk_img.get_height()

        self.__position = position
        return self.__velocity
    
    def screenConfinement(self, method='natural'):
        methods = {
            'bounce': self.screenConfinementBounce,
            'natural': self.screenConfinementNatural,
            'sqaured': self.screenConfinementSqaured,
            'alternative': self.screenConfinementAlternative
        }
        return methods.get(method)

    def separation(self, flock_fishes, tooClose=50, separation_factor=0.05):
        separation_vector = Vector(0, 0)
        for fish in flock_fishes:
            if fish != self:
                distance = self.__position.distance(fish.position)
                if distance < tooClose:
                    separation_vector += (self.__position - fish.position).normalize_vector() / distance

        return(separation_vector * separation_factor)
    
    def alignment(self, flock_fishes, visible_distance=70, alignment_factor=0.05):
        alignment_vector = Vector(0, 0)
        count = 0

        for fish in flock_fishes:
            if fish != self:
                distance = self.__position.distance(fish.position)

                if distance < visible_distance:
                    alignment_vector += fish.velocity
                    count += 1

        if count > 0:
            alignment_vector /= count
            alignment_vector = (alignment_vector - self.__velocity)

            if alignment_vector.get_length() != 0:
                return alignment_vector.normalize_vector() * alignment_factor
            else:
                return Vector(0, 0)
        return Vector(0, 0)

    def cohesion(self, other_fishes, visible_distance=70, cohesion_factor=0.5):
        cohesion_vector = Vector(0, 0)

        for fish in other_fishes:
            if fish != self:
                distance = self.__position.distance(fish.position)

                if distance < visible_distance:
                    cohesion_vector += fish.position

        if cohesion_vector.get_length() != 0:
            return cohesion_vector.normalize_vector() * cohesion_factor
        else:
            return Vector(0, 0)
        return Vector(0, 0)

    def update(self, screen, flock_fishes, separation_value=0.05, alignment_value=0.0005, cohesion_value=0.05):
        self.__velocity = self.screenConfinement()(screen)

        seperation_change = self.separation(flock_fishes, separation_factor=separation_value)
        alignment_change = self.alignment(flock_fishes, alignment_factor=alignment_value)   
        cohesion_change = self.cohesion(flock_fishes, cohesion_factor=cohesion_value)

        self.__velocity += seperation_change + alignment_change + cohesion_change
        
        self.__position += self.__velocity.limit(3)