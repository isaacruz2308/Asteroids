from circleshape import CircleShape
from constants import LINE_WIDTH, ASTEROID_MIN_RADIUS
from logger import log_event
import pygame
import random

class Asteroid(CircleShape):
    def __init__(self, x: float, y: float, radius: float) -> None:
        super().__init__(x, y, radius)

    def draw(self, screen: object) -> None:
        pygame.draw.circle(screen, "white", (int(self.position.x), int(self.position.y)), self.radius, LINE_WIDTH)

    def update(self, dt: float) -> None:
        self.position += self.velocity * dt
    
    def split(self) -> list:
        self.kill()
        if self.radius <= ASTEROID_MIN_RADIUS:
            return
        else:
            log_event("asteroid_split")
            angle = random.uniform(20, 50)
            new_radius = self.radius - ASTEROID_MIN_RADIUS
            new_asteroid_01 = Asteroid(self.position.x, self.position.y, new_radius)
            new_asteroid_01.velocity = self.velocity.rotate(angle) * 1.2
            new_asteroid_02 = Asteroid(self.position.x, self.position.y, new_radius)
            new_asteroid_02.velocity = self.velocity.rotate(-angle) * 1.2


        
