import pygame
from constants import *
import circleshape
import random

class Asteroid(circleshape.CircleShape):

    def __init__(self, x, y, radius):
        super().__init__(x,y,radius)

    def draw(self, screen):
        pygame.draw.circle(screen, "white", self.position, self.radius, 2)

    def update(self, dt): 
        self.position += self.velocity * dt

    def split(self):
        self.kill()
        if self.radius <= ASTEROID_MIN_RADIUS:
            return 

        random_angle  = random.uniform(20, 50)
        negitive_random_angle = -random_angle 

        postive_new_vector     = self.velocity.rotate(random_angle)
        negitive_new_vector    = self.velocity.rotate(negitive_random_angle)

        new_radius = self.radius - ASTEROID_MIN_RADIUS

        split_asteroid_1 = Asteroid(self.position.x, self.position.y, new_radius)
        split_asteroid_2 = Asteroid(self.position.x, self.position.y, new_radius)

        split_asteroid_1.velocity = postive_new_vector  * 1.2
        split_asteroid_2.velocity = negitive_new_vector * 1.2
