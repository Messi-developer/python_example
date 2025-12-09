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
            # print(pygame.mouse.get_pos())
            pass
        
        if event.type == pygame.MOUSEBUTTONDOWN:
            # print('mouseMotionDown')
            if event.button == 1:
                print('왼쪽클릭')
            elif event.button == 2:
                print('휠클릭')
            elif event.button == 3:
                print('오른쪽클릭')
            elif event.button == 4:
                print('휠올리기')
            elif event.button == 5:
                print('휠내리기')

        if event.type == pygame.MOUSEBUTTONUP:
            # print('mouseMotionUp')
            pass

pygame.quit()