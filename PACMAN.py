import pygame
import sys
import math

# Initialize Pygame
pygame.init()

# Constants
FPS= 120
WINDOW_WIDTH = 800
WINDOW_HEIGHT = 800
CELL_SIZE = 20
MAZE_WIDTH = 28  # Standard Pac-Man maze width
MAZE_HEIGHT = 31  # Standard Pac-Man maze height

# Colors
BLACK = (0, 0, 0)
WHITE = (255, 255, 255)
YELLOW = (255, 255, 0)
BLUE = (0, 0, 255)
RED = (255, 0, 0)
PINK = (255, 192, 203)
CYAN = (0, 255, 255)
ORANGE = (255, 165, 0)
DARK_BLUE = (30, 30, 255)
WALL_COLOR = (33, 33, 255)
DOT_COLOR = (255, 255, 255)
PELLET_COLOR = (255, 200, 100)

# Create window
screen = pygame.display.set_mode((WINDOW_WIDTH, WINDOW_HEIGHT))
pygame.display.set_caption("Pac-Man Static Map")
clock = pygame.time.Clock()

# Parse the number sequence from your file
number_sequence = [100, 100, 100, 10, 10, 1, 1, 0.5, 0.5]  # abbreviated example


# In reality, your sequence continues with many numbers

# Generate a simple static maze layout using numbers > 50 as walls
# Numbers <= 50 as paths, numbers <= 2 as dots, numbers == 1 as power pellets
def generate_maze_from_sequence(sequence, width, height):
    maze = []
    idx = 0
    for row in range(height):
        maze_row = []
        for col in range(width):
            if idx < len(sequence):
                val = sequence[idx]
                if val > 50:
                    maze_row.append('#')  # Wall
                elif val <= 2:
                    maze_row.append('.')  # Dot
                elif val == 1:
                    maze_row.append('o')  # Power pellet
                else:
                    maze_row.append(' ')  # Empty path
            else:
                maze_row.append('#')  # Default wall
            idx += 1
        maze.append(maze_row)
    return maze


# Create a larger sample sequence
sample_sequence = []
for i in range(1, 149):
    sample_sequence.append(i)
    sample_sequence.append(i)

# Generate maze
maze = generate_maze_from_sequence(sample_sequence, MAZE_WIDTH, MAZE_HEIGHT)

# Manually define a classic Pac-Man maze layout for better visual
classic_maze = [
    "############################",
    "#............##............#",
    "#.####.#####.##.#####.####.#",
    "#o####.#####.##.#####.####o#",
    "#.####.#####.##.#####.####.#",
    "#..........................#",
    "#.####.##.########.##.####.#",
    "#.####.##.########.##.####.#",
    "#......##....##....##......#",
    "######.##### ## #####.######",
    "     #.##### ## #####.#     ",
    "     #.##          ##.#     ",
    "     #.## ###--### ##.#     ",
    "######.## #      # ##.######",
    "      .   #      #   .      ",
    "######.## #      # ##.######",
    "     #.## ######## ##.#     ",
    "     #.##          ##.#     ",
    "     #.## ######## ##.#     ",
    "######.## ######## ##.######",
    "#............##............#",
    "#.####.#####.##.#####.####.#",
    "#.####.#####.##.#####.####.#",
    "#o.....##........##.....o#",
    "#.######.##.########.##.####",
    "#.######.##.########.##.####",
    "#..........................#",
    "############################"
]


# Convert classic maze to grid
def create_maze_grid(maze_strings):
    grid = []
    for row in maze_strings:
        grid_row = []
        for char in row:
            if char == '#':
                grid_row.append('#')
            elif char == '.':
                grid_row.append('.')
            elif char == 'o':
                grid_row.append('o')
            else:
                grid_row.append(' ')
        grid.append(grid_row)
    return grid


maze_grid = create_maze_grid(classic_maze)


# Draw functions
def draw_maze(screen, maze_grid, cell_size, offset_x, offset_y):
    for row in range(len(maze_grid)):
        for col in range(len(maze_grid[row])):
            x = offset_x + col * cell_size
            y = offset_y + row * cell_size
            if maze_grid[row][col] == '#':
                pygame.draw.rect(screen, WALL_COLOR, (x, y, cell_size, cell_size))
                pygame.draw.rect(screen, BLUE, (x, y, cell_size, cell_size), 1)
            elif maze_grid[row][col] == '.':
                center = (x + cell_size // 2, y + cell_size // 2)
                pygame.draw.circle(screen, DOT_COLOR, center, cell_size // 6)
            elif maze_grid[row][col] == 'o':
                center = (x + cell_size // 2, y + cell_size // 2)
                pygame.draw.circle(screen, PELLET_COLOR, center, cell_size // 3)
                pygame.draw.circle(screen, DOT_COLOR, center, cell_size // 6, 1)


def draw_pacman(screen, x, y, size, mouth_open=True):
    center = (x, y)
    radius = size // 2
    if mouth_open:
        start_angle = math.radians(45)
        end_angle = math.radians(315)
    else:
        start_angle = math.radians(0)
        end_angle = math.radians(360)

    pygame.draw.circle(screen, YELLOW, center, radius)
    # Draw mouth triangle
    if mouth_open:
        points = [
            center,
            (x + radius * math.cos(math.radians(45)), y + radius * math.sin(math.radians(45))),
            (x + radius * math.cos(math.radians(315)), y + radius * math.sin(math.radians(315)))
        ]
        pygame.draw.polygon(screen, BLACK, points)

    # Eye
    eye_radius = radius // 4
    eye_x = x + radius // 2
    eye_y = y - radius // 3
    pygame.draw.circle(screen, BLACK, (eye_x, eye_y), eye_radius)


def draw_ghost(screen, x, y, size, color):
    rect = pygame.Rect(x - size // 2, y - size // 2, size, size)
    pygame.draw.ellipse(screen, color, rect)
    # Eyes
    eye_size = size // 5
    pygame.draw.circle(screen, WHITE, (x - size // 4, y - size // 6), eye_size)
    pygame.draw.circle(screen, WHITE, (x + size // 4, y - size // 6), eye_size)
    pygame.draw.circle(screen, BLACK, (x - size // 4, y - size // 6), eye_size // 2)
    pygame.draw.circle(screen, BLACK, (x + size // 4, y - size // 6), eye_size // 2)
    # Bottom jagged edge
    for i in range(4):
        point_x = x - size // 2 + (i * size // 3)
        point_y = y + size // 2
        pygame.draw.rect(screen, color, (point_x, point_y, size // 6, size // 6))


# Main function
def main():
    cell_size = 20
    maze_height = len(maze_grid)
    maze_width = len(maze_grid[0])
    maze_pixel_width = maze_width * cell_size
    maze_pixel_height = maze_height * cell_size

    offset_x = (WINDOW_WIDTH - maze_pixel_width) // 2
    offset_y = (WINDOW_HEIGHT - maze_pixel_height) // 2

    # Pac-Man position (center of starting area)
    pacman_x = offset_x + 14 * cell_size + cell_size // 2
    pacman_y = offset_y + 23 * cell_size + cell_size // 2

    # Ghost positions
    ghosts = [
        {"x": offset_x + 13 * cell_size + cell_size // 2, "y": offset_y + 14 * cell_size + cell_size // 2,
         "color": RED},
        {"x": offset_x + 14 * cell_size + cell_size // 2, "y": offset_y + 14 * cell_size + cell_size // 2,
         "color": PINK},
        {"x": offset_x + 12 * cell_size + cell_size // 2, "y": offset_y + 14 * cell_size + cell_size // 2,
         "color": CYAN},
        {"x": offset_x + 15 * cell_size + cell_size // 2, "y": offset_y + 14 * cell_size + cell_size // 2,
         "color": ORANGE}
    ]

    running = True
    mouth_open = True
    frame = 0

    while running:
        for event in pygame.event.get():
            if event.type == pygame.QUIT:
                running = False

        screen.fill(BLACK)

        # Draw maze
        draw_maze(screen, maze_grid, cell_size, offset_x, offset_y)

        # Draw dots and pellets already in draw_maze

        # Draw ghosts
        for ghost in ghosts:
            draw_ghost(screen, ghost["x"], ghost["y"], cell_size, ghost["color"])

        # Animate Pac-Man mouth (just for visual interest)
        frame += 1
        if frame % 15 == 0:
            mouth_open = not mouth_open

        draw_pacman(screen, pacman_x, pacman_y, cell_size, mouth_open)

        # Title text
        font = pygame.font.Font(None, 36)
        title = font.render("PAC-MAN STATIC MAP", True, YELLOW)
        screen.blit(title, (WINDOW_WIDTH // 2 - title.get_width() // 2, 10))

        subtitle = font.render("PACMAN", True, WHITE)
        screen.blit(subtitle, (WINDOW_WIDTH // 2 - subtitle.get_width() // 2, 50))

        pygame.display.flip()
        clock.tick(FPS)

    pygame.quit()
    sys.exit()


if __name__ == "__main__":
    main()