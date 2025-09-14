# constants.py
import pygame

# Screen dimensions
SCREEN_WIDTH = 1000
SCREEN_HEIGHT = 700
GRID_SIZE = 20
GRID_WIDTH = SCREEN_WIDTH // GRID_SIZE
GRID_HEIGHT = SCREEN_HEIGHT // GRID_SIZE

# Colors
BLACK = (0, 0, 0)
WHITE = (255, 255, 255)
GREEN = (0, 255, 0)
RED = (255, 0, 0)
BLUE = (0, 0, 255)
YELLOW = (255, 255, 0)
PURPLE = (128, 0, 128)
ORANGE = (255, 165, 0)
CYAN = (0, 255, 255)
DARK_GREEN = (0, 128, 0)
DARK_RED = (128, 0, 0)
GRAY = (128, 128, 128)
LIGHT_GRAY = (192, 192, 192)

# Game settings
FPS = 10
INITIAL_SNAKE_LENGTH = 3

# Power-up types and their effects
POWERUPS = {
    'import': {'color': CYAN, 'effect': 'speed_boost', 'duration': 5000, 'symbol': '@'},
    'len()': {'color': YELLOW, 'effect': 'length_boost', 'duration': 0, 'symbol': 'L'},
    'range()': {'color': PURPLE, 'effect': 'barrier', 'duration': 3000, 'symbol': 'R'},
    'append()': {'color': ORANGE, 'effect': 'points', 'duration': 0, 'symbol': 'A'},
}

# Obstacles
OBSTACLES = {
    'SyntaxError': {'color': RED, 'symbol': '!'},
    'Bug': {'color': DARK_RED, 'symbol': '#'},
}

# Boss enemies
BOSSES = [
    {'name': 'InfiniteLoop Dragon', 'hp': 50, 'level': 5, 'color': PURPLE},
    {'name': 'MemoryError Monster', 'hp': 75, 'level': 10, 'color': RED},
    {'name': 'RecursionError Beast', 'hp': 100, 'level': 15, 'color': DARK_RED},
]

# Python concepts for food
PYTHON_CONCEPTS = [
    'def', 'class', 'import', 'for', 'while', 'if', 'elif', 'else',
    'try', 'except', 'finally', 'with', 'lambda', 'yield', 'return',
    'print', 'len', 'range', 'list', 'dict', 'tuple', 'set',
]

# Game modes
MODE_CLASSIC = 'Classic'
MODE_PYTHON = 'Python'