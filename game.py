import pygame
import sys
import random
import math

# Constants
SCREEN_WIDTH, SCREEN_HEIGHT = 1280, 720
INITIAL_RADIUS = 100
MIN_RADIUS = 20
GAME_DURATION = 80.0  # seconds

pygame.init()
screen = pygame.display.set_mode((SCREEN_WIDTH, SCREEN_HEIGHT))
pygame.display.set_caption("Shooting Game")
clock = pygame.time.Clock()
font = pygame.font.Font(None, 36)
big_font = pygame.font.Font(None, 80)
button_font = pygame.font.Font(None, 50)

# Sound setup
pygame.mixer.init(frequency=22050, size=-16, channels=2, buffer=512)

def make_beep(frequency, duration_ms, volume=0.3):
    sample_rate = 22050
    n_samples = int(round(duration_ms * sample_rate / 1000.0))
    buf = bytearray(n_samples * 4)
    for s in range(n_samples):
        t = float(s) / sample_rate
        val = int(32767 * volume * math.sin(2 * math.pi * frequency * t))
        buf[s*4 + 0] = val & 0xff
        buf[s*4 + 1] = (val >> 8) & 0xff
        buf[s*4 + 2] = val & 0xff
        buf[s*4 + 3] = (val >> 8) & 0xff
    return pygame.mixer.Sound(buffer=bytes(buf))

click_sound = make_beep(800, 100)
game_over_sound = make_beep(200, 300)

# Game states
STATE_MENU = "menu"
STATE_PLAYING = "playing"
STATE_GAME_OVER = "game_over"

# Initial state
game_state = STATE_MENU

# Game variables (will be reset on start)
circle_pos = (SCREEN_WIDTH // 2, SCREEN_HEIGHT // 2)
score = 0
time_left = GAME_DURATION
sound_played = False

# Button rectangle for START
start_button_rect = pygame.Rect(0, 0, 200, 60)
start_button_rect.center = (SCREEN_WIDTH // 2, SCREEN_HEIGHT // 2 + 50)

def check_circle_collision(radius) -> bool:
    mouse_x, mouse_y = pygame.mouse.get_pos()
    dx = mouse_x - circle_pos[0]
    dy = mouse_y - circle_pos[1]
    return dx * dx + dy * dy <= radius * radius

def reset_game():
    global circle_pos, score, time_left, sound_played
    circle_pos = (SCREEN_WIDTH // 2, SCREEN_HEIGHT // 2)
    score = 0
    time_left = GAME_DURATION
    sound_played = False

# Main loop
running = True
while running:
    dt = clock.tick(60) / 1000.0
    mouse_pos = pygame.mouse.get_pos()

    for event in pygame.event.get():
        if event.type == pygame.QUIT:
            running = False

        if game_state == STATE_MENU:
            if event.type == pygame.MOUSEBUTTONDOWN:
                if event.button == 1 and start_button_rect.collidepoint(mouse_pos):
                    game_state = STATE_PLAYING
                    reset_game()

        elif game_state == STATE_PLAYING:
            if event.type == pygame.MOUSEBUTTONDOWN:
                if event.button == 1:
                    progress = 1.0 - (time_left / GAME_DURATION)
                    current_radius = max(MIN_RADIUS, INITIAL_RADIUS - (INITIAL_RADIUS - MIN_RADIUS) * progress)
                    if check_circle_collision(current_radius):
                        score += 1
                        click_sound.play()
                        circle_pos = (
                            random.randint(int(current_radius), SCREEN_WIDTH - int(current_radius)),
                            random.randint(int(current_radius), SCREEN_HEIGHT - int(current_radius))
                        )

        elif game_state == STATE_GAME_OVER:
            if event.type == pygame.KEYDOWN:
                if event.key == pygame.K_r:
                    game_state = STATE_MENU  # Go back to menu (or you could go straight to playing)

    # Update game logic
    if game_state == STATE_PLAYING:
        time_left -= dt
        if time_left <= 0:
            time_left = 0
            game_state = STATE_GAME_OVER
            if not sound_played:
                game_over_sound.play()
                sound_played = True

    # === DRAWING ===
    screen.fill((173, 216, 230))  # Light blue

    if game_state == STATE_MENU:
        # Draw title
        title_text = big_font.render("SHOOTING GAME", True, (0, 0, 0))
        screen.blit(title_text, (SCREEN_WIDTH // 2 - title_text.get_width() // 2, SCREEN_HEIGHT // 2 - 100))

        # Draw START button
        button_color = (50, 150, 50) if start_button_rect.collidepoint(mouse_pos) else (30, 120, 30)
        pygame.draw.rect(screen, button_color, start_button_rect, border_radius=10)
        pygame.draw.rect(screen, (0, 0, 0), start_button_rect, 2, border_radius=10)  # Border

        start_text = button_font.render("START", True, (255, 255, 255))
        screen.blit(start_text, (start_button_rect.centerx - start_text.get_width() // 2,
                                 start_button_rect.centery - start_text.get_height() // 2))

    elif game_state == STATE_PLAYING:
        # Calculate current radius
        progress = 1.0 - (time_left / GAME_DURATION)
        current_radius = max(MIN_RADIUS, INITIAL_RADIUS - (INITIAL_RADIUS - MIN_RADIUS) * progress)

        pygame.draw.circle(screen, (220, 20, 60), circle_pos, int(current_radius))
        score_text = font.render(f'Score: {score}', True, (0, 0, 0))
        timer_text = font.render(f'Time: {int(time_left)}s', True, (0, 0, 0))
        screen.blit(score_text, (50, 50))
        screen.blit(timer_text, (SCREEN_WIDTH - timer_text.get_width() - 50, 50))

    elif game_state == STATE_GAME_OVER:
        overlay = pygame.Surface((SCREEN_WIDTH, SCREEN_HEIGHT), pygame.SRCALPHA)
        overlay.fill((0, 0, 0, 180))
        screen.blit(overlay, (0, 0))

        game_over_text = big_font.render("GAME OVER", True, (255, 255, 255))
        final_score_text = font.render(f'Final Score: {score}', True, (255, 255, 255))
        restart_text = font.render("Press 'R' to Return to Menu", True, (200, 200, 255))

        screen.blit(game_over_text, (SCREEN_WIDTH // 2 - game_over_text.get_width() // 2, SCREEN_HEIGHT // 2 - 80))
        screen.blit(final_score_text, (SCREEN_WIDTH // 2 - final_score_text.get_width() // 2, SCREEN_HEIGHT // 2))
        screen.blit(restart_text, (SCREEN_WIDTH // 2 - restart_text.get_width() // 2, SCREEN_HEIGHT // 2 + 70))

    pygame.display.flip()

pygame.quit()
sys.exit()
