import pygame

pygame.init()

background = pygame.display.set_mode((480, 360))
pygame.display.set_caption("SONOL")

x_pos = background.get_size()[0]//2
y_pos = background.get_size()[1]//2

play = True
while play:
    for event in pygame.event.get():
        if event.type == pygame.QUIT: # 창 닫기 버튼
            play = False

    background.fill((255, 255, 255))

    # 원그리기
    # pygame.draw.circle(background, (255, 0, 0), (x_pos, y_pos), 50)

    # 사각형
    # pygame.draw.rect(background, (0, 0, 0), (x_pos - 50, y_pos - 50, 100, 100))

    # 타원
    # pygame.draw.ellipse(background, (0, 0, 0), (x_pos - 50, y_pos - 50, 100, 50))

    # 다각형
    # pygame.draw.polygon(background, (0, 0, 0), [(x_pos, y_pos), (x_pos + 50, y_pos + 50), (x_pos - 50, y_pos + 50)]) # 삼각형
    pygame.draw.polygon(background, (0, 0, 0), [(146, 0), (291, 106), (236, 277), (56, 277), (1, 106)]) # 오각형

    # 중심 선그리기 ( + )
    pygame.draw.line(background, (0, 0, 0), (x_pos, 0), (x_pos, y_pos * 2))
    pygame.draw.line(background, (0, 0, 0), (0, y_pos), (x_pos * 2, y_pos))

    pygame.display.update()

pygame.quit()