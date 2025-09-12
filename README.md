# Space Shooter - CS50P Final Project

#### Video Demo: <URL HERE>

#### Description:

This is a simple space shooter game built with pygame-ce for the CS50P final project. The player controls a spaceship and must shoot down incoming enemies while avoiding collisions. The game features:

- **Player Movement**: Use WASD or arrow keys to move the spaceship around the screen
- **Shooting**: Press SPACE to shoot bullets at enemies
- **Enemy Waves**: Enemies spawn continuously from the top of the screen
- **Collision Detection**: Bullets destroy enemies (+10 points), enemies damage the player
- **Health System**: Player has 3 health points, game ends when health reaches 0
- **Score System**: Earn points by destroying enemies
- **Game Over Screen**: Shows final score with options to restart (R) or quit (Q)

## How to Play

1. Install the required dependency: `pip install pygame-ce`
2. Run the game: `python project.py`
3. Use WASD or arrow keys to move your spaceship
4. Press SPACE to shoot bullets at the red enemy ships
5. Avoid colliding with enemies to preserve your health
6. Try to achieve the highest score possible!

## Controls

- **Movement**: WASD keys or Arrow keys
- **Shoot**: SPACE bar
- **Restart**: R (when game over)
- **Quit**: Q (anytime)

## Project Structure

```txt
CS50P-Final-Project/
├── project.py          # Main game file
├── test_project.py     # Unit tests
├── requirements.txt    # Dependencies (pygame-ce)
├── README.md          # This file
├── STORY.md           # Original story concept
├── LICENSE            # Project license
└── assets/            # Game assets directory
    ├── README.md      # Asset placement guide
    ├── images/        # Image assets (optional)
    └── sounds/        # Sound assets (optional)
```

## Features Implemented

- Object-oriented design with separate classes for Player, Enemy, Bullet, and Game
- Collision detection using pygame rectangles
- Continuous enemy spawning with configurable spawn rate
- Boundary checking to keep player within screen bounds
- Game state management (playing, game over, restart)
- Score tracking and display
- Health system with visual feedback
- Clean separation of game logic and rendering

## Testing

The project includes comprehensive unit tests in `test_project.py`. To run the tests:

```bash
pip install pytest
python -m pytest test_project.py -v
```

## Assets

The game currently uses simple colored shapes (no external assets required):

- Player: Blue triangle
- Enemies: Red rectangles
- Bullets: Yellow rectangles
- Background: Black

Optional image and sound assets can be added to the `assets/` directory. See `assets/README.md` for detailed guidance on asset placement and requirements.

## Requirements Met

This project fulfills all CS50P final project requirements:

- ✅ Implemented in Python
- ✅ Has a main function and uses `if __name__ == "__main__"`
- ✅ Has at least 3 functions besides main (Player.move, Game.shoot, Game.check_collisions, etc.)
- ✅ Includes test_project.py with comprehensive unit tests
- ✅ Uses pip-installable libraries (pygame-ce)
- ✅ README.md with complete project description
