import pygame
import sys
import random

# Initialize Pygame
pygame.init()

# Screen settings
screen_width = 800
screen_height = 600
screen = pygame.display.set_mode((screen_width, screen_height))
pygame.display.set_caption("점심 메뉴 선택 게임")

# 배경 이미지 로드
try:
    bg_image = pygame.image.load('/data/python/game/images/background.jpg')
    bg_image = pygame.transform.scale(bg_image, (screen_width, screen_height))
except pygame.error:
    bg_image = None
    print("배경 이미지 파일을 찾을 수 없습니다. 단색 배경을 사용합니다.")

# Define colors
WHITE = (255, 255, 255)
BLACK = (0, 0, 0)
GREEN = (0, 255, 0)
RED = (255, 0, 0)
GRAY = (200, 200, 200)
BLUE = (0, 0, 255)
LIGHT_ORANGE = (255, 230, 180)
LIGHT_BLUE = (180, 230, 255)

# Font settings
try:
    font_path = "/data/python/game/fonts/NanumGothicBold.ttf"
    font_large = pygame.font.Font(font_path, 50)
    font_medium = pygame.font.Font(font_path, 30)
    font_small = pygame.font.Font(font_path, 20)
except Exception:
    print("폰트 파일을 찾을 수 없습니다. 기본 폰트를 사용합니다.")
    font_large = pygame.font.Font(None, 50)
    font_medium = pygame.font.Font(None, 30)
    font_small = pygame.font.Font(None, 20)

# People's preferences
lunch_preferences = {
    '방지원': ['냉우동(특별한날)', '부대찌개', '살리고(카레)'],
    '김동찬': ['청국장', '명희한식찜'],
    '김종진': ['모밀/카츠/나베', '알밥'],
    '신나리': ['스파게티', '돈까스', '순두부'],
    '한덕': ['등촌샤브', '순댓국', '바지락칼국수'],
    '양주현': ['차돌풍', '육개장', '갈비탕'],
    '정대영': ['한월길(김찌)', '백채(김찌)', '건너갈비집김찌'],
    '최현우': ['버거킹', '맥날', '롯데리아']
}

# People's dislikes
lunch_dislikes = {
    '방지원': ['마라탕'],
    '김종진': ['순댓국', '추어탕', '마라탕'],
    '신나리': ['마라탕']
}

# Get a set of all available menu items
all_menus = set()
for menus in lunch_preferences.values():
    all_menus.update(menus)

# Game variables
selected_menus = []
selected_players = []
player_names = list(lunch_preferences.keys())

# Game state
game_state = "MENU"

# Button objects
start_button_rect = pygame.Rect(screen_width // 2 - 100, screen_height // 2, 200, 50)
quit_button_rect = pygame.Rect(screen_width // 2 - 100, screen_height // 2 + 140, 200, 50)
confirm_button_rect = pygame.Rect(screen_width // 2 - 100, screen_height - 100, 200, 50)
restart_button_rect = pygame.Rect(screen_width // 2 - 100, screen_height - 100, 200, 50)

# Main game loop
running = True
result_animation_frames = 0 # Animation frame counter

while running:
    # Event handling
    for event in pygame.event.get():
        if event.type == pygame.QUIT:
            running = False
            pygame.quit()
            sys.exit()
        
        if event.type == pygame.MOUSEBUTTONDOWN:
            mouse_pos = event.pos
            if game_state == "MENU":
                if start_button_rect.collidepoint(mouse_pos):
                    game_state = "PLAYER_SELECTION"
                    selected_players = []  # Reset for new selection
                if quit_button_rect.collidepoint(mouse_pos):
                    running = False
            
            elif game_state == "PLAYER_SELECTION":
                # Player name click event
                for i, name in enumerate(player_names):
                    player_rect = pygame.Rect(screen_width // 2 - 100, 150 + i * 40, 200, 30)
                    if player_rect.collidepoint(mouse_pos):
                        if name in selected_players:
                            selected_players.remove(name)
                        else:
                            selected_players.append(name)
                
                if confirm_button_rect.collidepoint(mouse_pos):
                    # Menu recommendation logic
                    if selected_players:
                        # 1. Find the intersection of liked menus
                        common_menus = set(lunch_preferences[selected_players[0]])
                        for player in selected_players[1:]:
                            if player in lunch_preferences:
                                common_menus.intersection_update(lunch_preferences[player])
                        
                        # 2. Find all disliked menus
                        disliked_by_group = set()
                        for player in selected_players:
                            if player in lunch_dislikes:
                                disliked_by_group.update(lunch_dislikes[player])

                        # 3. Exclude disliked menus from common ones
                        recommended_pool = list(common_menus - disliked_by_group)
                        
                        # 4. If no common menus, filter from the entire list
                        if not recommended_pool:
                            recommended_pool = list(all_menus - disliked_by_group)
                            
                        # 5. Select the final menu(s)
                        if recommended_pool:
                            selected_menus = random.sample(recommended_pool, min(len(recommended_pool), len(selected_players)))
                        else:
                            selected_menus = ["모두가 동의할 수 있는 메뉴가 없습니다."]
                    else:
                        selected_menus = ["인원을 선택해주세요!"]
                    
                    # ⭐ Reset animation counter when entering RESULT state ⭐
                    result_animation_frames = 0
                    game_state = "RESULT"
            
            elif game_state == "RESULT":
                if restart_button_rect.collidepoint(mouse_pos):
                    game_state = "MENU"

    # ⭐ 배경 이미지 그리기 ⭐
    if bg_image:
        screen.blit(bg_image, (0, 0))
    else:
        # 이미지가 없을 경우 대체 배경
        screen.fill(WHITE)
        
    # 반투명 오버레이
    overlay = pygame.Surface((screen_width, screen_height), pygame.SRCALPHA)
    overlay.fill((0, 0, 0, 80)) # 검정색에 투명도 80
    screen.blit(overlay, (0, 0))

    if game_state == "MENU":
        title_text = font_large.render("점심 뭐 먹지?", True, BLACK)
        screen.blit(title_text, (screen_width // 2 - title_text.get_width() // 2, 100))

        # Start button with hover effect
        start_rect = start_button_rect.inflate(10, 5) if start_button_rect.collidepoint(pygame.mouse.get_pos()) else start_button_rect
        pygame.draw.rect(screen, GREEN, start_rect, border_radius=10)
        start_text = font_medium.render("시작하기", True, WHITE)
        screen.blit(start_text, (start_rect.x + (start_rect.width - start_text.get_width()) // 2, start_rect.y + (start_rect.height - start_text.get_height()) // 2))

        # Quit button with hover effect
        quit_rect = quit_button_rect.inflate(10, 5) if quit_button_rect.collidepoint(pygame.mouse.get_pos()) else quit_button_rect
        pygame.draw.rect(screen, RED, quit_rect, border_radius=10)
        quit_text = font_medium.render("종료하기", True, WHITE)
        screen.blit(quit_text, (quit_rect.x + (quit_rect.width - quit_text.get_width()) // 2, quit_rect.y + (quit_rect.height - quit_text.get_height()) // 2))

    elif game_state == "PLAYER_SELECTION":
        instruction_text = font_medium.render("누가 점심을 먹나요?", True, BLACK)
        screen.blit(instruction_text, (screen_width // 2 - instruction_text.get_width() // 2, 50))
        
        # Player list with hover and selection state
        for i, name in enumerate(player_names):
            player_rect = pygame.Rect(screen_width // 2 - 100, 150 + i * 40, 200, 30)
            
            # Hover effect
            if player_rect.collidepoint(pygame.mouse.get_pos()):
                color = BLUE if name in selected_players else GRAY
                pygame.draw.rect(screen, color, player_rect, border_radius=5)
            # Selected
            elif name in selected_players:
                pygame.draw.rect(screen, BLUE, player_rect, border_radius=5)
            # Not selected
            else:
                pygame.draw.rect(screen, GRAY, player_rect, border_radius=5)
            
            name_text_color = WHITE if name in selected_players else BLACK
            name_text = font_small.render(name, True, name_text_color)
            screen.blit(name_text, (player_rect.x + (player_rect.width - name_text.get_width()) // 2, player_rect.y + (player_rect.height - name_text.get_height()) // 2))

        # Confirm button with hover effect
        confirm_rect = confirm_button_rect.inflate(10, 5) if confirm_button_rect.collidepoint(pygame.mouse.get_pos()) else confirm_button_rect
        pygame.draw.rect(screen, GREEN, confirm_rect, border_radius=10)
        confirm_text = font_medium.render("선택 완료", True, WHITE)
        screen.blit(confirm_text, (confirm_rect.x + (confirm_rect.width - confirm_text.get_width()) // 2, confirm_rect.y + (confirm_rect.height - confirm_text.get_height()) // 2))

    elif game_state == "RESULT":
        # ⭐ Animate the result text ⭐
        if result_animation_frames < 60:
            result_animation_frames += 1
        
        # Fade-in and slide-up effect
        alpha = min(255, int(result_animation_frames / 60 * 255))
        y_offset = max(0, 100 - result_animation_frames * 1.5)

        result_text_surface = font_medium.render("오늘의 메뉴는...", True, BLACK)
        result_text_surface.set_alpha(alpha)
        screen.blit(result_text_surface, (screen_width // 2 - result_text_surface.get_width() // 2, 50 + y_offset))
        
        players_string = ", ".join(selected_players)
        players_text_surface = font_small.render(f"함께하는 사람: {players_string}", True, BLACK)
        players_text_surface.set_alpha(alpha)
        screen.blit(players_text_surface, (screen_width // 2 - players_text_surface.get_width() // 2, 100 + y_offset))
        
        for i, menu in enumerate(selected_menus):
            menu_item_text_surface = font_medium.render(f"- {menu}", True, BLACK)
            menu_item_text_surface.set_alpha(alpha)
            screen.blit(menu_item_text_surface, (screen_width // 2 - menu_item_text_surface.get_width() // 2, 150 + i * 50 + y_offset))

        # Restart button with hover effect
        restart_rect = restart_button_rect.inflate(10, 5) if restart_button_rect.collidepoint(pygame.mouse.get_pos()) else restart_button_rect
        pygame.draw.rect(screen, GREEN, restart_rect, border_radius=10)
        restart_text = font_medium.render("다시하기", True, WHITE)
        screen.blit(restart_text, (restart_rect.x + (restart_rect.width - restart_text.get_width()) // 2, restart_rect.y + (restart_rect.height - restart_text.get_height()) // 2))

    pygame.display.flip()