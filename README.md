# Terminal Snake Game

A classic Snake game implementation for the terminal using Python and the curses library.

## Features

- **Colorful Terminal UI**: Green snake, red food, yellow score display
- **Smooth Controls**: Use arrow keys to control the snake
- **Score Tracking**: Earn 10 points for each food item eaten
- **Game Over Detection**: Collision with walls or self ends the game
- **Restart Capability**: Press 'R' to restart after game over
- **Responsive Design**: Adapts to different terminal sizes

## Requirements

- Python 3.x
- windows-curses package (automatically installed)
- Terminal window of at least 40x20 characters for optimal experience

## How to Play

### Quick Start
1. Double-click `play_snake.bat` to start the game
2. Or run directly: `python snake_game.py`

### Controls
- **Arrow Keys**: Move the snake (Up, Down, Left, Right)
- **Q**: Quit the game
- **R**: Restart the game (when game over)

### Gameplay
1. Control the snake (@) to eat food (O)
2. Each food eaten increases your score by 10 points
3. Snake grows longer with each food consumed
4. Avoid hitting walls (#) or the snake's own body
5. Try to achieve the highest score possible!

## Game Elements

- `@` - Snake head (green, bold)
- `*` - Snake body (green)
- `O` - Food (red, bold)
- `#` - Wall borders (white)

## File Structure

```
SnakeGame/
├── snake_game.py      # Main game file
├── play_snake.bat     # Windows launcher
└── README.md          # This file
```

## Installation Details

The game was created with:
- Python 3.12.10
- windows-curses 2.4.1 (for Windows terminal support)

## Troubleshooting

- **"Terminal too small" error**: Resize your terminal window to at least 40 columns by 20 rows
- **Game not responding**: Make sure your terminal supports cursor keys
- **Colors not showing**: The game will work in black and white if colors aren't supported

Enjoy playing Terminal Snake! 🐍
