import pygame

pygame.init()

background = pygame.display.set_mode((1300, 780))
pygame.display.set_caption("SONOL")

fps = pygame.time.Clock()
x_pos = background.get_size()[0]//2
y_pos = background.get_size()[1]//2

image_bg = pygame.image.load('/data/python/game/images/background.jpg')
image_attacker = pygame.image.load('/data/python/game/images/logo.svg')
image_person = pygame.image.load('/data/python/game/images/home_nodata.svg')

size_bg_width = image_bg.get_size()[0] # 배경 가로
size_bg_height = image_bg.get_size()[1] # 배경 세로

# 공격자 정보
size_attacker_width = image_attacker.get_rect().size[0] # 가로
size_attacker_height = image_attacker.get_rect().size[1] # 세로
x_post_attacker = size_bg_width / 2 - size_attacker_width / 2 # 가로 중앙 정렬
y_post_attacker = 0

# 피하는자 정보
size_person_width = image_person.get_rect().size[0] # 가로
size_person_height = image_person.get_rect().size[1] # 세로
x_post_person = size_bg_width / 2 - size_person_width / 2 # 사람 가로 중앙
y_post_person = size_bg_height - size_person_height

# 기본값 셋팅
x_speed = 1
y_speed = 1
to_x = 0

# 게임오버
gameover_font = pygame.font.SysFont(None, 100)
gameover_text = gameover_font.render("GAME OVER", True, (255, 0, 0))
gameover_width = gameover_text.get_rect().size[0]
gameover_height = gameover_text.get_rect().size[1]

gameover_x_pos = size_bg_width / 2 - gameover_width / 2
gameover_y_pos = size_bg_height / 2 - gameover_height / 2

# 점수
point_font = pygame.font.SysFont(None, 40)
point = 0

play = True
while play:
    deltaTime = fps.tick(60)
    for event in pygame.event.get():
        if event.type == pygame.QUIT: # 창 닫기 버튼
            play = False

        if event.type == pygame.KEYDOWN: # 키보드 누름
            if event.key == pygame.K_RIGHT:
                to_x = 1
            elif event.key == pygame.K_LEFT:
                to_x = -1

        if event.type == pygame.KEYUP: # 키보드 땜
            match event.key:
                case pygame.K_RIGHT | pygame.K_LEFT:
                    to_x = 0

    # 피해자 정보
    if x_post_person < 0:
        x_post_person = 0
    elif x_post_person > size_bg_width - size_person_width:
        x_post_person = size_bg_width - size_person_width
    else:
        x_post_person += to_x * deltaTime

    # 공격자 정보
    x_post_attacker += x_speed * deltaTime
    y_post_attacker += y_speed * deltaTime

    if x_post_attacker <= 0:
        x_speed = - x_speed
        x_post_attacker = 0
    elif x_post_attacker >= size_bg_width - size_attacker_width:
        x_speed = - x_speed
        x_post_attacker = size_bg_width - size_attacker_width

    if y_post_attacker <= 0:
        y_speed = - y_speed
        y_post_attacker = 0
    elif y_post_attacker >= size_bg_height - size_attacker_height:
        print('바닥')
        y_speed = - y_speed 
        y_post_attacker = size_bg_height - size_attacker_height

        point = 0 # 점수 초기화

        # 게임 종료 처리
        background.blit(gameover_text, (gameover_x_pos, gameover_y_pos))
        pygame.display.update()
        pygame.time.delay(2000)
        play = False

    # 공격자와 피해자의 정보 공유
    rect_attacker = image_attacker.get_rect()
    rect_attacker.left = x_post_attacker
    rect_attacker.top = y_post_attacker

    rect_person = image_person.get_rect()
    rect_person.left = x_post_person
    rect_person.top = y_post_person

    # 서로 충돌 감지
    if (rect_person.colliderect(rect_attacker)):
        print('충돌')
        x_speed = - x_speed
        y_speed = - y_speed

        point += 1 # 점수 증가

        
    background.blit(image_bg, (0, 0))
    background.blit(image_attacker, (x_post_attacker, y_post_attacker))
    background.blit(image_person, (x_post_person, y_post_person))
    background.blit(point_font.render(str(point), True, (0, 0, 0)), (100, 100))
    pygame.display.update()

pygame.quit()