import pygame
from circleshape import CircleShape
from constants import *
from logger import log_event
import random

class Asteroid(CircleShape):
    def __init__(self, x, y, radius):
        super().__init__(x, y, radius)
    
    def draw(self, screen):
        pygame.draw.circle(screen, "white", self.position, self.radius, LINE_WIDTH)

    def update(self, dt):
        self.position += (self.velocity * dt)

    def split(self):
        self.kill()
        if self.radius <= ASTEROID_MIN_RADIUS:
            return
        log_event("asteroid_split")
        splitted_asteroids_angle = random.uniform(20, 50)
        splitted_asteroid_angle_1 = self.velocity.rotate(splitted_asteroids_angle)
        splitted_asteroid_angle_2 = self.velocity.rotate(-splitted_asteroids_angle)
        splitted_asteroid_radius = self.radius - ASTEROID_MIN_RADIUS
        splitted_asteroid_1 = Asteroid(self.position.x, self.position.y, splitted_asteroid_radius)
        splitted_asteroid_2 = Asteroid(self.position.x, self.position.y, splitted_asteroid_radius)
        splitted_asteroid_1.velocity = splitted_asteroid_angle_1 * 1.2
        splitted_asteroid_2.velocity = splitted_asteroid_angle_2 * 1.2
