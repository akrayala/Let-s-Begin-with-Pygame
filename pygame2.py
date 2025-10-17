import pygame
pygame.init()
screenwidth,screenHeight= 500,500
screen = pygame.display.set_mode((screenwidth,screenHeight))
backgroundimage = pygame.transform.scale(pygame.image.load("Background.jpg").convert(),(screenwidth,screenHeight))
Penguinimage = pygame.transform.scale(pygame.image.load("Penguin.png").convert_alpha(),(200,200))
Penguinrecatngle = Penguinimage.get_rect(center=(screenwidth //2,screenHeight //2-30))
text = pygame.font.Font(None,50).render("Hello Chetan",True,pygame.Color("Black"))
textrectangle = text.get_rect(center = (screenwidth //2,screenHeight //2 + 110))

def gameloop():
    clock = pygame.time.Clock()
    running = True
    while running:
        for event in pygame.event.get():
            if event.type == pygame.QUIT:
                running = False
        screen.blit(backgroundimage,(0,0))
        screen.blit(Penguinimage,Penguinrecatngle)
        screen.blit(text,textrectangle)
        pygame.display.flip()
        clock.tick(30)
    pygame.quit()

if __name__=="__main__":
    gameloop()