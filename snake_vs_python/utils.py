# utils.py
import random
import pygame
from constants import *

def get_random_position():
    """Get a random position on the grid"""
    x = random.randint(1, GRID_WIDTH - 2)
    y = random.randint(1, GRID_HEIGHT - 2)
    return (x, y)

def draw_text(surface, text, size, x, y, color=WHITE, font_name=None):
    """Draw text on the screen"""
    font = pygame.font.Font(font_name, size)
    text_surface = font.render(text, True, color)
    text_rect = text_surface.get_rect()
    text_rect.center = (x, y)
    surface.blit(text_surface, text_rect)
    return text_rect

def draw_grid_cell(surface, x, y, color, symbol=None):
    """Draw a cell on the grid"""
    rect = pygame.Rect(x * GRID_SIZE, y * GRID_SIZE, GRID_SIZE, GRID_SIZE)
    pygame.draw.rect(surface, color, rect)
    pygame.draw.rect(surface, WHITE, rect, 1)
    
    if symbol:
        font = pygame.font.Font(None, 16)
        text = font.render(symbol, True, BLACK)
        text_rect = text.get_rect(center=rect.center)
        surface.blit(text, text_rect)

def check_collision(pos1, pos2):
    """Check if two positions collide"""
    return pos1 == pos2

def get_distance(pos1, pos2):
    """Calculate distance between two positions"""
    return ((pos1[0] - pos2[0]) ** 2 + (pos1[1] - pos2[1]) ** 2) ** 0.5