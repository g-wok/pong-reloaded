import pygame
import sys

# --- Config ---
WIDTH, HEIGHT = 900, 500
FPS = 60
PADDLE_W, PADDLE_H = 12, 90
BALL_SIZE = 14
PADDLE_SPEED = 6
BALL_SPEED_X, BALL_SPEED_Y = 5, 4

pygame.init()
screen = pygame.display.set_mode((WIDTH, HEIGHT))
pygame.display.set_caption("Pong Reloaded")
clock = pygame.time.Clock()
font = pygame.font.SysFont(None, 48)

# --- Game objects ---
left_paddle = pygame.Rect(30, HEIGHT//2 - PADDLE_H//2, PADDLE_W, PADDLE_H)
right_paddle = pygame.Rect(WIDTH-42, HEIGHT//2 - PADDLE_H//2, PADDLE_W, PADDLE_H)
ball = pygame.Rect(WIDTH//2 - BALL_SIZE//2, HEIGHT//2 - BALL_SIZE//2, BALL_SIZE, BALL_SIZE)

ball_vx, ball_vy = BALL_SPEED_X, BALL_SPEED_Y
left_score = 0
right_score = 0

def reset_ball():
    global ball_vx, ball_vy
    ball.center = (WIDTH//2, HEIGHT//2)
    ball_vx *= -1  # send it toward the scorer
    ball_vy = BALL_SPEED_Y if ball_vy > 0 else -BALL_SPEED_Y

# --- Main loop ---
while True:
    clock.tick(FPS)

    for event in pygame.event.get():
        if event.type == pygame.QUIT:
            pygame.quit()
            sys.exit()

    # --- Input ---
    keys = pygame.key.get_pressed()
    if keys[pygame.K_w] and left_paddle.top > 0:
        left_paddle.y -= PADDLE_SPEED
    if keys[pygame.K_s] and left_paddle.bottom < HEIGHT:
        left_paddle.y += PADDLE_SPEED

    if keys[pygame.K_UP] and right_paddle.top > 0:
        right_paddle.y -= PADDLE_SPEED
    if keys[pygame.K_DOWN] and right_paddle.bottom < HEIGHT:
        right_paddle.y += PADDLE_SPEED

    # --- Ball movement ---
    ball.x += ball_vx
    ball.y += ball_vy

    if ball.top <= 0 or ball.bottom >= HEIGHT:
        ball_vy *= -1

    if ball.colliderect(left_paddle) and ball_vx < 0:
        ball_vx *= -1
    if ball.colliderect(right_paddle) and ball_vx > 0:
        ball_vx *= -1

    # --- Scoring ---
    if ball.left <= 0:
        right_score += 1
        reset_ball()
    if ball.right >= WIDTH:
        left_score += 1
        reset_ball()

    # --- Draw ---
    screen.fill((10, 10, 14))
    pygame.draw.line(screen, (80, 80, 90), (WIDTH//2, 0), (WIDTH//2, HEIGHT), 2)

    pygame.draw.rect(screen, (230, 230, 235), left_paddle)
    pygame.draw.rect(screen, (230, 230, 235), right_paddle)
    pygame.draw.ellipse(screen, (230, 230, 235), ball)

    score_text = font.render(f"{left_score}   {right_score}", True, (230, 230, 235))
    screen.blit(score_text, (WIDTH//2 - score_text.get_width()//2, 20))

    pygame.display.flip()
