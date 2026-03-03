import pygame


pygame.init()

WIDTH, HEIGHT = 800, 600
screen = pygame.display.set_mode((WIDTH, HEIGHT))
pygame.display.set_caption("Rectangle Movement Game")

WHITE = (255, 255, 255)
BLUE = (0, 0, 255)



p_rect = pygame.Rect(100, 100, 60, 60)
s_rect = pygame.Rect(400, 250, 100, 100) 
speed = 5
clock = pygame.time.Clock()

running = True
while running:
    clock.tick(60)  

    for event in pygame.event.get():
        if event.type == pygame.QUIT:
            running = False


    keys = pygame.key.get_pressed()

    if keys[pygame.K_LEFT]:
        p_rect.x -= speed
    if keys[pygame.K_RIGHT]:
        p_rect.x += speed
    if keys[pygame.K_UP]:
        p_rect.y -= speed
    if keys[pygame.K_DOWN]:
        p_rect.y += speed

 

    screen.fill(WHITE)
    pygame.draw.rect(screen, BLUE, p_rect)
    pygame.draw.rect(screen, BLUE, s_rect)

    pygame.display.flip()

pygame.quit()