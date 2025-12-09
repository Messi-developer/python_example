import pygame

pygame.init()

background = pygame.display.set_mode((1300, 780))
pygame.display.set_caption("SONOL")

image_bg = pygame.image.load('/data/python/game/images/background.jpg')
image_pokemon_01 = pygame.image.load('/data/python/game/images/pokemon_01.jpg')
image_pokemon_02 = pygame.image.load('/data/python/game/images/pokemon_03.png')

size_bg_width = image_bg.get_size()[0]
size_bg_height = image_bg.get_size()[1]
size_pokemon01_width = image_pokemon_01.get_rect().size[0] # 가로
size_pokemon01_height = image_pokemon_01.get_rect().size[1] # 세로
size_pokemon02_width = image_pokemon_02.get_rect().size[0]
size_pokemon02_height = image_pokemon_02.get_rect().size[1]

x_post_pokemon01 = size_bg_width / 2 - size_pokemon01_width / 2
y_post_pokemon01 = size_bg_height - size_pokemon01_height
x_post_pokemon02 = size_bg_width / 2 - size_pokemon02_width / 2
y_post_pokemon02 = size_bg_height - size_pokemon02_height

play = True
while play:
    for event in pygame.event.get():
        if event.type == pygame.QUIT: # 창 닫기 버튼
            play = False

        background.blit(image_bg, (0, 0))
        background.blit(image_pokemon_01, (x_post_pokemon01, y_post_pokemon01))
        background.blit(image_pokemon_02, (x_post_pokemon02, y_post_pokemon02))
        
        pygame.display.update()

pygame.quit()