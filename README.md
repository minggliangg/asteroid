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

- **Arrow Keys (Left/Right)**: Rotate the ship
- **Arrow Key (Up)**: Thrust forward
- **Spacebar**: Shoot

### Objective

Destroy asteroids by shooting them. Large asteroids break into smaller pieces. Avoid colliding with asteroids or it's game over!

## Project Structure

- `main.py` - Main game loop and initialization
- `player.py` - Player ship class and controls
- `asteroid.py` - Asteroid objects
- `asteroidfield.py` - Asteroid spawning system
- `shot.py` - Projectile class
- `circleshape.py` - Base class for circular game objects
- `constants.py` - Game configuration and constants

## License

This project is open source and available under the MIT License.
