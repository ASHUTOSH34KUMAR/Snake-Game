import pygame
import random
import heapq
from collections import deque

GRID_SIZE = 15
CELL_SIZE = 30
FPS = 60
DELAY = 60

pygame.init()
screen = pygame.display.set_mode((GRID_SIZE * CELL_SIZE, GRID_SIZE * CELL_SIZE))
clock = pygame.time.Clock()

class Snake:
    def __init__(self):
        self.length = 1
        self.positions = [((GRID_SIZE // 2), (GRID_SIZE // 2))]
        self.direction = random.choice(["up", "down", "left", "right"])

    def draw(self, surface):
        for p in self.positions:
            pygame.draw.rect(surface, (0, 255, 0), (p[0] * CELL_SIZE, p[1] * CELL_SIZE, CELL_SIZE, CELL_SIZE))

    def move(self, food):
        head_x, head_y = self.positions[0]
        food_x, food_y = food.x // CELL_SIZE, food.y // CELL_SIZE

        path = self.find_path_to_food(food)
        if path:
            self.update_direction_based_on_path(path, head_x, head_y)

        x, y = self.positions[0]
        new_position = self.get_next_position((x, y), self.direction)

        if not self.is_valid_move(new_position):
            new_position = self.choose_alternate_direction((x, y))

        if not self.is_valid_move(new_position):
            self.game_over()

        self.positions.insert(0, new_position)

        if self.is_food_eaten(food_x, food_y):
            self.length += 1
            self.relocate_food(food)
        else:
            self.keep_snake_length()

    def update_direction_based_on_path(self, path, head_x, head_y):
        next_position = path[0]
        x, y = next_position
        if x < head_x:
            self.direction = "left"
        elif x > head_x:
            self.direction = "right"
        elif y < head_y:
            self.direction = "up"
        elif y > head_y:
            self.direction = "down"

    def is_valid_move(self, position):
        return (0 <= position[0] < GRID_SIZE and 
                0 <= position[1] < GRID_SIZE and 
                position not in self.positions[1:])

    def choose_alternate_direction(self, current_pos):
        for direction in ["up", "down", "left", "right"]:
            if direction != self.direction:
                next_position = self.get_next_position(current_pos, direction)
                if self.is_valid_move(next_position):
                    self.direction = direction
                    return next_position
        return current_pos  # Return the current position if no valid move is found

    def game_over(self):
        print("Snake length:", self.length)
        pygame.quit()
        quit()

    def is_food_eaten(self, food_x, food_y):
        return self.positions[0][0] == food_x and self.positions[0][1] == food_y

    def relocate_food(self, food):
        food.x = random.randint(0, GRID_SIZE - 1) * CELL_SIZE
        food.y = random.randint(0, GRID_SIZE - 1) * CELL_SIZE

    def keep_snake_length(self):
        if len(self.positions) > self.length:
            self.positions.pop()

    def find_path_to_food(self, food):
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

                if not self.is_valid_move(next_node) or next_node in visited:
                    continue

                new_path = path + [next_node]
                new_cost = len(new_path) + heuristic(next_node, goal)
                heapq.heappush(heap, (new_cost, next_node, new_path))

        return None

    def get_next_position(self, current, direction):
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
    return abs(a[0] - b[0]) + abs(a[1] - b[1])

def draw_grid(surface):
    for i in range(0, GRID_SIZE):
        for j in range(0, GRID_SIZE):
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