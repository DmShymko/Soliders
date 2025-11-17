import pygame

# --- Инициализация Pygame ---
pygame.init()
clock = pygame.time.Clock()

# --- Настройки экрана ---
SCREEN_WIDTH, SCREEN_HEIGHT = 1600, 900
screen = pygame.display.set_mode((SCREEN_WIDTH, SCREEN_HEIGHT))
pygame.display.set_caption("Pong")
icon = pygame.image.load("resources/images/gameIcon.png")
pygame.display.set_icon(icon)

# --- Загрузка фона ---
bg = pygame.image.load("resources/images/backgrounds/origbig.png").convert_alpha()
bg = pygame.transform.scale(bg, (SCREEN_WIDTH, SCREEN_HEIGHT))
bg_x = 0

# --- Загрузка спрайтов героя ---
walk_left = [
    pygame.image.load(f"resources/images/characters/solider1/left/lwalk{i}.png").convert_alpha()
    for i in range(1, 8)
]

walk_right = [
    pygame.image.load(f"resources/images/characters/solider1/right/rwalk{i}.png").convert_alpha()
    for i in range(1, 8)
]

# --- Позиция героя и скорость ---
hero_x, hero_y = 70, 700
hero_speed = 2

# --- Прыжок ---
is_jumping = False
jump_speed = -12
gravity = 1
hero_vel_y = 0
jump_vel_x = 0
floor_y = 700  # уровень пола

# --- Счётчики анимации ---
hero_anim_count_left = 0
hero_anim_count_right = 0
last_update_time = 0
anim_delay = 100  # мс между кадрами

# --- Звук фона ---
bg_sound = pygame.mixer.Sound("resources/sounds/fight-for-the-future-1.mp3")
bg_sound.set_volume(0.5)
bg_sound.play(-1)

running = True
while running:
    # --- События ---
    for event in pygame.event.get():
        if event.type == pygame.QUIT:
            running = False

    # --- Клавиши ---
    keys = pygame.key.get_pressed()
    current_time = pygame.time.get_ticks()
    hero_moving = False

    # --- Инициируем прыжок ---
    if not is_jumping and keys[pygame.K_SPACE]:
        is_jumping = True
        hero_vel_y = jump_speed

        # Определяем горизонтальное направление прыжка
        if keys[pygame.K_LEFT] and hero_x > 70:
            jump_vel_x = -hero_speed
        elif keys[pygame.K_RIGHT] and hero_x < SCREEN_WIDTH - 50:
            jump_vel_x = hero_speed
        else:
            jump_vel_x = 0

    # --- Горизонтальное движение на земле ---
    if not is_jumping:
        if keys[pygame.K_LEFT] and hero_x > 70:
            hero_x -= hero_speed
            hero_image = walk_left[hero_anim_count_left]
            hero_moving = True
            if current_time - last_update_time > anim_delay:
                hero_anim_count_left = (hero_anim_count_left + 1) % len(walk_left)
                last_update_time = current_time
            bg_x += hero_speed

        elif keys[pygame.K_RIGHT] and hero_x < SCREEN_WIDTH - 50:
            hero_x += hero_speed
            hero_image = walk_right[hero_anim_count_right]
            hero_moving = True
            if current_time - last_update_time > anim_delay:
                hero_anim_count_right = (hero_anim_count_right + 1) % len(walk_right)
                last_update_time = current_time
            bg_x -= hero_speed

        else:
            hero_image = walk_right[0]

    # --- Движение во время прыжка ---
    if is_jumping:
        hero_y += hero_vel_y
        hero_vel_y += gravity

        # горизонтальная составляющая прыжка
        hero_x += jump_vel_x
        bg_x -= jump_vel_x

        # Приземление
        if hero_y >= floor_y:
            hero_y = floor_y
            is_jumping = False
            hero_vel_y = 0
            jump_vel_x = 0

    # --- Зацикливание фона ---
    if bg_x <= -SCREEN_WIDTH:
        bg_x = 0
    elif bg_x >= SCREEN_WIDTH:
        bg_x = 0

    # --- Рисуем фон ---
    screen.blit(bg, (bg_x, 0))
    screen.blit(bg, (bg_x + SCREEN_WIDTH, 0))

    # --- Рисуем героя ---
    screen.blit(hero_image, (hero_x, hero_y))

    # --- Обновляем экран ---
    pygame.display.update()
    clock.tick(60)

pygame.quit()
