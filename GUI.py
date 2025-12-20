import pygame
import sys


class Template:
    def __init__(self):

    def draw(self):

    def update(self):

class BasicTemplate(Template):
    # Constants
    SCREEN_WIDTH = 500
    SCREEN_HEIGHT = 750  # Tall screen for mobile feel
    GRID_SIZE = 8
    CELL_SIZE = 50
    MARGIN = 5           # Space between blocks
    FPS = 60

    # Colors (Vibrant "Block Blast" palette)
    BG_COLOR = (18, 18, 18)      # Dark background
    GRID_EMPTY = (35, 35, 35)    # Empty cell color
    COLORS = [
        (255, 50, 50),   # 1: Red
        (50, 255, 50),   # 2: Green
        (50, 100, 255),  # 3: Blue
        (255, 200, 0),   # 4: Yellow
        (200, 50, 255)   # 5: Purple
    ]

    def __init__(self):
        super().__init__()
        self.game_grid = [[0 for _ in range(self.GRID_SIZE)] for _ in range(self.GRID_SIZE)]
        self.start_x = 0
        self.start_y = 0

    def draw(self):
        '''Draws the 8x8 main game board.'''
        for row in range(self.GRID_SIZE):
            for col in range(self.GRID_SIZE):
                cell_value = grid[row][col]
                if cell_value == 0: 
                    # decoding grid[row][col]
                    color = COLOR[cell_value - 1]
                else:
                    # 0 is empty
                    color = GRID_EMPTY
                
                '''Creating the rectangle'''
                rect = pygame.Rect(
                    self.start_x + col * (self.CELL_SIZE + self.MARGIN),
                    self.start_y + row * (self.CELL_SIZE + self.MARGIN),
                    self.CELL_SIZE, self.CELL_SIZE
                )
                # Draw block with slight rounding
                pygame.draw.rect(screen, color, rect, border_radius=4)

    def update(): 
        '''Draws the three pieces at the bottom of the screen'''
        


def update(screen, pieces, start_y):
    """Draws the three pieces at the bottom of the screen."""
    dock_width = SCREEN_WIDTH // 3
    for i, piece in enumerate(pieces):
        # Center each piece in its third of the screen
        center_x = (i * dock_width) + (dock_width // 2)
        
        # Calculate piece drawing (smaller scale for the dock)
        mini_size = 25 
        for row_idx, row in enumerate(piece):
            for col_idx, val in enumerate(row):
                if val:
                    # Offset to center the piece shape within its dock slot
                    p_x = center_x + (col_idx - len(row)/2) * (mini_size + 2)
                    p_y = start_y + (row_idx) * (mini_size + 2)
                    
                    pygame.draw.rect(screen, COLORS[i % len(COLORS)], 
                                     (p_x, p_y, mini_size, mini_size), border_radius=3)

def main():
    pygame.init()
    screen = pygame.display.set_mode((SCREEN_WIDTH, SCREEN_HEIGHT))
    pygame.display.set_caption("Blocky Display")
    clock = pygame.time.Clock()

    # Initialize empty 8x8 grid (0 = empty)
    # Let's pre-fill a few for the "display" look
    game_grid = [[0 for _ in range(GRID_SIZE)] for _ in range(GRID_SIZE)]
    game_grid[3][3], game_grid[3][4] = 1, 1 # Just some sample blocks

    # Sample shapes (1 = block, 0 = empty space)
    available_pieces = [
        [[1, 1], [1, 1]],         # 2x2 Square
        [[1, 1, 1, 1]],            # 4x1 Line
        [[1, 0], [1, 0], [1, 1]]   # L-Shape
    ]

    while True:
        for event in pygame.event.get():
            if event.type == pygame.QUIT:
                pygame.quit()
                sys.exit()

        screen.fill(BG_COLOR)

        # 1. Draw Grid (Centered horizontally)
        grid_width = (CELL_SIZE + MARGIN) * GRID_SIZE
        grid_start_x = (SCREEN_WIDTH - grid_width) // 2
        draw_grid(screen, game_grid, grid_start_x, 100)

        # 2. Draw Dock area
        draw_dock(screen, available_pieces, 550)

        pygame.display.flip()
        clock.tick(FPS)

if __name__ == "__main__":
    main()