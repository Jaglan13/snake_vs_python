# game.py
import pygame
import random
import sys
from constants import *
from entities import *
from utils import *

class Game:
    def __init__(self):
        pygame.init()
        self.screen = pygame.display.set_mode((SCREEN_WIDTH, SCREEN_HEIGHT))
        pygame.display.set_caption("Snake vs. Python")
        self.clock = pygame.time.Clock()
        
        # Game state
        self.state = 'menu'  # menu, playing, game_over, tutorial
        self.mode = MODE_CLASSIC
        self.level = 1
        self.score = 0
        self.high_score = 0
        
        # Game objects
        self.player_snake = None
        self.enemy_snake = None
        self.food = None
        self.powerups = []
        self.obstacles = []
        self.boss = None
        
        # Timers
        self.powerup_spawn_timer = 0
        self.obstacle_spawn_timer = 0
        self.enemy_move_timer = 0
        
        # Effects
        self.messages = []
        
        self.init_game()
        
    def init_game(self):
        """Initialize game objects"""
        # Create snakes
        self.player_snake = Snake(5, GRID_HEIGHT // 2, BLUE, "Python")
        self.enemy_snake = Snake(GRID_WIDTH - 6, GRID_HEIGHT // 2, RED, "Snake")
        self.enemy_snake.direction = (-1, 0)
        
        # Create initial food
        self.spawn_food()
        
        # Clear collections
        self.powerups.clear()
        self.obstacles.clear()
        self.boss = None
        
    def spawn_food(self):
        """Spawn new food"""
        while True:
            self.food = Food()
            if (self.food.position not in self.player_snake.body and 
                self.food.position not in self.enemy_snake.body):
                break
                
    def spawn_powerup(self):
        """Spawn a power-up"""
        if len(self.powerups) < 3:  # Max 3 power-ups
            powerup = PowerUp()
            if (powerup.position not in self.player_snake.body and 
                powerup.position not in self.enemy_snake.body):
                self.powerups.append(powerup)
                
    def spawn_obstacle(self):
        """Spawn an obstacle"""
        if len(self.obstacles) < 5:  # Max 5 obstacles
            obstacle = Obstacle()
            if (obstacle.position not in self.player_snake.body and 
                obstacle.position not in self.enemy_snake.body):
                self.obstacles.append(obstacle)
                
    def spawn_boss(self):
        """Spawn a boss"""
        for boss_info in BOSSES:
            if self.level == boss_info['level']:
                self.boss = Boss(boss_info)
                self.add_message(f"Boss Battle: {boss_info['name']}!", 3000)
                break
                
    def handle_events(self):
        """Handle pygame events"""
        for event in pygame.event.get():
            if event.type == pygame.QUIT:
                return False
                
            if event.type == pygame.KEYDOWN:
                if self.state == 'menu':
                    self.handle_menu_input(event.key)
                elif self.state == 'playing':
                    self.handle_game_input(event.key)
                elif self.state == 'game_over':
                    if event.key == pygame.K_SPACE:
                        self.restart_game()
                    elif event.key == pygame.K_ESCAPE:
                        self.state = 'menu'
                elif self.state == 'tutorial':
                    if event.key == pygame.K_ESCAPE:
                        self.state = 'menu'
                        
        return True
        
    def handle_menu_input(self, key):
        """Handle menu input"""
        if key == pygame.K_1:
            self.mode = MODE_CLASSIC
            self.start_game()
        elif key == pygame.K_2:
            self.mode = MODE_PYTHON
            self.start_game()
        elif key == pygame.K_t:
            self.state = 'tutorial'
        elif key == pygame.K_ESCAPE:
            pygame.quit()
            sys.exit()
            
    def handle_game_input(self, key):
        """Handle game input"""
        # Player controls
        if key == pygame.K_UP or key == pygame.K_w:
            self.player_snake.change_direction((0, -1))
        elif key == pygame.K_DOWN or key == pygame.K_s:
            self.player_snake.change_direction((0, 1))
        elif key == pygame.K_LEFT or key == pygame.K_a:
            self.player_snake.change_direction((-1, 0))
        elif key == pygame.K_RIGHT or key == pygame.K_d:
            self.player_snake.change_direction((1, 0))
        elif key == pygame.K_ESCAPE:
            self.state = 'menu'
            
    def start_game(self):
        """Start the game"""
        self.state = 'playing'
        self.level = 1
        self.score = 0
        self.init_game()
        
    def restart_game(self):
        """Restart the game"""
        self.start_game()
        
    def update_game(self):
        """Update game logic"""
        if self.state != 'playing':
            return
            
        current_time = pygame.time.get_ticks()
        
        # Update snakes
        self.player_snake.move()
        
        # Simple AI for enemy snake
        if current_time - self.enemy_move_timer > 300:
            self.update_enemy_ai()
            self.enemy_move_timer = current_time
            
        self.enemy_snake.move()
        
        # Update effects
        self.update_effects()
        
        # Spawn objects based on mode
        if self.mode == MODE_PYTHON:
            if current_time - self.powerup_spawn_timer > 8000:
                self.spawn_powerup()
                self.powerup_spawn_timer = current_time
                
            if current_time - self.obstacle_spawn_timer > 15000:
                self.spawn_obstacle()
                self.obstacle_spawn_timer = current_time
                
        # Update boss
        if self.boss:
            self.boss.update()
            
        # Check collisions
        self.check_collisions()
        
        # Clean up expired powerups
        self.powerups = [p for p in self.powerups if not p.is_expired()]
        
        # Update messages
        self.messages = [(msg, end_time) for msg, end_time in self.messages 
                        if current_time < end_time]
        
    def update_enemy_ai(self):
        """Simple AI for enemy snake"""
        head = self.enemy_snake.get_head()
        
        if self.food:
            target = self.food.position
            dx = target[0] - head[0]
            dy = target[1] - head[1]
            
            # Choose direction towards food
            if abs(dx) > abs(dy):
                if dx > 0:
                    self.enemy_snake.change_direction((1, 0))
                else:
                    self.enemy_snake.change_direction((-1, 0))
            else:
                if dy > 0:
                    self.enemy_snake.change_direction((0, 1))
                else:
                    self.enemy_snake.change_direction((0, -1))
                    
    def update_effects(self):
        """Update active effects"""
        current_time = pygame.time.get_ticks()
        
        # Speed boost
        if (self.player_snake.speed_boost and 
            current_time > self.player_snake.speed_boost_end_time):
            self.player_snake.speed_boost = False
            self.add_message("Speed boost ended", 1000)
            
        # Barrier
        if (self.player_snake.barrier_active and 
            current_time > self.player_snake.barrier_end_time):
            self.player_snake.barrier_active = False
            self.add_message("Barrier deactivated", 1000)
            
    def check_collisions(self):
        """Check all collisions"""
        player_head = self.player_snake.get_head()
        enemy_head = self.enemy_snake.get_head()
        
        # Wall collisions
        if self.player_snake.check_wall_collision():
            if not self.player_snake.barrier_active:
                self.game_over("Player hit wall!")
                return
                
        if self.enemy_snake.check_wall_collision():
            if len(self.enemy_snake.body) > 1:
                self.enemy_snake.body = self.enemy_snake.body[:-1]  # Shrink enemy
            self.enemy_snake.change_direction((random.choice([-1, 1]), 0))
            
        # Self collisions
        if self.player_snake.check_self_collision():
            if not self.player_snake.barrier_active:
                self.game_over("Player hit itself!")
                return
                
        if self.enemy_snake.check_self_collision():
            if len(self.enemy_snake.body) > 1:
                self.enemy_snake.body = self.enemy_snake.body[:-2]
            
        # Snake vs Snake collision
        if player_head in self.enemy_snake.body:
            if not self.player_snake.barrier_active:
                self.game_over("Collision with enemy snake!")
                return
                
        if enemy_head in self.player_snake.body:
            self.score += 50
            if len(self.enemy_snake.body) > 1:
                self.enemy_snake.body = self.enemy_snake.body[:-1]
            self.add_message("Hit enemy snake! +50", 2000)
            
        # Food collision
        if self.food and player_head == self.food.position:
            self.player_snake.grow_snake()
            self.score += 10
            self.add_message(f"Ate {self.food.concept}! +10", 1000)
            self.spawn_food()
            
        if self.food and enemy_head == self.food.position:
            self.enemy_snake.grow_snake()
            self.spawn_food()
            
        # Power-up collisions
        for powerup in self.powerups[:]:
            if player_head == powerup.position:
                self.apply_powerup(powerup)
                self.powerups.remove(powerup)
                
        # Obstacle collisions
        for obstacle in self.obstacles:
            if player_head == obstacle.position:
                if not self.player_snake.barrier_active:
                    self.game_over(f"Hit {obstacle.type}!")
                    return
                    
        # Boss collisions
        if self.boss:
            boss_positions = self.boss.get_occupied_positions()
            if player_head in boss_positions:
                if self.boss.take_damage():
                    self.score += 200
                    self.add_message(f"Defeated {self.boss.name}! +200", 3000)
                    self.boss = None
                    self.level += 1
                    self.add_message(f"Level {self.level}!", 2000)
                else:
                    self.add_message("Boss hit! Keep attacking!", 1000)
                    
        # Check for boss spawn
        if not self.boss:
            self.spawn_boss()
            
    def apply_powerup(self, powerup):
        """Apply power-up effect"""
        effect = POWERUPS[powerup.type]['effect']
        duration = POWERUPS[powerup.type]['duration']
        current_time = pygame.time.get_ticks()
        
        if effect == 'speed_boost':
            self.player_snake.speed_boost = True
            self.player_snake.speed_boost_end_time = current_time + duration
            self.add_message("Speed boost activated!", 2000)
            
        elif effect == 'length_boost':
            for _ in range(3):
                self.player_snake.grow_snake()
            self.add_message("Length increased!", 2000)
            
        elif effect == 'barrier':
            self.player_snake.barrier_active = True
            self.player_snake.barrier_end_time = current_time + duration
            self.add_message("Barrier activated!", 2000)
            
        elif effect == 'points':
            self.score += 50
            self.add_message("Bonus points! +50", 2000)
            
    def add_message(self, text, duration):
        """Add a temporary message"""
        end_time = pygame.time.get_ticks() + duration
        self.messages.append((text, end_time))
        
    def game_over(self, reason):
        """End the game"""
        self.state = 'game_over'
        if self.score > self.high_score:
            self.high_score = self.score
        self.add_message(reason, 5000)
        
    def draw(self):
        """Draw everything"""
        self.screen.fill(BLACK)
        
        if self.state == 'menu':
            self.draw_menu()
        elif self.state == 'tutorial':
            self.draw_tutorial()
        elif self.state == 'playing':
            self.draw_game()
        elif self.state == 'game_over':
            self.draw_game()
            self.draw_game_over()
            
        pygame.display.flip()
        
    def draw_menu(self):
        """Draw the main menu"""
        title_y = SCREEN_HEIGHT // 4
        draw_text(self.screen, "SNAKE vs. PYTHON", 72, 
                 SCREEN_WIDTH // 2, title_y, YELLOW)
        draw_text(self.screen, "The Ultimate Programming Battle!", 36, 
                 SCREEN_WIDTH // 2, title_y + 80, WHITE)
        
        menu_y = SCREEN_HEIGHT // 2
        draw_text(self.screen, "Press 1 for Classic Mode", 36, 
                 SCREEN_WIDTH // 2, menu_y, GREEN)
        draw_text(self.screen, "Press 2 for Python Mode", 36, 
                 SCREEN_WIDTH // 2, menu_y + 50, CYAN)
        draw_text(self.screen, "Press T for Tutorial", 36, 
                 SCREEN_WIDTH // 2, menu_y + 100, ORANGE)
        draw_text(self.screen, "Press ESC to Exit", 36, 
                 SCREEN_WIDTH // 2, menu_y + 150, RED)
                 
        if self.high_score > 0:
            draw_text(self.screen, f"High Score: {self.high_score}", 24, 
                     SCREEN_WIDTH // 2, SCREEN_HEIGHT - 50, WHITE)
                     
    def draw_tutorial(self):
        """Draw tutorial screen"""
        y_offset = 50
        lines = [
            "SNAKE vs. PYTHON - Tutorial",
            "",
            "CONTROLS:",
            "Arrow Keys or WASD - Move your Python",
            "ESC - Return to menu",
            "",
            "CLASSIC MODE:",
            "• Eat food to grow and gain points",
            "• Avoid walls and your own tail",
            "• Compete with the enemy snake",
            "",
            "PYTHON MODE (Educational):",
            "• Collect Python concepts (def, class, import, etc.)",
            "• Power-ups based on Python functions:",
            "  @ import - Speed boost",
            "  L len() - Length increase", 
            "  R range() - Protective barrier",
            "  A append() - Bonus points",
            "• Avoid bugs and syntax errors (!)",
            "• Face boss battles every 5 levels",
            "",
            "Press ESC to return to menu"
        ]
        
        for i, line in enumerate(lines):
            color = WHITE
            if line.startswith("•"):
                color = CYAN
            elif line.endswith(":"):
                color = YELLOW
            elif line.startswith("SNAKE vs. PYTHON"):
                color = GREEN
                
            draw_text(self.screen, line, 24, SCREEN_WIDTH // 2, 
                     y_offset + i * 30, color)
                     
    def draw_game(self):
        """Draw the game screen"""
        # Draw border
        pygame.draw.rect(self.screen, WHITE, (0, 0, SCREEN_WIDTH, SCREEN_HEIGHT), 2)
        
        # Draw snakes
        self.player_snake.draw(self.screen)
        self.enemy_snake.draw(self.screen)
        
        # Draw food
        if self.food:
            self.food.draw(self.screen)
            
        # Draw power-ups
        for powerup in self.powerups:
            powerup.draw(self.screen)
            
        # Draw obstacles
        for obstacle in self.obstacles:
            obstacle.draw(self.screen)
            
        # Draw boss
        if self.boss:
            self.boss.draw(self.screen)
            
        # Draw UI
        self.draw_ui()
        
    def draw_ui(self):
        """Draw user interface"""
        # Score and info
        info_y = 20
        draw_text(self.screen, f"Score: {self.score}", 24, 100, info_y, WHITE)
        draw_text(self.screen, f"Level: {self.level}", 24, 250, info_y, WHITE)
        draw_text(self.screen, f"Mode: {self.mode}", 24, 400, info_y, WHITE)
        
        # Snake lengths
        draw_text(self.screen, f"Python: {len(self.player_snake.body)}", 24, 
                 600, info_y, BLUE)
        draw_text(self.screen, f"Snake: {len(self.enemy_snake.body)}", 24, 
                 800, info_y, RED)
        
        # Active effects
        effects_y = SCREEN_HEIGHT - 40
        if self.player_snake.speed_boost:
            draw_text(self.screen, "SPEED BOOST", 18, 100, effects_y, CYAN)
        if self.player_snake.barrier_active:
            draw_text(self.screen, "BARRIER", 18, 250, effects_y, PURPLE)
            
        # Boss info
        if self.boss:
            boss_info = f"{self.boss.name}: {self.boss.hp}/{self.boss.max_hp} HP"
            draw_text(self.screen, boss_info, 20, SCREEN_WIDTH // 2, 50, RED)
            
        # Messages
        for i, (message, _) in enumerate(self.messages):
            draw_text(self.screen, message, 20, SCREEN_WIDTH // 2, 
                     100 + i * 25, YELLOW)
                     
    def draw_game_over(self):
        """Draw game over screen"""
        # Semi-transparent overlay
        overlay = pygame.Surface((SCREEN_WIDTH, SCREEN_HEIGHT))
        overlay.set_alpha(128)
        overlay.fill(BLACK)
        self.screen.blit(overlay, (0, 0))
        
        # Game over text
        draw_text(self.screen, "GAME OVER", 72, 
                 SCREEN_WIDTH // 2, SCREEN_HEIGHT // 2 - 100, RED)
        draw_text(self.screen, f"Final Score: {self.score}", 36, 
                 SCREEN_WIDTH // 2, SCREEN_HEIGHT // 2 - 50, WHITE)
                 
        if self.score == self.high_score:
            draw_text(self.screen, "NEW HIGH SCORE!", 48, 
                     SCREEN_WIDTH // 2, SCREEN_HEIGHT // 2, YELLOW)
                     
        draw_text(self.screen, "Press SPACE to play again", 24, 
                 SCREEN_WIDTH // 2, SCREEN_HEIGHT // 2 + 50, GREEN)
        draw_text(self.screen, "Press ESC for main menu", 24, 
                 SCREEN_WIDTH // 2, SCREEN_HEIGHT // 2 + 80, WHITE)
                 
    def run(self):
        """Main game loop"""
        running = True
        while running:
            # Handle events
            running = self.handle_events()
            
            # Update game
            self.update_game()
            
            # Draw everything
            self.draw()
            
            # Control frame rate
            fps = FPS
            if self.player_snake and self.player_snake.speed_boost:
                fps = FPS * 2  # Double speed when boosted
            self.clock.tick(fps)
            
        pygame.quit()