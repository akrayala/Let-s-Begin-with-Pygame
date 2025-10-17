import pygame
pygame.init()
screen = pygame.display.set_mode((600,500))
pygame.display.set_caption("Adding Image and Brackground Image")
Done = False
while not Done:
    for event in pygame.event.get():
        if event.type == pygame.QUIT:
            done = True
            pygame.quit()
    pygame.display.flip()