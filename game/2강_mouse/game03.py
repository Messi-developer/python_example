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

        if event.type == pygame.MOUSEMOTION:
            x_pos, y_pos = pygame.mouse.get_pos()
            pygame.draw.circle(background, (255, 255, 255), (x_pos, y_pos), 10)
        
        if event.type == pygame.MOUSEBUTTONDOWN:
            if event.button == 1:
                background.fill((0, 0, 0))

        if event.type == pygame.MOUSEBUTTONUP:
            # print('mouseMotionUp')
            pass

        pygame.display.update()

pygame.quit()