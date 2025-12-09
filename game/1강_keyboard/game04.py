import pygame

pygame.init()

background = pygame.display.set_mode((480, 360))
pygame.display.set_caption("SONOL")

fps = pygame.time.Clock() # 1초동안 게임의 반응 속도 조절

x_pos = background.get_size()[0]//2 # 480 / 2
y_pos = background.get_size()[1]//2 # 360 / 2

to_x = 0
to_y = 0

play = True
while play:
    deltaTime = fps.tick(60) # 게임의 반응 속도 설정

    for event in pygame.event.get():
        if event.type == pygame.QUIT: # 창 닫기 버튼
            play = False

        if event.type == pygame.KEYDOWN: # 키보드 누름
            if event.key == pygame.K_UP:
                to_y = -1
            elif event.key == pygame.K_DOWN:
                to_y = 1
            elif event.key == pygame.K_RIGHT:
                to_x = 1
            elif event.key == pygame.K_LEFT:
                to_x = -1

        if event.type == pygame.KEYUP: # 키보드 땜
            match event.key:
                case pygame.K_UP | pygame.K_DOWN:
                    to_y = 0
                case pygame.K_RIGHT | pygame.K_LEFT:
                    to_x = 0

    y_pos += to_y * deltaTime
    x_pos += to_x * deltaTime

    background.fill((0, 0, 0)) # Background Color
    pygame.draw.circle(background, (255, 255, 255), (x_pos, y_pos), 10)
    pygame.display.update()

pygame.quit()