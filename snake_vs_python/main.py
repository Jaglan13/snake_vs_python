import pygame
import sys
import os

# Add the game directory to the path
sys.path.append(os.path.dirname(__file__))

from game import Game

def main():
    """Main entry point of the game"""
    game = Game()
    game.run()

if __name__ == "__main__":
    main()