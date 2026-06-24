import pygame
import random
import sys
import os

pygame.init()

# ==========================
# CONFIGURAÇÕES
# ==========================
WIDTH = 1000
HEIGHT = 700
FPS = 60

ROAD_X = 200
ROAD_WIDTH = 600

screen = pygame.display.set_mode((WIDTH, HEIGHT))
pygame.display.set_caption("Mini Enduro")

clock = pygame.time.Clock()

# ==========================
# CORES
# ==========================
WHITE = (255, 255, 255)
GRAY = (80, 80, 80)
YELLOW = (255, 255, 0)
RED = (220, 30, 30)
GREEN = (20, 120, 20)

font = pygame.font.SysFont("Arial", 36)

# ==========================
# CARREGAR IMAGENS
# ==========================
try:

    background_img = pygame.image.load(
        os.path.join("assets", "images", "scenery.png")
    )

    player_img = pygame.image.load(
        os.path.join("assets", "images", "player_car.png")
    )

    enemy_img = pygame.image.load(
        os.path.join("assets", "images", "enemy_car.png")
    )

    background_img = pygame.transform.scale(
        background_img,
        (WIDTH, HEIGHT)
    )

    player_img = pygame.transform.scale(
        player_img,
        (60, 90)
    )

    enemy_img_original = pygame.transform.scale(
        enemy_img,
        (60, 90)
    )

except:

    background_img = None
    player_img = None
    enemy_img_original = None

# ==========================
# FUNÇÕES AUXILIARES
# ==========================
def draw_text(text, color, x, y):
    img = font.render(text, True, color)
    screen.blit(img, (x, y))


# ==========================
# MENU
# ==========================
def menu():

    while True:

        screen.fill((0, 0, 0))

        draw_text("MINI ENDURO", YELLOW, 380, 200)
        draw_text("ENTER - INICIAR", WHITE, 350, 300)
        draw_text("ESC - SAIR", WHITE, 390, 360)

        pygame.display.update()

        for event in pygame.event.get():

            if event.type == pygame.QUIT:
                pygame.quit()
                sys.exit()

            if event.type == pygame.KEYDOWN:

                if event.key == pygame.K_RETURN:
                    return

                if event.key == pygame.K_ESCAPE:
                    pygame.quit()
                    sys.exit()


# ==========================
# GAME OVER
# ==========================
def game_over(score):

    while True:

        screen.fill((0, 0, 0))

        draw_text("GAME OVER", RED, 390, 220)
        draw_text(f"PONTOS: {score}", WHITE, 380, 300)
        draw_text("ENTER - MENU", YELLOW, 350, 380)

        pygame.display.update()

        for event in pygame.event.get():

            if event.type == pygame.QUIT:
                pygame.quit()
                sys.exit()

            if event.type == pygame.KEYDOWN:

                if event.key == pygame.K_RETURN:
                    return


# ==========================
# JOGO
# ==========================
def game():

    lanes = [260, 450, 640]

    player = pygame.Rect(
        lanes[1],
        HEIGHT - 150,
        60,
        90
    )

    player_speed = 8

    enemies = []

    enemy_speed = 6

    score = 0

    road_line_offset = 0
    bg_scroll = 0

    while True:

        clock.tick(FPS)

        # =====================
        # EVENTOS
        # =====================
        for event in pygame.event.get():

            if event.type == pygame.QUIT:
                pygame.quit()
                sys.exit()

        keys = pygame.key.get_pressed()

        if keys[pygame.K_LEFT]:
            player.x -= player_speed

        if keys[pygame.K_RIGHT]:
            player.x += player_speed

        # Limites da pista
        if player.x < ROAD_X:
            player.x = ROAD_X

        if player.x > ROAD_X + ROAD_WIDTH - player.width:
            player.x = ROAD_X + ROAD_WIDTH - player.width

        # =====================
        # CRIAR INIMIGOS
        # =====================
        if random.randint(1, 28) == 1:

            lane = random.choice(lanes)

            enemy = pygame.Rect(
                lane,
                -100,
                60,
                90
            )

            enemies.append(enemy)

        # =====================
        # MOVIMENTO INIMIGOS
        # =====================
        for enemy in enemies[:]:

            enemy.y += enemy_speed

            if enemy.y > HEIGHT:

                enemies.remove(enemy)

                score += 1

                if score % 10 == 0:
                    enemy_speed += 0.3

            # HITBOX MENOR
            player_hitbox = pygame.Rect(
                player.x + 8,
                player.y + 8,
                player.width - 16,
                player.height - 16
            )

            enemy_hitbox = pygame.Rect(
                enemy.x + 8,
                enemy.y + 8,
                enemy.width - 16,
                enemy.height - 16
            )

            if player_hitbox.colliderect(enemy_hitbox):
                return score

        # =====================
        # FUNDO
        # =====================
        bg_scroll += 4

        if bg_scroll >= HEIGHT:
            bg_scroll = 0

        if background_img:

            screen.blit(
                background_img,
                (0, bg_scroll)
            )

            screen.blit(
                background_img,
                (0, bg_scroll - HEIGHT)
            )

        else:

            screen.fill(GREEN)

        # =====================
        # ESTRADA
        # =====================
        pygame.draw.rect(
            screen,
            GRAY,
            (ROAD_X, 0, ROAD_WIDTH, HEIGHT)
        )

        road_line_offset += enemy_speed

        if road_line_offset > 80:
            road_line_offset = 0

        # Faixas centrais
        for y in range(-100, HEIGHT, 120):

            pygame.draw.rect(
                screen,
                WHITE,
                (
                    WIDTH // 2 - 10,
                    y + road_line_offset,
                    20,
                    60
                )
            )

        # Bordas amarelas
        pygame.draw.line(
            screen,
            YELLOW,
            (ROAD_X, 0),
            (ROAD_X, HEIGHT),
            5
        )

        pygame.draw.line(
            screen,
            YELLOW,
            (ROAD_X + ROAD_WIDTH, 0),
            (ROAD_X + ROAD_WIDTH, HEIGHT),
            5
        )

        # =====================
        # DESENHAR JOGADOR
        # =====================
        if player_img:

            screen.blit(
                player_img,
                (player.x, player.y)
            )

        else:

            pygame.draw.rect(
                screen,
                (30, 80, 220),
                player
            )

        # =====================
        # DESENHAR INIMIGOS
        # =====================
        for enemy in enemies:

            if enemy_img_original:

                scale = max(0.5, enemy.y / HEIGHT)

                new_w = int(60 * scale)
                new_h = int(90 * scale)

                enemy_sprite = pygame.transform.scale(
                    enemy_img_original,
                    (new_w, new_h)
                )

                screen.blit(
                    enemy_sprite,
                    (
                        enemy.x,
                        enemy.y
                    )
                )

            else:

                pygame.draw.rect(
                    screen,
                    RED,
                    enemy
                )

        # =====================
        # HUD
        # =====================
        draw_text(
            f"PONTOS: {score}",
            WHITE,
            20,
            20
        )

        draw_text(
            f"VELOCIDADE: {enemy_speed:.1f}",
            WHITE,
            20,
            60
        )

        pygame.display.update()


# ==========================
# LOOP PRINCIPAL
# ==========================
while True:

    menu()

    final_score = game()

    game_over(final_score)