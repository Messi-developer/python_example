import pygame

pygame.init()

background = pygame.display.set_mode((480, 360))
pygame.display.set_caption("SONOL")

play = True
while play:
    for event in pygame.event.get():
        if event.type == pygame.QUIT: # 창 닫기 버튼
            play = False

        if event.type == pygame.MOUSEMOTION:
            print('mouseMotion')
        
        if event.type == pygame.MOUSEBUTTONDOWN:
            print('mouseMotionDown')

        if event.type == pygame.MOUSEBUTTONUP:
            print('mouseMotionUp')

pygame.quit()