# README.md - Game Documentation
# ===============================

"""
# Snake vs. Python Game

## Overview
Snake vs. Python is an educational twist on the classic Snake game that combines entertainment with Python programming education. Players control a "Python" snake that competes against a traditional "Snake" while learning programming concepts.

## Features

### Game Modes
1. **Classic Mode**: Traditional snake gameplay with competitive AI
2. **Python Mode**: Educational mode with programming-themed power-ups and obstacles

### Educational Elements
- **Python Concepts as Food**: Collect Python keywords (def, class, import, etc.)
- **Programming Power-ups**:
  - `import` (@): Speed boost for 5 seconds
  - `len()` (L): Increases snake length by 3 segments
  - `range()` (R): Protective barrier for 3 seconds
  - `append()` (A): Bonus 50 points
- **Code Obstacles**:
  - `SyntaxError` (!): Red obstacles that end the game
  - `Bug` (#): Moving obstacles to avoid
- **Boss Battles**: Face programming-themed bosses every 5 levels
  - InfiniteLoop Dragon (Level 5)
  - MemoryError Monster (Level 10)
  - RecursionError Beast (Level 15)

### Controls
- **Movement**: Arrow keys or WASD
- **Menu Navigation**: Number keys (1, 2) and letter keys
- **ESC**: Return to menu or exit

### Scoring System
- Food: +10 points
- Enemy snake collision: +50 points
- Boss defeat: +200 points
- Power-up bonuses: +50 points (append())

## File Structure
```
snake_vs_python/
├── main.py          # Entry point
├── game.py          # Main game logic
├── entities.py      # Game objects (Snake, Food, PowerUp, etc.)
├── constants.py     # Game constants and configuration
├── utils.py         # Utility functions
└── README.md        # This file
```

## Installation & Running
1. Install Python 3.7+ and pygame:
   ```bash
   pip install pygame
   ```
2. Run the game:
   ```bash
   python main.py
   ```

## Game Mechanics

### Snake Movement
- Classic snake movement with growth on food consumption
- Prevention of 180-degree turns
- Wall and self-collision detection

### AI Enemy
- Simple pathfinding AI that targets food
- Collision avoidance with walls
- Competitive behavior against player

### Power-up System
- Timed power-ups with visual effects
- Stacking effects (multiple power-ups can be active)
- Visual indicators for active effects

### Boss Battles
- Multi-cell boss entities
- Health bar system
- Special movement patterns
- High point rewards

## Educational Value
- **Vocabulary Building**: Exposure to Python keywords and concepts
- **Visual Learning**: Associate programming terms with game mechanics
- **Progressive Difficulty**: Introduction of concepts at appropriate levels
- **Positive Reinforcement**: Rewards for collecting programming concepts

## Technical Details
- **Framework**: Pygame
- **Resolution**: 1000x700 pixels
- **Grid System**: 20x20 pixel cells
- **Frame Rate**: 10 FPS (20 FPS with speed boost)
- **Color Coding**: Consistent color scheme for different game elements

## Future Enhancements
- Sound effects and background music
- More boss types and special abilities
- Multiplayer mode
- Code snippet puzzles
- Achievement system
- Difficulty settings

## Contributing
This is a complete, standalone implementation. Feel free to modify and extend:
- Add new power-ups based on Python concepts
- Create additional boss types
- Implement sound effects
- Add animation effects
- Create new game modes

Enjoy learning Python while playing!
"""

# ===============================
# requirements.txt
# ===============================

"""
pygame>=2.0.0
"""