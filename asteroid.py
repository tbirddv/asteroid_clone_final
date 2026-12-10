import pygame
import random
import math
from circleshape import CircleShape
from logger import log_event
from constants import LINE_WIDTH, ASTEROID_MIN_RADIUS

class Asteroid(CircleShape):
    def __init__(self, x: float, y: float, radius: float) -> None:
        super().__init__(x, y, radius)
    
    def split(self):
        self.kill()
        if self.radius <= ASTEROID_MIN_RADIUS:
            return
        log_event("asteroid_split")
        split_angle = random.uniform(20, 50)
        velocity_pos = self.velocity.rotate(split_angle)
        velocity_neg = self.velocity.rotate(-split_angle)
        new_radius = self.radius - ASTEROID_MIN_RADIUS


        perp = self.velocity.rotate(90).normalize()
        offset = perp * (new_radius + 1)

        child1_pos = self.position + offset
        child2_pos = self.position - offset
        
        child1 = Asteroid(child1_pos.x, child1_pos.y, new_radius)
        child1.velocity = velocity_pos * 1.2
        child2 = Asteroid(child2_pos.x, child2_pos.y, new_radius)
        child2.velocity = velocity_neg * 1.2
    
    def draw(self, screen):
        pygame.draw.circle(screen, "white", self.position, self.radius, LINE_WIDTH)

    def update(self, dt):
        self.position += self.velocity * dt