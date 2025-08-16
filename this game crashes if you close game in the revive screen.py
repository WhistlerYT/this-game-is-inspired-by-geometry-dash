import pygame
import sys

pygame.init()

# Window setup
WIDTH, HEIGHT = 800, 400
win = pygame.display.set_mode((WIDTH, HEIGHT))
pygame.display.set_caption("Mini Geometry Dash Crash Test")

# Game states
STATE_PLAYING = "playing"
STATE_REVIVE = "revive"
state = STATE_PLAYING

# Player
player = pygame.Rect(100, HEIGHT - 60, 40, 40)
player_y_velocity = 0
gravity = 1
jump_strength = -15

# Obstacles
obstacles = [pygame.Rect(400, HEIGHT - 40, 40, 40), pygame.Rect(700, HEIGHT - 40, 40, 40)]

# Player stats
coins = 10
speed = 5
on_ground = True

# Font
font = pygame.font.SysFont(None, 36)

# Close button rectangle
close_button = pygame.Rect(WIDTH // 2 - 60, HEIGHT // 2 + 50, 120, 40)

clock = pygame.time.Clock()

def draw_playing():
    win.fill((30, 30, 30))
    pygame.draw.rect(win, (0, 255, 0), player)
    for obs in obstacles:
        pygame.draw.rect(win, (255, 0, 0), obs)
    coin_text = font.render(f"Coins: {coins}", True, (255, 255, 255))
    win.blit(coin_text, (20, 20))

def draw_revive():
    win.fill((150, 50, 50))
    text = font.render("YOU DIED!", True, (255, 255, 255))
    win.blit(text, (WIDTH // 2 - 80, HEIGHT // 2 - 80))
    text2 = font.render("Press R to Revive (Cost: 4 Coins)", True, (255, 255, 0))
    win.blit(text2, (WIDTH // 2 - 180, HEIGHT // 2 - 40))
    pygame.draw.rect(win, (200, 0, 0), close_button)
    pygame.draw.rect(win, (255, 255, 255), close_button, 2)
    text3 = font.render("CLOSE GAME", True, (255, 255, 255))
    win.blit(text3, (close_button.x + 5, close_button.y + 5))

running = True
while running:
    for event in pygame.event.get():
        if event.type == pygame.QUIT:
            pygame.quit()
            sys.exit()

        if event.type == pygame.KEYDOWN:
            if state == STATE_PLAYING:
                if event.key == pygame.K_SPACE and on_ground:
                    player_y_velocity = jump_strength
                    on_ground = False
            elif state == STATE_REVIVE:
                if event.key == pygame.K_r:
                    if coins >= 4:
                        coins -= 4
                        player.x, player.y = 100, HEIGHT - 60
                        player_y_velocity = 0
                        on_ground = True
                        state = STATE_PLAYING

        if event.type == pygame.MOUSEBUTTONDOWN and event.button == 1:
            if state == STATE_REVIVE:
                if close_button.collidepoint(event.pos):
                    # Freeze until Windows shows "Not Responding"
                    while True:
                        pass

    if state == STATE_PLAYING:
        # Player movement
        player_y_velocity += gravity
        player.y += player_y_velocity
        if player.y >= HEIGHT - 60:
            player.y = HEIGHT - 60
            player_y_velocity = 0
            on_ground = True

        # Move obstacles
        for obs in obstacles:
            obs.x -= speed
            if obs.x < -40:
                obs.x = WIDTH + 200

        # Collision check
        for obs in obstacles:
            if player.colliderect(obs):
                state = STATE_REVIVE
                break

        draw_playing()

    elif state == STATE_REVIVE:
        draw_revive()

    pygame.display.update()
    clock.tick(60)
