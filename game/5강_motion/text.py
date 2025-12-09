import pygame

pygame.init()

background = pygame.display.set_mode((1300, 780))
pygame.display.set_caption("SONOL")

image_bg = pygame.image.load('/data/python/game/images/background.jpg')

font = pygame.font.SysFont(None, 40)
point = 10

play = True
while play:
    for event in pygame.event.get():
        if event.type == pygame.QUIT: # 창 닫기 버튼
            play = False

    text = font.render(str(point), True, (255, 255, 255))

    background.blit(image_bg, (0, 0))
    background.blit(text, (100, 100))
    pygame.display.update()

pygame.quit()