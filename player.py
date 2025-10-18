import pygame
from constants import *
from polygonshape import PolygonShape
from shot import Shot
from bomb import Bomb, BOMB_COOLDOWN


class Player(PolygonShape):
    def __init__(self, x, y):
        super().__init__(x, y)
        self.rotation = 0
        self.shoot_timer = 0
        self.invulnerable_timer = 0
        self.lives = PLAYER_LIVES
        self.weapon_type = WEAPON_NORMAL
        self.radius = PLAYER_RADIUS  # Keep for compatibility
        self.shield_timer = 0
        self.speed_boost_timer = 0
        self.bomb_timer = 0

    def draw(self, screen):
        # Flash when invulnerable
        if self.invulnerable_timer > 0 and int(self.invulnerable_timer * 10) % 2 == 0:
            return
        pygame.draw.polygon(screen, "white", self.triangle(), 2)

        # Draw shield if active
        if self.shield_timer > 0:
            pygame.draw.circle(screen, "cyan", self.position, self.radius + 10, 2)

    def triangle(self):
        forward = pygame.Vector2(0, 1).rotate(self.rotation)
        right = pygame.Vector2(0, 1).rotate(self.rotation + 90) * self.radius / 1.5
        a = self.position + forward * self.radius
        b = self.position - forward * self.radius - right
        c = self.position - forward * self.radius + right
        return [a, b, c]

    def get_world_points(self):
        """Return the triangle points in world coordinates"""
        return self.triangle()

    def update(self, dt):
        self.shoot_timer -= dt
        if self.invulnerable_timer > 0:
            self.invulnerable_timer -= dt
        if self.shield_timer > 0:
            self.shield_timer -= dt
        if self.speed_boost_timer > 0:
            self.speed_boost_timer -= dt
        if self.bomb_timer > 0:
            self.bomb_timer -= dt

        keys = pygame.key.get_pressed()

        if keys[pygame.K_w]:
            self.accelerate(dt)
        if keys[pygame.K_s]:
            self.accelerate(-dt)
        if keys[pygame.K_a]:
            self.rotate(-dt)
        if keys[pygame.K_d]:
            self.rotate(dt)
        if keys[pygame.K_SPACE]:
            self.shoot()
        if keys[pygame.K_b]:
            self.drop_bomb()

        # Switch weapon types with number keys
        if keys[pygame.K_1]:
            self.weapon_type = WEAPON_NORMAL
        if keys[pygame.K_2]:
            self.weapon_type = WEAPON_SPREAD
        if keys[pygame.K_3]:
            self.weapon_type = WEAPON_RAPID

        # Apply friction
        self.velocity *= PLAYER_FRICTION

        # Update position based on velocity
        self.position += self.velocity * dt

        # Wrap around screen
        self.wrap_around_screen()

    def shoot(self):
        if self.shoot_timer > 0:
            return

        # Set cooldown based on weapon type
        if self.weapon_type == WEAPON_RAPID:
            self.shoot_timer = RAPID_FIRE_COOLDOWN
        else:
            self.shoot_timer = PLAYER_SHOOT_COOLDOWN

        # Fire based on weapon type
        if self.weapon_type == WEAPON_SPREAD:
            # Fire 3 shots in a spread pattern
            for angle_offset in [-SPREAD_SHOT_ANGLE, 0, SPREAD_SHOT_ANGLE]:
                shot = Shot(self.position.x, self.position.y)
                shot.velocity = (
                    pygame.Vector2(0, 1).rotate(self.rotation + angle_offset)
                    * PLAYER_SHOOT_SPEED
                )
        else:
            # Normal or rapid fire (single shot)
            shot = Shot(self.position.x, self.position.y)
            shot.velocity = (
                pygame.Vector2(0, 1).rotate(self.rotation) * PLAYER_SHOOT_SPEED
            )

    def rotate(self, dt):
        self.rotation += PLAYER_TURN_SPEED * dt

    def accelerate(self, dt):
        forward = pygame.Vector2(0, 1).rotate(self.rotation)
        acceleration = PLAYER_ACCELERATION
        max_speed = PLAYER_MAX_SPEED

        # Apply speed boost if active
        if self.speed_boost_timer > 0:
            acceleration *= 1.5
            max_speed *= 1.5

        self.velocity += forward * acceleration * dt

        # Limit max speed
        if self.velocity.length() > max_speed:
            self.velocity = self.velocity.normalize() * max_speed

    def respawn(self):
        self.position = pygame.Vector2(SCREEN_WIDTH / 2, SCREEN_HEIGHT / 2)
        self.velocity = pygame.Vector2(0, 0)
        self.rotation = 0
        self.invulnerable_timer = PLAYER_RESPAWN_INVULNERABILITY

    def is_invulnerable(self):
        return self.invulnerable_timer > 0 or self.shield_timer > 0

    def activate_shield(self, duration):
        self.shield_timer = duration

    def activate_speed_boost(self, duration):
        self.speed_boost_timer = duration

    def drop_bomb(self):
        if self.bomb_timer > 0:
            return
        self.bomb_timer = BOMB_COOLDOWN
        bomb = Bomb(self.position.x, self.position.y)
        # Bomb inherits player's velocity but slows down
        bomb.velocity = self.velocity * 0.5
