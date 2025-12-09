import pygame

pygame.init()

background = pygame.display.set_mode((1300, 780))
pygame.display.set_caption("SONOL")

x_pos = background.get_size()[0]//2
y_pos = background.get_size()[1]//2

image_bg = pygame.image.load('/data/python/game/images/background.jpg')
image_pokemon_01 = pygame.image.load('/data/python/game/images/logo.svg')

size_bg_width = image_bg.get_size()[0] # 배경 가로
size_bg_height = image_bg.get_size()[1] # 배경 세로

size_pokemon01_width = image_pokemon_01.get_rect().size[0] # 가로
size_pokemon01_height = image_pokemon_01.get_rect().size[1] # 세로

x_post_pokemon01 = size_bg_width / 2 - size_pokemon01_width / 2 # 포켓몬 가로 중앙
y_post_pokemon01 = 0

x_speed = 1
y_speed = 1

play = True
while play:
    for event in pygame.event.get():
        if event.type == pygame.QUIT: # 창 닫기 버튼
            play = False

    x_post_pokemon01 += x_speed
    y_post_pokemon01 += y_speed

    if x_post_pokemon01 <= 0:
        x_speed = - x_speed
        x_post_pokemon01 = 0
    elif x_post_pokemon01 >= size_bg_width - size_pokemon01_width:
        x_speed = - x_speed
        x_post_pokemon01 = size_bg_width - size_pokemon01_width

    if y_post_pokemon01 <= 0:
        y_speed = - y_speed
        y_post_pokemon01 = 0
    elif y_post_pokemon01 >= size_bg_height - size_pokemon01_height:
        y_speed = - y_speed
        y_post_pokemon01 = size_bg_height - size_pokemon01_height
        
    background.blit(image_bg, (0, 0))
    background.blit(image_pokemon_01, (x_post_pokemon01, y_post_pokemon01))
    pygame.display.update()

pygame.quit()