import pygame

pygame.init()

background = pygame.display.set_mode((480, 360))
pygame.display.set_caption("SONOL")

play = True
while play:
    for event in pygame.event.get():
        if event.type == pygame.QUIT: # 창 닫기 버튼
            play = False

    background.fill((255, 255, 255))

    # + 그리기
    # pygame.draw.line(background, (0, 0, 0), (240, 0), (240, 360))
    # pygame.draw.line(background, (0, 0, 0), (0, 180), (480, 180))

    # x 그리기
    # pygame.draw.line(background, (0, 0, 0), (0, 0), (480, 360), 5)
    # pygame.draw.line(background, (0, 0, 0), (0, 360), (480, 0), 5)

    # 바둑판 그리기
    for i in range(0, 480, 30):
        pygame.draw.line(background, (0, 0, 0), (i, 0), (i, 360))
    for i in range(0, 360, 30):
        pygame.draw.line(background, (0, 0, 0), (0, i), (480, i))
    
    pygame.display.update()

pygame.quit()