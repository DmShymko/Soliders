import pygame

pygame.init()
clock = pygame.time.Clock()

# --- Экран ---
SCREEN_WIDTH, SCREEN_HEIGHT = 1600, 900
screen = pygame.display.set_mode((SCREEN_WIDTH, SCREEN_HEIGHT))
pygame.display.set_caption("Pong")
pygame.display.set_icon(pygame.image.load("resources/images/gameIcon.png"))

# --- Фон ---
bg = pygame.image.load("resources/images/backgrounds/origbig.png").convert_alpha()
bg = pygame.transform.scale(bg, (SCREEN_WIDTH, SCREEN_HEIGHT))
bg_x = 0

# --- Герой ---
HERO_SIZE = (150, 200)

walk_left = [
    pygame.transform.scale(
        pygame.image.load(
            f"resources/images/characters/solider1/left/lwalk{i}.png"
        ).convert_alpha(),
        HERO_SIZE
    )
    for i in range(1, 3)
]

walk_right = [
    pygame.transform.scale(
        pygame.image.load(
            f"resources/images/characters/solider1/right/rwalk{i}.png"
        ).convert_alpha(),
        HERO_SIZE
    )
    for i in range(1, 3)
]

hero_image = walk_right[0]
hero_direction = "right"

# герой всегда в центре
hero_x = SCREEN_WIDTH // 2 - HERO_SIZE[0] // 2
hero_y = 650

hero_speed = 2

# --- Прыжок ---
is_jumping = False
jump_speed = -12
gravity = 1
hero_vel_y = 0
jump_vel_x = 0
floor_y = 650

# --- Анимация ---
anim_index = 0
anim_delay = 120
last_anim_update = 0

# --- Звук ---
bg_sound = pygame.mixer.Sound("resources/sounds/fight-for-the-future-1.mp3")
bg_sound.set_volume(0.5)
bg_sound.play(-1)

running = True
while running:
    current_time = pygame.time.get_ticks()

    # --- События ---
    for event in pygame.event.get():
        if event.type == pygame.QUIT:
            running = False

    keys = pygame.key.get_pressed()
    moving = False

    # --- Прыжок ---
    if not is_jumping and keys[pygame.K_SPACE]:
        is_jumping = True
        hero_vel_y = jump_speed

        if keys[pygame.K_LEFT]:
            jump_vel_x = -hero_speed
        elif keys[pygame.K_RIGHT]:
            jump_vel_x = hero_speed
        else:
            jump_vel_x = 0

    # --- Движение (КАМЕРА) ---
    if keys[pygame.K_LEFT]:
        bg_x += hero_speed
        hero_direction = "left"
        moving = True

    elif keys[pygame.K_RIGHT]:
        bg_x -= hero_speed
        hero_direction = "right"
        moving = True

    # --- Анимация ---
    if moving:
        if current_time - last_anim_update > anim_delay:
            anim_index = (anim_index + 1) % 2
            last_anim_update = current_time

        hero_image = walk_left[anim_index] if hero_direction == "left" else walk_right[anim_index]
    else:
        hero_image = walk_left[0] if hero_direction == "left" else walk_right[0]

    # --- Прыжок ---
    if is_jumping:
        hero_y += hero_vel_y
        hero_vel_y += gravity
        bg_x -= jump_vel_x

        if hero_y >= floor_y:
            hero_y = floor_y
            is_jumping = False
            hero_vel_y = 0
            jump_vel_x = 0

    # --- Бесконечный фон ---
    bg_x %= SCREEN_WIDTH

    # --- Рендер ---
    screen.blit(bg, (bg_x, 0))
    screen.blit(bg, (bg_x - SCREEN_WIDTH, 0))
    screen.blit(hero_image, (hero_x, hero_y))

    pygame.display.update()
    clock.tick(60)

pygame.quit()
