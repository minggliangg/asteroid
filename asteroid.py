import pygame
from circleshape import CircleShape
from constants import *
import random


class Asteroid(CircleShape):
    def __init__(self, x, y, radius):
        super().__init__(x, y, radius)
        # Generate lumpy shape
        self.points = []
        num_points = random.randint(8, 12)
        for i in range(num_points):
            angle = (360 / num_points) * i
            # Vary the radius to make it lumpy
            point_radius = radius * random.uniform(0.7, 1.3)
            offset = pygame.Vector2(0, point_radius).rotate(angle)
            self.points.append(offset)

    def draw(self, screen):
        # Draw lumpy polygon
        points = [self.position + point for point in self.points]
        if len(points) > 2:
            pygame.draw.polygon(screen, "white", points, 2)

    def update(self, dt):
        self.position += self.velocity * dt
        self.wrap_around_screen()

    def split(self):
        self.kill()
        if self.radius <= ASTEROID_MIN_RADIUS:
            return SCORE_SMALL_ASTEROID

        random_angle = random.uniform(20, 50)

        a = self.velocity.rotate(random_angle)
        b = self.velocity.rotate(-random_angle)

        new_radius = self.radius - ASTEROID_MIN_RADIUS

        asteroid = Asteroid(self.position.x, self.position.y, new_radius)
        asteroid.velocity = a * 1.2
        asteroid = Asteroid(self.position.x, self.position.y, new_radius)
        asteroid.velocity = b * 1.2

        # Return score based on size
        if new_radius == ASTEROID_MIN_RADIUS:
            return SCORE_MEDIUM_ASTEROID
        else:
            return SCORE_LARGE_ASTEROID
