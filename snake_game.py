#!/usr/bin/env python3
"""
Terminal Snake Game
A classic Snake game implementation for the terminal using curses library.
Use arrow keys to control the snake, eat food to grow and increase your score!
"""

import curses
import random
import time
from collections import deque
from enum import Enum

class Direction(Enum):
    UP = (-1, 0)
    DOWN = (1, 0)
    LEFT = (0, -1)
    RIGHT = (0, 1)

class SnakeGame:
    def __init__(self, stdscr):
        self.stdscr = stdscr
        self.height, self.width = stdscr.getmaxyx()
        
        # Game boundaries (leave space for borders and UI)
        self.game_height = self.height - 4
        self.game_width = self.width - 2
        
        # Initialize game state
        self.reset_game()
        
        # Setup curses
        curses.curs_set(0)  # Hide cursor
        stdscr.nodelay(1)   # Non-blocking input
        stdscr.timeout(150) # Game speed (milliseconds)
        
        # Initialize colors if supported
        if curses.has_colors():
            curses.start_color()
            curses.init_pair(1, curses.COLOR_GREEN, curses.COLOR_BLACK)  # Snake
            curses.init_pair(2, curses.COLOR_RED, curses.COLOR_BLACK)    # Food
            curses.init_pair(3, curses.COLOR_YELLOW, curses.COLOR_BLACK) # Score
            curses.init_pair(4, curses.COLOR_WHITE, curses.COLOR_BLACK)  # Border
    
    def reset_game(self):
        """Reset the game to initial state"""
        # Snake starts in the middle of the screen
        start_y = self.game_height // 2
        start_x = self.game_width // 2
        
        self.snake = deque([(start_y, start_x)])
        self.direction = Direction.RIGHT
        self.score = 0
        self.game_over = False
        
        # Place first food
        self.place_food()
    
    def place_food(self):
        """Place food at a random location not occupied by the snake"""
        while True:
            food_y = random.randint(1, self.game_height - 2)
            food_x = random.randint(1, self.game_width - 2)
            if (food_y, food_x) not in self.snake:
                self.food = (food_y, food_x)
                break
    
    def get_input(self):
        """Handle user input for snake direction"""
        key = self.stdscr.getch()
        
        if key == curses.KEY_UP and self.direction != Direction.DOWN:
            self.direction = Direction.UP
        elif key == curses.KEY_DOWN and self.direction != Direction.UP:
            self.direction = Direction.DOWN
        elif key == curses.KEY_LEFT and self.direction != Direction.RIGHT:
            self.direction = Direction.LEFT
        elif key == curses.KEY_RIGHT and self.direction != Direction.LEFT:
            self.direction = Direction.RIGHT
        elif key == ord('q') or key == ord('Q'):
            return False  # Quit game
        elif key == ord('r') or key == ord('R'):
            if self.game_over:
                self.reset_game()  # Restart game
        
        return True
    
    def move_snake(self):
        """Move the snake in the current direction"""
        if self.game_over:
            return
        
        # Get current head position
        head_y, head_x = self.snake[0]
        
        # Calculate new head position
        dy, dx = self.direction.value
        new_head = (head_y + dy, head_x + dx)
        
        # Check for collisions
        if self.check_collision(new_head):
            self.game_over = True
            return
        
        # Add new head
        self.snake.appendleft(new_head)
        
        # Check if food was eaten
        if new_head == self.food:
            self.score += 10
            self.place_food()
        else:
            # Remove tail if no food was eaten
            self.snake.pop()
    
    def check_collision(self, position):
        """Check if the given position results in a collision"""
        y, x = position
        
        # Check wall collision
        if y <= 0 or y >= self.game_height - 1 or x <= 0 or x >= self.game_width - 1:
            return True
        
        # Check self collision
        if position in self.snake:
            return True
        
        return False
    
    def draw(self):
        """Draw the game state to the screen"""
        self.stdscr.clear()
        
        # Draw border
        for y in range(self.game_height):
            for x in range(self.game_width):
                if y == 0 or y == self.game_height - 1 or x == 0 or x == self.game_width - 1:
                    if curses.has_colors():
                        self.stdscr.addch(y + 1, x + 1, '#', curses.color_pair(4))
                    else:
                        self.stdscr.addch(y + 1, x + 1, '#')
        
        # Draw snake
        for i, (y, x) in enumerate(self.snake):
            if curses.has_colors():
                if i == 0:  # Head
                    self.stdscr.addch(y + 1, x + 1, '@', curses.color_pair(1) | curses.A_BOLD)
                else:  # Body
                    self.stdscr.addch(y + 1, x + 1, '*', curses.color_pair(1))
            else:
                if i == 0:  # Head
                    self.stdscr.addch(y + 1, x + 1, '@')
                else:  # Body
                    self.stdscr.addch(y + 1, x + 1, '*')
        
        # Draw food
        food_y, food_x = self.food
        if curses.has_colors():
            self.stdscr.addch(food_y + 1, food_x + 1, 'O', curses.color_pair(2) | curses.A_BOLD)
        else:
            self.stdscr.addch(food_y + 1, food_x + 1, 'O')
        
        # Draw score
        score_text = f"Score: {self.score}"
        if curses.has_colors():
            self.stdscr.addstr(0, 2, score_text, curses.color_pair(3) | curses.A_BOLD)
        else:
            self.stdscr.addstr(0, 2, score_text)
        
        # Draw controls
        controls_text = "Controls: Arrow Keys to move, Q to quit"
        if len(controls_text) < self.width - 2:
            if curses.has_colors():
                self.stdscr.addstr(0, self.width - len(controls_text) - 2, controls_text, curses.color_pair(4))
            else:
                self.stdscr.addstr(0, self.width - len(controls_text) - 2, controls_text)
        
        # Draw game over message
        if self.game_over:
            game_over_text = "GAME OVER! Press R to restart or Q to quit"
            if len(game_over_text) < self.width - 2:
                y_pos = self.height - 2
                x_pos = (self.width - len(game_over_text)) // 2
                if curses.has_colors():
                    self.stdscr.addstr(y_pos, x_pos, game_over_text, 
                                     curses.color_pair(2) | curses.A_BOLD | curses.A_BLINK)
                else:
                    self.stdscr.addstr(y_pos, x_pos, game_over_text, curses.A_BOLD)
        
        # Draw snake length
        length_text = f"Length: {len(self.snake)}"
        if curses.has_colors():
            self.stdscr.addstr(self.height - 1, 2, length_text, curses.color_pair(3))
        else:
            self.stdscr.addstr(self.height - 1, 2, length_text)
        
        self.stdscr.refresh()
    
    def run(self):
        """Main game loop"""
        try:
            while True:
                # Handle input
                if not self.get_input():
                    break
                
                # Move snake
                self.move_snake()
                
                # Draw everything
                self.draw()
                
        except KeyboardInterrupt:
            pass

def main(stdscr):
    """Main function to initialize and run the game"""
    # Check if terminal is large enough
    height, width = stdscr.getmaxyx()
    if height < 20 or width < 40:
        stdscr.addstr(0, 0, "Terminal too small! Please resize to at least 40x20")
        stdscr.getch()
        return
    
    # Create and run the game
    game = SnakeGame(stdscr)
    
    # Display welcome message
    welcome_text = "Welcome to Terminal Snake!"
    instruction_text = "Press any key to start..."
    
    stdscr.clear()
    if curses.has_colors():
        curses.start_color()
        curses.init_pair(1, curses.COLOR_GREEN, curses.COLOR_BLACK)
        stdscr.addstr(height // 2 - 1, (width - len(welcome_text)) // 2, 
                     welcome_text, curses.color_pair(1) | curses.A_BOLD)
        stdscr.addstr(height // 2 + 1, (width - len(instruction_text)) // 2, 
                     instruction_text)
    else:
        stdscr.addstr(height // 2 - 1, (width - len(welcome_text)) // 2, welcome_text)
        stdscr.addstr(height // 2 + 1, (width - len(instruction_text)) // 2, instruction_text)
    
    stdscr.refresh()
    stdscr.getch()
    
    # Start the game
    game.run()

if __name__ == "__main__":
    # Initialize curses and run the game
    curses.wrapper(main)
