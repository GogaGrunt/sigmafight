import pygame
import sys

pygame.init()

WIDTH, HEIGHT = 800, 600
FPS = 60
ATTACK_COOLDOWN = 300

WHITE = (255, 255, 255)
BULLET_COLOR = (255, 255, 0)

PLAYER_SIZE = 75
BULLET_SIZE = (15, 7)
BULLET_SPEED = 10

screen = pygame.display.set_mode((WIDTH, HEIGHT))
pygame.display.set_caption("Стрельба: sigma vs woman")

# пикчи
sigma_img_original = pygame.image.load("sigma.png").convert_alpha()
sigma_image = pygame.transform.scale(sigma_img_original, (PLAYER_SIZE, PLAYER_SIZE))

woman_img_original = pygame.image.load("woman.png").convert_alpha()
woman_image = pygame.transform.scale(woman_img_original, (PLAYER_SIZE, PLAYER_SIZE))


def show_info(sigma_hp, woman_hp):
    font = pygame.font.Font(None, 36)
    text_sigma_hp = font.render(f"sigma HP: {sigma_hp}", True, WHITE)
    text_woman_hp = font.render(f"woman HP: {woman_hp}", True, WHITE)
    screen.blit(text_sigma_hp, (10, 10))
    screen.blit(text_woman_hp, (10, 50))

def show_message(message):
    font = pygame.font.Font(None, 36)
    text_message = font.render(message, True, WHITE)
    screen.blit(text_message, (10, HEIGHT - 50))

def battle():
    clock = pygame.time.Clock()
    sigma = {'HP': 500, 'DMG': 10, 'x': 100, 'y': HEIGHT // 2}
    woman = {'HP': 150, 'DMG': 20, 'x': WIDTH - 150, 'y': HEIGHT // 2}

    sigma_last_shot = woman_last_shot = pygame.time.get_ticks()
    sigma_bullets = []
    woman_bullets = []
    battle_result = ""

    running = True
    while running:
        for event in pygame.event.get():
            if event.type == pygame.QUIT:
                pygame.quit()
                sys.exit()

        keys = pygame.key.get_pressed()
        current_time = pygame.time.get_ticks()

        # Движение сигмы (WASD)
        if keys[pygame.K_w]:
            sigma['y'] -= 5
        if keys[pygame.K_s]:
            sigma['y'] += 5
        if keys[pygame.K_a]:
            sigma['x'] -= 5
        if keys[pygame.K_d]:
            sigma['x'] += 5

        # Движение вуман (стрелки)
        if keys[pygame.K_UP]:
            woman['y'] -= 5
        if keys[pygame.K_DOWN]:
            woman['y'] += 5
        if keys[pygame.K_LEFT]:
            woman['x'] -= 5
        if keys[pygame.K_RIGHT]:
            woman['x'] += 5

        sigma['x'] = max(0, min(WIDTH - PLAYER_SIZE, sigma['x']))
        sigma['y'] = max(0, min(HEIGHT - PLAYER_SIZE, sigma['y']))
        woman['x'] = max(0, min(WIDTH - PLAYER_SIZE, woman['x']))
        woman['y'] = max(0, min(HEIGHT - PLAYER_SIZE, woman['y']))

        # сигма стреляет по клавише E
        if keys[pygame.K_e] and (current_time - sigma_last_shot) >= ATTACK_COOLDOWN:
            bullet_rect = pygame.Rect(sigma['x'] + PLAYER_SIZE, sigma['y'] + PLAYER_SIZE // 2 - BULLET_SIZE[1] // 2,
                                      BULLET_SIZE[0], BULLET_SIZE[1])
            sigma_bullets.append(bullet_rect)
            sigma_last_shot = current_time

        # вуман стреляет по клавише 0 на нампаде
        if keys[pygame.K_KP0] and (current_time - woman_last_shot) >= ATTACK_COOLDOWN:
            bullet_rect = pygame.Rect(woman['x'] - BULLET_SIZE[0], woman['y'] + PLAYER_SIZE // 2 - BULLET_SIZE[1] // 2,
                                      BULLET_SIZE[0], BULLET_SIZE[1])
            woman_bullets.append(bullet_rect)
            woman_last_shot = current_time

        for bullet in sigma_bullets[:]:
            bullet.x += BULLET_SPEED
            woman_rect = pygame.Rect(woman['x'], woman['y'], PLAYER_SIZE, PLAYER_SIZE)
            if bullet.colliderect(woman_rect):
                woman['HP'] -= sigma['DMG']
                sigma_bullets.remove(bullet)
            elif bullet.x > WIDTH:
                sigma_bullets.remove(bullet)

        for bullet in woman_bullets[:]:
            bullet.x -= BULLET_SPEED
            sigma_rect = pygame.Rect(sigma['x'], sigma['y'], PLAYER_SIZE, PLAYER_SIZE)
            if bullet.colliderect(sigma_rect):
                sigma['HP'] -= woman['DMG']
                woman_bullets.remove(bullet)
            elif bullet.x < 0:
                woman_bullets.remove(bullet)

        if woman['HP'] <= 0:
            battle_result = "woman померла!"
            running = False
        if sigma['HP'] <= 0:
            battle_result = "sigma помер!"
            running = False

        screen.fill((0, 0, 0))
        screen.blit(sigma_image, (sigma['x'], sigma['y']))
        screen.blit(woman_image, (woman['x'], woman['y']))
        for bullet in sigma_bullets:
            pygame.draw.rect(screen, BULLET_COLOR, bullet)
        for bullet in woman_bullets:
            pygame.draw.rect(screen, BULLET_COLOR, bullet)
        show_info(sigma['HP'], woman['HP'])
        pygame.display.flip()
        clock.tick(FPS)

    return sigma, woman, sigma_bullets, woman_bullets, battle_result

def end_screen(sigma, woman, sigma_bullets, woman_bullets, battle_result):
    clock = pygame.time.Clock()
    font = pygame.font.Font(None, 36)
    restart_message = font.render("Нажмите R для перезапуска", True, WHITE)
    while True:
        for event in pygame.event.get():
            if event.type == pygame.QUIT:
                pygame.quit()
                sys.exit()
            if event.type == pygame.KEYDOWN and event.key == pygame.K_r:
                return  # снова играть короче

        screen.fill((0, 0, 0))
        screen.blit(sigma_image, (sigma['x'], sigma['y']))
        screen.blit(woman_image, (woman['x'], woman['y']))
        for bullet in sigma_bullets:
            pygame.draw.rect(screen, BULLET_COLOR, bullet)
        for bullet in woman_bullets:
            pygame.draw.rect(screen, BULLET_COLOR, bullet)
        show_info(sigma['HP'], woman['HP'])
        show_message(f"Конец боя! {battle_result}")
        screen.blit(restart_message, (10, HEIGHT - 90))
        pygame.display.flip()
        clock.tick(FPS)

def main():
    while True:
        sigma, woman, sigma_bullets, woman_bullets, battle_result = battle()
        end_screen(sigma, woman, sigma_bullets, woman_bullets, battle_result)

if __name__ == "__main__":
    main()
