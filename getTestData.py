import pygame
from data import Data
def getTestData():
    screen = pygame.display.set_mode((512, 512))
    running = True
    brush = 30
    clock = pygame.time.Clock()
    mouseDown = False
    while running:
        for event in pygame.event.get():
            if event.type == pygame.QUIT:
                running = False
            elif event.type == pygame.MOUSEBUTTONDOWN:
                mouseDown = True
            elif event.type == pygame.MOUSEBUTTONUP:
                mouseDown = False
            elif event.type == pygame.KEYDOWN:
                if event.key == pygame.K_SPACE:
                    return Data(screen, 0)
        if mouseDown: pygame.draw.circle(screen, (255, 255, 255), pygame.mouse.get_pos(), brush)
        pygame.display.update()
        clock.tick(45)
    return None
