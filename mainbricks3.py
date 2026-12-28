import pygame
from bricks3 import Bricks

pygame.init()


WIDTH = 800
HEIGHT = 600

screen = pygame.display.set_mode((WIDTH, HEIGHT))
pygame.display.set_caption("Brick Smash")


running = True
clock = pygame.time.Clock()



bricks_group = pygame.sprite.Group()

num_rows = 7
num_cols = 7


start_x = 80
start_y = 20


spacing_x = 100
spacing_y = 30


for row in range(num_rows):
    for col in range(num_cols):

        x = start_x + col * spacing_x
        y = start_y + row * spacing_y

        brick = Bricks(x, y)

        bricks_group.add(brick)

while running:

    for event in pygame.event.get():
        if event.type == pygame.QUIT:
            running = False


    screen.fill((0, 0, 0))

    bricks_group.update()

    bricks_group.draw(screen)

    for row in range(num_rows):
        for col in range(num_cols):
            x = start_x + col * spacing_x
            y = start_y + row * spacing_y

            brick = Bricks(x, y)
            bricks_group.add(brick)

    for row in range(num_rows):
        for col in range(num_cols):

            x = start_x + col * spacing_x
            y = start_y + row * spacing_y

            brick = Bricks(x, y)

            bricks_group.add(brick)

    pygame.display.update()

    clock.tick(60)

pygame.quit()