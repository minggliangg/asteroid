import pygame
import random
from circleshape import CircleShape
from constants import *


POWERUP_SHIELD = 0
POWERUP_SPEED = 1

POWERUP_RADIUS = 15
POWERUP_SPAWN_CHANCE = 0.1  # 10% chance on asteroid destruction
SHIELD_DURATION = 10
SPEED_BOOST_DURATION = 8
SPEED_MULTIPLIER = 1.5


class PowerUp(CircleShape):
    def __init__(self, x, y, powerup_type):
        super().__init__(x, y, POWERUP_RADIUS)
        self.powerup_type = powerup_type
        self.lifetime = 10  # Disappear after 10 seconds

    def draw(self, screen):
        if self.powerup_type == POWERUP_SHIELD:
            # Draw shield icon (blue circle)
            pygame.draw.circle(screen, "cyan", self.position, self.radius, 2)
            pygame.draw.circle(screen, "cyan", self.position, self.radius - 5, 1)
        elif self.powerup_type == POWERUP_SPEED:
            # Draw speed icon (yellow circle with arrows)
            pygame.draw.circle(screen, "yellow", self.position, self.radius, 2)
            # Draw small arrows
            for angle in [0, 120, 240]:
                offset = pygame.Vector2(0, self.radius * 0.6).rotate(angle)
                pygame.draw.circle(screen, "yellow", self.position + offset, 2)

    def update(self, dt):
        self.lifetime -= dt
        if self.lifetime <= 0:
            self.kill()
        self.wrap_around_screen()


def should_spawn_powerup():
    """Random chance to spawn a power-up"""
    return random.random() < POWERUP_SPAWN_CHANCE


def create_random_powerup(x, y):
    """Create a random power-up at the given position"""
    powerup_type = random.choice([POWERUP_SHIELD, POWERUP_SPEED])
    return PowerUp(x, y, powerup_type)
