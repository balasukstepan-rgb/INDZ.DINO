import pygame
import random

pygame.init()
W, H = 800, 300
screen = pygame.display.set_mode((W, H))
pygame.display.set_caption("Динозаврик")
clock = pygame.time.Clock()
font = pygame.font.SysFont("Arial", 24)

GROUND = 240          # рівень землі

# --- Динозавр ---
dino_x = 80
dino_y = GROUND - 40  # верх динозавра
dino_w, dino_h = 40, 40
vy = 0                # швидкість по вертикалі
on_ground = True

# --- Перешкоди ---
cacti = []            # список кактусів [x, ширина, висота]
spawn_timer = 0

speed = 6             # швидкість гри
score = 0
game_over = False

running = True
while running:
    clock.tick(60)

    # ---------- Події ----------
    for event in pygame.event.get():
        if event.type == pygame.QUIT:
            running = False
        if event.type == pygame.KEYDOWN:
            if event.key == pygame.K_ESCAPE:
                running = False
            if event.key == pygame.K_SPACE and on_ground and not game_over:
                vy = -15          # стрибок
                on_ground = False
            if event.key == pygame.K_r and game_over:
                # рестарт
                dino_y = GROUND - 40
                vy = 0
                on_ground = True
                cacti = []
                speed = 6
                score = 0
                game_over = False

    if not game_over:
        # ---------- Фізика стрибка ----------
        vy += 1                # гравітація
        dino_y += vy
        if dino_y >= GROUND - dino_h:
            dino_y = GROUND - dino_h
            vy = 0
            on_ground = True

        # ---------- Спавн кактусів ----------
        spawn_timer += 1
        if spawn_timer >= 60:      # кожну секунду
            spawn_timer = 0
            cacti.append([W, random.randint(20, 40), random.randint(35, 55)])

        # ---------- Рух кактусів ----------
        for c in cacti:
            c[0] -= speed
        cacti = [c for c in cacti if c[0] + c[1] > 0]

        # ---------- Очки і швидкість ----------
        score += 1
        if score % 500 == 0:
            speed += 1

        # ---------- Зіткнення (прямокутники) ----------
        dino_rect = pygame.Rect(dino_x, dino_y, dino_w, dino_h)
        for c in cacti:
            cactus_rect = pygame.Rect(c[0], GROUND - c[2], c[1], c[2])
            if dino_rect.colliderect(cactus_rect):
                game_over = True

    # ---------- Малювання ----------
    screen.fill((250, 250, 250))
    pygame.draw.line(screen, (0, 0, 0), (0, GROUND), (W, GROUND), 2)

    # динозавр
    pygame.draw.rect(screen, (0, 0, 0), (dino_x, dino_y, dino_w, dino_h))

    # кактуси
    for c in cacti:
        pygame.draw.rect(screen, (120, 80, 40),
                         (c[0], GROUND - c[2], c[1], c[2]))

    # рахунок
    text = font.render(f"Очки: {score}", True, (0, 0, 0))
    screen.blit(text, (10, 10))

    # game over
    if game_over:
        go = font.render("GAME OVER - натисни R", True, (200, 0, 0))
        screen.blit(go, (W // 2 - 150, H // 2))

    pygame.display.flip()

pygame.quit()