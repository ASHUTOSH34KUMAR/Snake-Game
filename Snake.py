import pygame
import random
import heapq
from collections import deque

GRID_SIZE = 15
CELL_SIZE = 30
FPS = 60
DELAY = 60

# Initialize Pygame
pygame.init()

# Set up the game window
screen = pygame.display.set_mode((GRID_SIZE * CELL_SIZE, GRID_SIZE * CELL_SIZE))
clock = pygame.time.Clock()

class Snake:
    def __init__(self):
        self.length = 1
        self.positions = [(GRID_SIZE // 2, GRID_SIZE // 2)]
        self.direction = random.choice(["up", "down", "left", "right"])

    def draw(self, surface):
        """Draw the snake on the game surface."""
        for p in self.positions:
            pygame.draw.rect(surface, (0, 255, 0), (p[0] * CELL_SIZE, p[1] * CELL_SIZE, CELL_SIZE, CELL_SIZE))

    def move(self, food):
        """Move the snake towards the food using A* pathfinding."""
        head_x, head_y = self.positions[0]
        food_x, food_y = food.x // CELL_SIZE, food.y // CELL_SIZE

        path = self.find_path_to_food(food)
        if path:
            next_position = path[0]
            self.update_direction(head_x, head_y, next_position)

        x, y = self.positions[0]
        new = self.get_next_position((x, y), self.direction)

        if not self.is_valid_position(new):
            self.change_direction_if_possible((x, y))

        if not self.is_valid_position(new):
            print("Snake length:", self.length)
            pygame.quit()
            quit()

        self.positions.insert(0, new)

        if self.positions[0] == (food_x, food_y):
            self.length += 1
            self.move_food(food)
        else:
            if len(self.positions) > self.length:
                self.positions.pop()

    def update_direction(self, head_x, head_y, next_position):
        """Update the snake's direction based on the next position."""
        x, y = next_position
        if x < head_x:
            self.direction = "left"
        elif x > head_x:
            self.direction = "right"
        elif y < head_y:
            self.direction = "up"
        elif y > head_y:
            self.direction = "down"

    def is_valid_position(self, position):
        """Check if the position is valid on the grid."""
        return 0 <= position[0] < GRID_SIZE and 0 <= position[1] < GRID_SIZE and position not in self.positions[1:]

    def change_direction_if_possible(self, current_position):
        """Attempt to change direction to avoid collision."""
        directions = ["up", "down", "left", "right"]
        directions.remove(self.direction)
        for direction in directions:
            next_position = self.get_next_position(current_position, direction)
            if self.is_valid_position(next_position):
                self.direction = direction
                break

    def move_food(self, food):
        """Relocate food to a random position on the grid."""
        food.x = random.randint(0, GRID_SIZE - 1) * CELL_SIZE
        food.y = random.randint(0, GRID_SIZE - 1) * CELL_SIZE

    def find_path_to_food(self, food):
        """Implement A* algorithm to find the path to food."""
        start = self.positions[0]
        goal = (food.x // CELL_SIZE, food.y // CELL_SIZE)
        visited = set()
        heap = [(0, start, [])]

        while heap:
            current_cost, current, path = heapq.heappop(heap)

            if current == goal:
                return path

            if current in visited:
                continue

            visited.add(current)

            for next_direction in ["up", "down", "left", "right"]:
                next_node = self.get_next_position(current, next_direction)
                if self.is_valid_position(next_node):
                    new_path = path + [next_node]
                    new_cost = len(new_path) + heuristic(next_node, goal)
                    heapq.heappush(heap, (new_cost, next_node, new_path))

        return None

    def get_next_position(self, current, direction):
        """Calculate the next position based on the current position and direction."""
        x, y = current
        if direction == "up":
            return x, y - 1
        elif direction == "down":
            return x, y + 1
        elif direction == "left":
            return x - 1, y
        elif direction == "right":
            return x + 1, y

def heuristic(a, b):
    """Heuristic function for A* algorithm."""
    return abs(a[0] - b[0]) + abs(a[1] - b[1])

def draw_grid(surface):
    """Draw the grid on the game surface."""
    for i in range(GRID_SIZE):
        for j in range(GRID_SIZE):
            pygame.draw.rect(surface, (255, 255, 255), (i * CELL_SIZE, j * CELL_SIZE, CELL_SIZE, CELL_SIZE), 1)

snake = Snake()
food = pygame.Rect(random.randint(0, GRID_SIZE - 1) * CELL_SIZE, random.randint(0, GRID_SIZE - 1) * CELL_SIZE, CELL_SIZE, CELL_SIZE)

running = True
while running:
    for event in pygame.event.get():
        if event.type == pygame.QUIT:
            running = False

    screen.fill((0, 0, 0))
    draw_grid(screen)
    snake.draw(screen)
    pygame.draw.rect(screen, (255, 0, 0), food)
    snake.move(food)
    pygame.display.flip()
    pygame.time.delay(DELAY)
    clock.tick(FPS)

pygame.quit()