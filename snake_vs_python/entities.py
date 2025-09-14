# entities.py
import pygame
import random
from constants import *
from utils import *

class Snake:
    def __init__(self, x, y, color, name="Snake"):
        self.body = [(x, y), (x-1, y), (x-2, y)]
        self.direction = (1, 0)
        self.color = color
        self.name = name
        self.grow = False
        self.speed_boost = False
        self.barrier_active = False
        self.barrier_end_time = 0
        self.speed_boost_end_time = 0
        
    def move(self):
        """Move the snake"""
        head = self.body[0]
        new_head = (head[0] + self.direction[0], head[1] + self.direction[1])
        self.body.insert(0, new_head)
        
        if not self.grow:
            self.body.pop()
        else:
            self.grow = False
    
    def change_direction(self, new_direction):
        """Change snake direction (prevent 180-degree turns)"""
        if (new_direction[0] * -1, new_direction[1] * -1) != self.direction:
            self.direction = new_direction
    
    def get_head(self):
        """Get the head position"""
        return self.body[0]
    
    def grow_snake(self):
        """Make the snake grow on next move"""
        self.grow = True
    
    def check_wall_collision(self):
        """Check if snake hit the wall"""
        head = self.get_head()
        return (head[0] < 0 or head[0] >= GRID_WIDTH or 
                head[1] < 0 or head[1] >= GRID_HEIGHT)
    
    def check_self_collision(self):
        """Check if snake hit itself"""
        head = self.get_head()
        return head in self.body[1:]
    
    def draw(self, surface):
        """Draw the snake"""
        for i, segment in enumerate(self.body):
            color = self.color
            if i == 0:  # Head
                color = tuple(min(255, c + 50) for c in self.color)
            draw_grid_cell(surface, segment[0], segment[1], color)
            
        # Draw barrier effect
        if self.barrier_active:
            for segment in self.body:
                pygame.draw.circle(surface, CYAN, 
                                 (segment[0] * GRID_SIZE + GRID_SIZE // 2,
                                  segment[1] * GRID_SIZE + GRID_SIZE // 2),
                                 GRID_SIZE // 2 + 3, 2)

class Food:
    def __init__(self):
        self.position = get_random_position()
        self.concept = random.choice(PYTHON_CONCEPTS)
        self.color = GREEN
        
    def draw(self, surface):
        """Draw the food"""
        draw_grid_cell(surface, self.position[0], self.position[1], 
                      self.color, self.concept[:3])

class PowerUp:
    def __init__(self):
        self.position = get_random_position()
        self.type = random.choice(list(POWERUPS.keys()))
        self.color = POWERUPS[self.type]['color']
        self.symbol = POWERUPS[self.type]['symbol']
        self.spawn_time = pygame.time.get_ticks()
        self.lifetime = 10000  # 10 seconds
        
    def draw(self, surface):
        """Draw the power-up"""
        # Blink effect when about to expire
        current_time = pygame.time.get_ticks()
        if current_time - self.spawn_time > self.lifetime - 3000:
            if (current_time // 200) % 2:
                return
                
        draw_grid_cell(surface, self.position[0], self.position[1], 
                      self.color, self.symbol)
    
    def is_expired(self):
        """Check if power-up has expired"""
        return pygame.time.get_ticks() - self.spawn_time > self.lifetime

class Obstacle:
    def __init__(self):
        self.position = get_random_position()
        self.type = random.choice(list(OBSTACLES.keys()))
        self.color = OBSTACLES[self.type]['color']
        self.symbol = OBSTACLES[self.type]['symbol']
        
    def draw(self, surface):
        """Draw the obstacle"""
        draw_grid_cell(surface, self.position[0], self.position[1], 
                      self.color, self.symbol)

class Boss:
    def __init__(self, boss_info):
        self.name = boss_info['name']
        self.max_hp = boss_info['hp']
        self.hp = self.max_hp
        self.color = boss_info['color']
        self.position = (GRID_WIDTH // 2, GRID_HEIGHT // 2)
        self.size = 3  # Boss is 3x3
        self.move_timer = 0
        self.attack_timer = 0
        
    def update(self):
        """Update boss behavior"""
        current_time = pygame.time.get_ticks()
        
        # Move every 2 seconds
        if current_time - self.move_timer > 2000:
            self.move()
            self.move_timer = current_time
            
    def move(self):
        """Move boss randomly"""
        directions = [(0, 1), (0, -1), (1, 0), (-1, 0)]
        direction = random.choice(directions)
        new_x = max(1, min(GRID_WIDTH - self.size - 1, 
                          self.position[0] + direction[0]))
        new_y = max(1, min(GRID_HEIGHT - self.size - 1, 
                          self.position[1] + direction[1]))
        self.position = (new_x, new_y)
        
    def get_occupied_positions(self):
        """Get all positions occupied by the boss"""
        positions = []
        for dx in range(self.size):
            for dy in range(self.size):
                positions.append((self.position[0] + dx, self.position[1] + dy))
        return positions
        
    def take_damage(self):
        """Boss takes damage"""
        self.hp -= 1
        return self.hp <= 0
        
    def draw(self, surface):
        """Draw the boss"""
        for dx in range(self.size):
            for dy in range(self.size):
                x, y = self.position[0] + dx, self.position[1] + dy
                intensity = 255 - (self.hp / self.max_hp) * 100
                color = tuple(max(0, min(255, c - intensity)) for c in self.color)
                draw_grid_cell(surface, x, y, color, 'B' if dx == 1 and dy == 1 else '')
        
        # Draw HP bar
        bar_width = self.size * GRID_SIZE
        bar_height = 8
        bar_x = self.position[0] * GRID_SIZE
        bar_y = (self.position[1] - 1) * GRID_SIZE
        
        # Background bar
        pygame.draw.rect(surface, RED, (bar_x, bar_y, bar_width, bar_height))
        # Health bar
        health_width = (self.hp / self.max_hp) * bar_width
        pygame.draw.rect(surface, GREEN, (bar_x, bar_y, health_width, bar_height))