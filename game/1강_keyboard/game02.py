import pygame

pygame.init()

background = pygame.display.set_mode((480, 360))
pygame.display.set_caption("SONOL")

play = True
while play:
    for event in pygame.event.get():
        if event.type == pygame.QUIT: # 창 닫기 버튼
            play = False

        if event.type == pygame.KEYDOWN:
            if event.key == pygame.K_UP:
                print("UP")

            if event.key == pygame.K_DOWN:
                print("DOWN")

            if event.key == pygame.K_RIGHT:
                print("RIGHT")

            if event.key == pygame.K_LEFT:
                print("LEFT")

pygame.quit()