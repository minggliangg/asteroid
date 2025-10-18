import pygame
import random
from constants import *


class Particle(pygame.sprite.Sprite):
    def __init__(self, x, y, color="white"):
        if hasattr(self, "containers"):
            super().__init__(self.containers)
        else:
            super().__init__()

        self.position = pygame.Vector2(x, y)
        angle = random.uniform(0, 360)
        speed = random.uniform(50, 200)
        self.velocity = pygame.Vector2(0, 1).rotate(angle) * speed
        self.lifetime = random.uniform(0.3, 0.8)
        self.color = color
        self.size = random.randint(2, 4)

    def update(self, dt):
        self.position += self.velocity * dt
        self.lifetime -= dt
        if self.lifetime <= 0:
            self.kill()

    def draw(self, screen):
        # Fade out as lifetime decreases
        alpha = max(0, min(255, int(255 * self.lifetime)))
        color = pygame.Color(self.color)
        pygame.draw.circle(screen, color, self.position, self.size)


def create_explosion(x, y, count=15):
    """Create an explosion effect at the given position"""
    particles = []
    for _ in range(count):
        particle = Particle(x, y)
        particles.append(particle)
    return particles
