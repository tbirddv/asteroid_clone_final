import pygame
import random
from circleshape import CircleShape
from logger import log_event
from scorekeeper import Scorekeeper
from constants import ASTEROID_MIN_RADIUS

class Asteroid(CircleShape):
    def __init__(self, x: float, y: float, radius: float) -> None:
        super().__init__(x, y, radius)
    
    def split(self):
        self.kill()
        Scorekeeper.increment(self.radius)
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

    def bounce(self, other: "Asteroid") -> None:
        relative_position = other.position - self.position
        distance = relative_position.length()
    
        if distance == 0:
            return

        collision_normal = relative_position.normalize()
        
        overlap = self.radius + other.radius - distance
        if overlap > 0:
            self.position -= collision_normal * (overlap / 2 * 1.1)
            other.position += collision_normal * (overlap / 2 * 1.1)

        self.velocity, other.velocity = other.velocity, self.velocity
    