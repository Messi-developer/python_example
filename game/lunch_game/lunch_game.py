import pygame
import sys
import random
import json
from datetime import datetime, timedelta

# Pygame 초기화
pygame.init()

# 화면 설정
screen_width = 800
screen_height = 600
screen = pygame.display.set_mode((screen_width, screen_height))
pygame.display.set_caption("점심 메뉴 선택 게임")

# 배경 이미지 로드
try:
    bg_image = pygame.image.load('images/background.jpg') # 경로 수정
    bg_image = pygame.transform.scale(bg_image, (screen_width, screen_height))
except pygame.error:
    bg_image = None
    print("배경 이미지 파일을 찾을 수 없습니다. 단색 배경을 사용합니다.")

# 색상 정의
WHITE = (255, 255, 255)
BLACK = (0, 0, 0)
GREEN = (0, 255, 0)
RED = (255, 0, 0)
GRAY = (200, 200, 200)
BLUE = (0, 0, 255)
LIGHT_GREEN = (150, 255, 150)
LIGHT_RED = (255, 150, 150)
LIGHT_BLUE = (180, 230, 255)
DARK_BLUE = (50, 100, 200)

# Font settings
try:
    font_path = "fonts/NanumGothicBold.ttf" # 경로 수정
    font_large = pygame.font.Font(font_path, 50)
    font_medium = pygame.font.Font(font_path, 30)
    font_small = pygame.font.Font(font_path, 20)
except Exception:
    print("폰트 파일을 찾을 수 없습니다. 기본 폰트를 사용합니다.")
    font_large = pygame.font.Font(None, 50)
    font_medium = pygame.font.Font(None, 30)
    font_small = pygame.font.Font(None, 20)

# 사람별 선호/비선호 메뉴 데이터
lunch_preferences = {
    '방지원': ['알밥', '김치찌개', '쌀국수', '롯데리아'],
    '김동찬': ['청국장', '명희한식찜', '만다린', '향원', '다리원'],
    '김종진': ['모밀/카츠/나베', '알밥'],
    '신나리': ['스파게티', '돈까스', '순두부'],
    '한덕': ['오즈'],
    '양주현': ['차돌풍', '육개장', '갈비탕'],
    '정대영': ['보배반점'],
    '최현우': ['버거킹', '맥날', '롯데리아', '5구역(쭈꾸미)', '두루두루', '감바레우쿠짱', '교촌', '라멘토카이']
}

lunch_dislikes = {
    '방지원': ['마라탕'],
    '김종진': ['순댓국', '추어탕', '마라탕'],
    '신나리': ['마라탕', '5구역(쭈꾸미)', '두루두루', '교촌', '라멘토카이'],
    '한덕': ['교촌'],
    '정대영': ['향원', '다리원']
}

all_menus = set()
for menus in lunch_preferences.values():
    all_menus.update(menus)

# --- 새로운 기능: 주간 기록 관리 ---
history_file = "eaten_menus_history.json"
eaten_menus = []

def load_history():
    """파일에서 기록을 불러오고, 새로운 주가 시작되면 초기화합니다."""
    global eaten_menus
    
    today = datetime.now().date()
    
    try:
        with open(history_file, 'r', encoding='utf-8') as f:
            data = json.load(f)
            eaten_menus = data.get("eaten_menus", [])
            last_reset_str = data.get("last_reset_date")
            
            if last_reset_str:
                last_reset_date = datetime.strptime(last_reset_str, '%Y-%m-%d').date()
                # 현재 요일(today.weekday())이 월요일(0)이고, 마지막 리셋 이후 7일이 지났으면 초기화
                if today.weekday() == 0 and (today - last_reset_date).days >= 7:
                    eaten_menus = []
                    print("새로운 주가 시작되어 메뉴 기록을 초기화합니다.")
                else:
                    print(f"기존 기록을 불러왔습니다: {eaten_menus}")
            else:
                eaten_menus = []
                print("기록 파일을 찾았지만, 초기화 날짜가 없어 새롭게 기록을 시작합니다.")
    
    except (FileNotFoundError, json.JSONDecodeError):
        eaten_menus = []
        print("기록 파일을 찾을 수 없거나 형식이 올바르지 않습니다. 새로운 기록을 시작합니다.")
        
def save_history():
    """먹었던 메뉴 기록과 현재 날짜를 파일에 저장합니다."""
    today = datetime.now().date()
    data = {
        "eaten_menus": eaten_menus,
        "last_reset_date": today.strftime('%Y-%m-%d')
    }
    with open(history_file, 'w', encoding='utf-8') as f:
        json.dump(data, f, ensure_ascii=False, indent=4)
        print("기록이 성공적으로 저장되었습니다.")

# 게임 시작 시 기록 불러오기
load_history()

# 게임 변수
selected_menus = []
selected_players = []
player_names = list(lunch_preferences.keys())

# 게임 상태
game_state = "MENU"

# 버튼 객체
start_button_rect = pygame.Rect(screen_width // 2 - 100, screen_height // 2, 200, 50)
quit_button_rect = pygame.Rect(screen_width // 2 - 100, screen_height // 2 + 140, 200, 50)
confirm_button_rect = pygame.Rect(screen_width // 2 - 100, screen_height - 100, 200, 50)
restart_button_rect = pygame.Rect(screen_width // 2 - 100, screen_height - 100, 200, 50)

# 함수 정의
def draw_button_with_hover(surface, rect, color, hover_color, text, font, text_color):
    mouse_pos = pygame.mouse.get_pos()
    is_hovered = rect.collidepoint(mouse_pos)
    current_color = hover_color if is_hovered else color

    # 버튼 그림자
    shadow_rect = rect.move(3, 3)
    pygame.draw.rect(surface, (0, 0, 0, 50), shadow_rect, border_radius=15)
    
    # 버튼 본체
    pygame.draw.rect(surface, current_color, rect, border_radius=15)

    # 텍스트
    text_surface = font.render(text, True, text_color)
    text_rect = text_surface.get_rect(center=rect.center)
    surface.blit(text_surface, text_rect)

# 메인 게임 루프
running = True
result_animation_frames = 0
clock = pygame.time.Clock()

while running:
    # 이벤트 처리
    for event in pygame.event.get():
        if event.type == pygame.QUIT:
            running = False
            save_history()
            pygame.quit()
            sys.exit()
        
        if event.type == pygame.MOUSEBUTTONDOWN:
            mouse_pos = event.pos
            if game_state == "MENU":
                if start_button_rect.collidepoint(mouse_pos):
                    game_state = "PLAYER_SELECTION"
                    selected_players = []
                if quit_button_rect.collidepoint(mouse_pos):
                    running = False
            
            elif game_state == "PLAYER_SELECTION":
                for i, name in enumerate(player_names):
                    player_rect = pygame.Rect(screen_width // 2 - 100, 150 + i * 40, 200, 30)
                    if player_rect.collidepoint(mouse_pos):
                        if name in selected_players:
                            selected_players.remove(name)
                        else:
                            selected_players.append(name)
                
                if confirm_button_rect.collidepoint(mouse_pos):
                    if selected_players:
                        common_menus = set(lunch_preferences.get(selected_players[0], []))
                        for player in selected_players[1:]:
                            common_menus.intersection_update(lunch_preferences.get(player, []))
                        
                        disliked_by_group = set()
                        for player in selected_players:
                            disliked_by_group.update(lunch_dislikes.get(player, []))
                        
                        # 먹었던 메뉴를 제외하는 로직
                        recent_eaten_set = set(eaten_menus)
                        recommended_pool = list(common_menus - disliked_by_group - recent_eaten_set)
                        
                        if not recommended_pool:
                            # 공통 메뉴가 없으면 전체 메뉴에서 비선호 메뉴와 먹었던 메뉴를 제외
                            recommended_pool = list(all_menus - disliked_by_group - recent_eaten_set)
                            
                        if not recommended_pool:
                            # 그래도 없으면 그냥 전체 메뉴에서 비선호 메뉴만 제외
                            recommended_pool = list(all_menus - disliked_by_group)

                        if recommended_pool:
                            selected_menu = random.choice(recommended_pool)
                            selected_menus = [selected_menu]
                            
                            # 선택된 메뉴를 기록에 추가
                            eaten_menus.append(selected_menu)
                            
                        else:
                            selected_menus = ["모두가 동의할 수 있는 메뉴가 없습니다."]
                    else:
                        selected_menus = ["인원을 선택해주세요!"]
                    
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
        title_text = font_large.render("점심 뭐 먹지?", True, WHITE)
        title_text_rect = title_text.get_rect(center=(screen_width // 2, 100))
        screen.blit(title_text, title_text_rect)

        draw_button_with_hover(screen, start_button_rect, GREEN, LIGHT_GREEN, "시작하기", font_medium, WHITE)
        draw_button_with_hover(screen, quit_button_rect, RED, LIGHT_RED, "종료하기", font_medium, WHITE)

    elif game_state == "PLAYER_SELECTION":
        instruction_text = font_medium.render("누가 점심을 먹나요?", True, WHITE)
        instruction_text_rect = instruction_text.get_rect(center=(screen_width // 2, 50))
        screen.blit(instruction_text, instruction_text_rect)
        
        for i, name in enumerate(player_names):
            player_rect = pygame.Rect(screen_width // 2 - 100, 150 + i * 40, 200, 30)
            
            hover_color = (150, 150, 150)
            color = BLUE if name in selected_players else GRAY
            
            draw_button_with_hover(screen, player_rect, color, hover_color, name, font_small, WHITE)

        draw_button_with_hover(screen, confirm_button_rect, GREEN, LIGHT_GREEN, "선택 완료", font_medium, WHITE)

    elif game_state == "RESULT":
        if result_animation_frames < 60:
            result_animation_frames += 1
        
        alpha = min(255, int(result_animation_frames / 60 * 255))
        y_offset = max(0, 50 - result_animation_frames)

        result_text_surface = font_medium.render("오늘의 메뉴는...", True, WHITE)
        result_text_surface.set_alpha(alpha)
        result_text_rect = result_text_surface.get_rect(center=(screen_width // 2, 50 + y_offset))
        screen.blit(result_text_surface, result_text_rect)
        
        players_string = ", ".join(selected_players)
        players_text_surface = font_small.render(f"함께하는 사람: {players_string}", True, WHITE)
        players_text_surface.set_alpha(alpha)
        players_text_rect = players_text_surface.get_rect(center=(screen_width // 2, 100 + y_offset))
        screen.blit(players_text_surface, players_text_rect)
        
        if selected_menus:
            menu = selected_menus[0]
            menu_item_text_surface = font_medium.render(f"- {menu}", True, WHITE)
            menu_item_text_surface.set_alpha(alpha)
            menu_item_text_rect = menu_item_text_surface.get_rect(center=(screen_width // 2, 150 + y_offset))
            screen.blit(menu_item_text_surface, menu_item_text_rect)

        draw_button_with_hover(screen, restart_button_rect, GREEN, LIGHT_GREEN, "다시하기", font_medium, WHITE)

    pygame.display.flip()
    clock.tick(60)