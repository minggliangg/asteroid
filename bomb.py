import pygame
from circleshape import CircleShape
from constants import *


BOMB_RADIUS = 8
BOMB_EXPLOSION_RADIUS = 100
BOMB_FUSE_TIME = 2.0  # seconds
BOMB_COOLDOWN = 3.0


class Bomb(CircleShape):
    def __init__(self, x, y):
        super().__init__(x, y, BOMB_RADIUS)
        self.fuse_timer = BOMB_FUSE_TIME
        self.exploded = False

    def draw(self, screen):
        # Flash faster as fuse runs down
        flash_speed = 5 + (10 * (1 - self.fuse_timer / BOMB_FUSE_TIME))
        if int(self.fuse_timer * flash_speed) % 2 == 0:
            color = "red"
        else:
            color = "orange"
        pygame.draw.circle(screen, color, self.position, self.radius, 0)
        pygame.draw.circle(screen, "yellow", self.position, self.radius, 2)

    def update(self, dt):
        self.fuse_timer -= dt
        self.position += self.velocity * dt
        self.wrap_around_screen()

        if self.fuse_timer <= 0 and not self.exploded:
            self.exploded = True

    def get_explosion_radius(self):
        return BOMB_EXPLOSION_RADIUS
