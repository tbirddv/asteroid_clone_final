import pygame
from circleshape import CircleShape
from shot import Shot
from constants import PLAYER_RADIUS, LINE_WIDTH, PLAYER_TURN_SPEED, PLAYER_SPEED, PLAYER_SHOOT_SPEED, PLAYER_SHOOT_COOLDOWN_SECONDS, SCREEN_WIDTH, SCREEN_HEIGHT

def line_intersects_circle(p1, p2, circle_center, radius):
    # Vector from p1 to p2 and from p1 to circle
    segment = p2 - p1
    to_circle = circle_center - p1
    seg_len_sq = segment.length_squared()
    if seg_len_sq == 0:
        return to_circle.length() <= radius

    # Project circle center onto segment, clamped between 0 and 1
    t = max(0, min(1, to_circle.dot(segment) / seg_len_sq))
    closest_point = p1 + segment * t
    return (circle_center - closest_point).length() <= radius

class Player(pygame.sprite.Sprite):
    def __init__(self, x: float, y: float):
        if hasattr(self, "containers"):
            super().__init__(*self.containers)
        else:
            super().__init__()

        self.position: pygame.Vector2 = pygame.Vector2(x, y)
        self.velocity: pygame.Vector2 = pygame.Vector2(0, 0)
        self.radius: float = PLAYER_RADIUS
        self.rotation: float = 0.0
        self.shoot_timer: float = 0.0

    def triangle(self) -> list[pygame.Vector2]:
        forward = pygame.Vector2(0, -1).rotate(self.rotation)
        right = pygame.Vector2(0, -1).rotate(self.rotation + 90) * self.radius / 1.5
        a = self.position + forward * self.radius
        b = self.position - forward * self.radius - right
        c = self.position - forward * self.radius + right
        return [a, b, c]

    def wrap_position(self):
        if self.position.x < -self.radius:
            self.position.x = SCREEN_WIDTH + self.radius
        elif self.position.x > SCREEN_WIDTH + self.radius:
            self.position.x = -self.radius

        if self.position.y < -self.radius:
            self.position.y = SCREEN_HEIGHT + self.radius
        elif self.position.y > SCREEN_HEIGHT + self.radius:
            self.position.y = -self.radius

    def draw(self, screen):
        pygame.draw.polygon(screen, "white", self.triangle(), LINE_WIDTH)

    def collides_with(self, other: CircleShape) -> bool:
        pts = self.triangle()
        edges = [(pts[0], pts[1]), (pts[1], pts[2]), (pts[2], pts[0])]
        for p1, p2 in edges:
            if line_intersects_circle(p1, p2, other.position, other.radius):
                return True
        return False

    def rotate(self, dt):
        self.rotation += PLAYER_TURN_SPEED * dt

    def move(self, dt):
        self.position += pygame.Vector2(0,-1).rotate(self.rotation) * PLAYER_SPEED * dt

    def shoot(self):
        if self.shoot_timer > 0:
            return
        self.shoot_timer = PLAYER_SHOOT_COOLDOWN_SECONDS
        shot = Shot(self.position.x, self.position.y)
        shot.velocity = pygame.Vector2(0,-1).rotate(self.rotation) * PLAYER_SHOOT_SPEED

    def update(self, dt: float) -> None:
        keys = pygame.key.get_pressed()
        self.shoot_timer -= dt

        if keys[pygame.K_a]:
            self.rotate(-dt)
        if keys[pygame.K_d]:
            self.rotate(dt)
        if keys[pygame.K_w]:
            self.move(dt)
        if keys[pygame.K_s]:
            self.move(-dt)
        if keys[pygame.K_SPACE]:
            self.shoot()

        self.wrap_position()