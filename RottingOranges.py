import pygame
from pygame.locals import *
from collections import deque

pygame.init()
screen = pygame.display.set_mode((800,600))
pygame.display.set_caption("Rotting Oranges")

fresh_orange = pygame.image.load('./images/fresh_orange.png').convert_alpha()
empty_cell = pygame.image.load('./images/empty_cell.png').convert_alpha()
rotten_orange = pygame.image.load('./images/rotten_orange.png').convert_alpha()

grid = [[2,1,1],[1,1,0],[0,1,1]]

rows = len(grid)
cols = len(grid[0])

brick_rect = empty_cell.get_rect()
brick_w, brick_h = brick_rect[2], brick_rect[3]
brick_gap = 1
bricks = [[0 for _ in range(cols)] for _ in range(rows)]
side_gap = (screen.get_width() - (brick_w + brick_gap) * cols + brick_gap) // 2

for y in range(rows):
    for x in range(cols):
        pos_x = x * (brick_w + brick_gap) + side_gap
        pos_y = y * (brick_h + brick_gap)
        bricks[y][x] = (pos_x, pos_y)

text_colour = (255, 255, 255)
text_font = pygame.font.SysFont('Arial', 26)

queue = deque()
fresh = 0

for r in range(rows):
    for c in range(cols):
        if grid[r][c] == 2:
            queue.append((r, c))
        elif grid[r][c] == 1:
            fresh += 1

directions = [(1,0), (-1,0), (0,1), (0,-1)]
minutes = 0
time_since_last_rot = 0

clock = pygame.time.Clock()
game_over = False

while not game_over:
    dt = clock.tick(60)
    time_since_last_rot += dt

    if time_since_last_rot >= 1000 and queue:
        time_since_last_rot = 0
        rot_happened = False  

        for _ in range(len(queue)):
            r, c = queue.popleft()
            for dr, dc in directions:
                nr, nc = r + dr, c + dc
                if 0 <= nr < rows and 0 <= nc < cols and grid[nr][nc] == 1:
                    grid[nr][nc] = 2
                    fresh -= 1
                    queue.append((nr, nc))
                    rot_happened = True

        if rot_happened:
            minutes += 1

    for event in pygame.event.get():
        if event.type == pygame.QUIT:
            game_over = True

    screen.fill((0,0,0))

    for y in range(rows):
        for x in range(cols):
            cell = grid[y][x]
            if cell == 1:
                img = fresh_orange
            elif cell == 2:
                img = rotten_orange
            else:
                img = empty_cell
            screen.blit(img, bricks[y][x])

    text_surface = text_font.render(f"Minute: {minutes}", True, text_colour)
    screen.blit(text_surface, (20, 20))

    pygame.display.update()

pygame.quit()

