import pygame
from constants import SCREEN_WIDTH, SCREEN_HEIGHT, LINE_WIDTH

# Base class for game objects
class CircleShape(pygame.sprite.Sprite):
    containers: tuple[pygame.sprite.Group, ...]

    def __init__(self, x: float, y: float, radius: float) -> None:
        # we will be using this later
        if hasattr(self, "containers"):
            super().__init__(*self.containers)
        else:
            super().__init__()

        self.position: pygame.Vector2 = pygame.Vector2(x, y)
        self.velocity = pygame.Vector2(0, 0)
        self.radius = radius

    def is_offscreen(self) -> bool:
        return (
            self.position.x < -100 or self.position.x > SCREEN_WIDTH + 100 or 
            self.position.y < -100 or self.position.y > SCREEN_HEIGHT + 100
            )
    
    def draw(self, screen):
        pygame.draw.circle(screen, "white", self.position, self.radius, LINE_WIDTH)

    def update(self, dt):
        self.position += self.velocity * dt
        if self.is_offscreen():
            self.kill()

    def collides_with(self, other: "CircleShape") -> bool:
        distance = self.position.distance_to(other.position)
        return distance <= self.radius + other.radius

    
