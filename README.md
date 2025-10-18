# Asteroids Game

A classic asteroids game built with Python and Pygame.

## Description

Navigate your spaceship through an asteroid field, shoot asteroids to break them apart, and survive as long as possible. This is a recreation of the classic arcade game where you control a triangular ship that can rotate, thrust forward, and fire shots to destroy incoming asteroids.

## Requirements

- Python >= 3.13
- pygame 2.6.1

## Installation

1. Clone the repository:
```bash
git clone <repository-url>
cd asteroids-game
```

2. Install dependencies:
```bash
pip install pygame==2.6.1
```

Or using uv:
```bash
uv sync
```

## How to Play

Run the game:
```bash
python main.py
```

### Controls

- **W/S**: Accelerate forward/backward
- **A/D**: Rotate left/right
- **Spacebar**: Shoot
- **1/2/3**: Switch weapon types
  - **1**: Normal weapon (single shot)
  - **2**: Spread weapon (3-shot pattern)
  - **3**: Rapid fire weapon
- **B**: Drop bomb (2 second fuse)

### Objective

Destroy asteroids by shooting them to earn points. Collect power-ups to gain temporary advantages:
- **Blue Shield**: 10 seconds of invulnerability
- **Yellow Speed Boost**: 8 seconds of increased speed and acceleration

Survive as long as possible! You have 3 lives. Each asteroid destroyed gives you points:
- Large asteroids: 20 points
- Medium asteroids: 50 points
- Small asteroids: 100 points

### Features

- **Lumpy Asteroids**: Irregularly shaped asteroids for variety
- **Screen Wrapping**: Player and asteroids wrap around screen edges (bullets don't)
- **Particle Explosions**: Visual effects when asteroids are destroyed
- **Multiple Weapon Types**: Switch between different firing modes
- **Power-ups**: Randomly spawn from destroyed asteroids
- **Bomb Weapon**: Area damage that destroys multiple asteroids at once
- **Physics-based Movement**: Acceleration and friction for realistic ship controls

## Project Structure

- `main.py` - Main game loop and initialization
- `player.py` - Player ship class with triangular hitbox and controls
- `asteroid.py` - Lumpy asteroid objects with physics
- `asteroidfield.py` - Asteroid spawning system
- `shot.py` - Projectile class
- `bomb.py` - Bomb weapon with explosion radius
- `powerup.py` - Shield and speed boost power-ups
- `particle.py` - Particle effects for explosions
- `circleshape.py` - Base class for circular game objects
- `polygonshape.py` - Base class for polygon-shaped objects with collision detection
- `constants.py` - Game configuration and constants

## License

This project is open source and available under the MIT License.
