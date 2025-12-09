import pygame

pygame.init()

background = pygame.display.set_mode((1300, 780))
pygame.display.set_caption("SONOL")

fps = pygame.time.Clock()
x_pos = background.get_size()[0]//2
y_pos = background.get_size()[1]//2

to_x = 0
to_y = 0

image_bg = pygame.image.load('/data/python/game/images/background.jpg')
image_pokemon_01 = pygame.image.load('/data/python/game/images/pokemon_02.png')

size_bg_width = image_bg.get_size()[0] # 배경 가로
size_bg_height = image_bg.get_size()[1] # 배경 세로

size_pokemon01_width = image_pokemon_01.get_rect().size[0] # 가로
size_pokemon01_height = image_pokemon_01.get_rect().size[1] # 세로

x_post_pokemon01 = size_bg_width / 2 - size_pokemon01_width / 2 # 포켓몬 가로 중앙
y_post_pokemon01 = size_bg_height - size_pokemon01_height # 포켓몬 세로 중앙

play = True
while play:
    deltaTime = fps.tick(60)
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

    y_post_pokemon01 += to_y * deltaTime
    x_post_pokemon01 += to_x * deltaTime

    background.blit(image_bg, (0, 0))
    background.blit(image_pokemon_01, (x_post_pokemon01, y_post_pokemon01))
    pygame.display.update()

pygame.quit()