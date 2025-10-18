import sys
import pygame
from constants import *
from player import Player
from asteroid import Asteroid
from asteroidfield import AsteroidField
from shot import Shot
from particle import Particle, create_explosion
from powerup import (
    PowerUp,
    should_spawn_powerup,
    create_random_powerup,
    POWERUP_SHIELD,
    POWERUP_SPEED,
    SHIELD_DURATION,
    SPEED_BOOST_DURATION,
)
from bomb import Bomb


def main():
    pygame.init()
    screen = pygame.display.set_mode((SCREEN_WIDTH, SCREEN_HEIGHT))
    clock = pygame.time.Clock()

    # Game state
    score = 0
    font = pygame.font.Font(None, 36)

    # Load background image (optional)
    background = None
    try:
        background = pygame.image.load(BACKGROUND_IMAGE_PATH)
        background = pygame.transform.scale(background, (SCREEN_WIDTH, SCREEN_HEIGHT))
    except:
        # If no background image, create a starfield
        background = pygame.Surface((SCREEN_WIDTH, SCREEN_HEIGHT))
        background.fill("black")
        import random

        for _ in range(100):
            x = random.randint(0, SCREEN_WIDTH)
            y = random.randint(0, SCREEN_HEIGHT)
            pygame.draw.circle(background, "white", (x, y), 1)

    updatable = pygame.sprite.Group()
    drawable = pygame.sprite.Group()
    asteroids = pygame.sprite.Group()
    shots = pygame.sprite.Group()
    particles = pygame.sprite.Group()
    powerups = pygame.sprite.Group()
    bombs = pygame.sprite.Group()

    Asteroid.containers = (asteroids, updatable, drawable)
    Shot.containers = (shots, updatable, drawable)
    AsteroidField.containers = updatable
    asteroid_field = AsteroidField()
    Particle.containers = (particles, updatable, drawable)
    PowerUp.containers = (powerups, updatable, drawable)
    Bomb.containers = (bombs, updatable, drawable)

    Player.containers = (updatable, drawable)

    player = Player(SCREEN_WIDTH / 2, SCREEN_HEIGHT / 2)

    dt = 0

    while True:
        for event in pygame.event.get():
            if event.type == pygame.QUIT:
                return

        updatable.update(dt)

        for asteroid in asteroids:
            if player.collides_with_circle(asteroid) and not player.is_invulnerable():
                player.lives -= 1
                if player.lives <= 0:
                    print("Game over!")
                    print(f"Final Score: {score}")
                    sys.exit()
                else:
                    player.respawn()
            for shot in shots:
                if asteroid.collides_with(shot):
                    shot.kill()
                    # Create explosion effect
                    create_explosion(asteroid.position.x, asteroid.position.y)
                    # Maybe spawn a power-up
                    if should_spawn_powerup():
                        create_random_powerup(asteroid.position.x, asteroid.position.y)
                    points = asteroid.split()
                    if points:
                        score += points

        # Check for power-up collection
        for powerup in powerups:
            if powerup.collides_with(player):
                if powerup.powerup_type == POWERUP_SHIELD:
                    player.activate_shield(SHIELD_DURATION)
                elif powerup.powerup_type == POWERUP_SPEED:
                    player.activate_speed_boost(SPEED_BOOST_DURATION)
                powerup.kill()

        # Check for bomb explosions
        for bomb in bombs:
            if bomb.exploded:
                # Destroy all asteroids in explosion radius
                for asteroid in asteroids:
                    if (
                        bomb.position.distance_to(asteroid.position)
                        <= bomb.get_explosion_radius()
                    ):
                        create_explosion(asteroid.position.x, asteroid.position.y)
                        points = asteroid.split()
                        if points:
                            score += points
                # Create big explosion effect
                create_explosion(bomb.position.x, bomb.position.y, count=30)
                bomb.kill()

        # Draw background
        screen.blit(background, (0, 0))

        for obj in drawable:
            obj.draw(screen)

        # Draw score
        score_text = font.render(f"Score: {score}", True, "white")
        screen.blit(score_text, (10, 10))

        # Draw lives
        lives_text = font.render(f"Lives: {player.lives}", True, "white")
        screen.blit(lives_text, (10, 50))

        # Draw weapon type
        weapon_names = ["Normal", "Spread", "Rapid"]
        weapon_text = font.render(
            f"Weapon: {weapon_names[player.weapon_type]}", True, "white"
        )
        screen.blit(weapon_text, (10, 90))

        # Draw bomb cooldown indicator
        if player.bomb_timer > 0:
            bomb_text = font.render(f"Bomb: {player.bomb_timer:.1f}s", True, "orange")
        else:
            bomb_text = font.render("Bomb: Ready", True, "green")
        screen.blit(bomb_text, (10, 130))

        pygame.display.flip()

        # limit the framerate to 60 FPS
        dt = clock.tick(60) / 1000


if __name__ == "__main__":
    main()
