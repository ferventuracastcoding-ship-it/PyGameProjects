import pygame
import random
import sys

# --------------------------------------------------
# INITIALIZE PYGAME
# --------------------------------------------------

pygame.init()

# --------------------------------------------------
# SCREEN SETTINGS
# --------------------------------------------------

WIDTH = 900
HEIGHT = 700

screen = pygame.display.set_mode((WIDTH, HEIGHT))
pygame.display.set_caption("Alien Invaders")

clock = pygame.time.Clock()

# --------------------------------------------------
# COLORS
# --------------------------------------------------

BLACK = (5, 5, 15)
WHITE = (255, 255, 255)
GREEN = (50, 255, 100)
RED = (255, 70, 70)
BLUE = (60, 150, 255)
YELLOW = (255, 220, 50)
PURPLE = (180, 80, 255)
CYAN = (50, 240, 255)

# --------------------------------------------------
# FONTS
# --------------------------------------------------

font = pygame.font.Font(None, 36)
large_font = pygame.font.Font(None, 72)

# --------------------------------------------------
# PLAYER
# --------------------------------------------------

player_width = 60
player_height = 30

player = pygame.Rect(
    WIDTH // 2 - player_width // 2,
    HEIGHT - 70,
    player_width,
    player_height
)

player_speed = 7

# --------------------------------------------------
# PLAYER BULLETS
# --------------------------------------------------

player_bullets = []

bullet_width = 5
bullet_height = 15
bullet_speed = 9

# --------------------------------------------------
# ALIENS
# --------------------------------------------------

aliens = []

alien_width = 45
alien_height = 30

alien_rows = 5
alien_columns = 10

alien_speed = 1
alien_direction = 1

# --------------------------------------------------
# ENEMY BULLETS
# --------------------------------------------------

enemy_bullets = []

enemy_bullet_speed = 5

# --------------------------------------------------
# GAME VARIABLES
# --------------------------------------------------

score = 0
lives = 3
level = 1

game_over = False

shoot_cooldown = 0


# --------------------------------------------------
# CREATE ALIEN FORMATION
# --------------------------------------------------

def create_aliens():

    global aliens

    aliens = []

    start_x = 100
    start_y = 80

    spacing_x = 65
    spacing_y = 50

    for row in range(alien_rows):

        for column in range(alien_columns):

            x = start_x + column * spacing_x
            y = start_y + row * spacing_y

            alien = pygame.Rect(
                x,
                y,
                alien_width,
                alien_height
            )

            aliens.append(alien)


# --------------------------------------------------
# DRAW PLAYER
# --------------------------------------------------

def draw_player():

    # Main ship
    pygame.draw.rect(
        screen,
        GREEN,
        player
    )

    # Ship cockpit
    cockpit = pygame.Rect(
        player.centerx - 10,
        player.y - 10,
        20,
        10
    )

    pygame.draw.rect(
        screen,
        CYAN,
        cockpit
    )

    # Ship wings
    pygame.draw.polygon(
        screen,
        GREEN,
        [
            (player.left, player.bottom),
            (player.left - 15, player.bottom + 10),
            (player.left + 15, player.bottom)
        ]
    )

    pygame.draw.polygon(
        screen,
        GREEN,
        [
            (player.right, player.bottom),
            (player.right + 15, player.bottom + 10),
            (player.right - 15, player.bottom)
        ]
    )


# --------------------------------------------------
# DRAW ALIENS
# --------------------------------------------------

def draw_aliens():

    for alien in aliens:

        # Alien body
        pygame.draw.rect(
            screen,
            PURPLE,
            alien
        )

        # Alien eyes
        pygame.draw.rect(
            screen,
            BLACK,
            (alien.x + 8, alien.y + 7, 7, 7)
        )

        pygame.draw.rect(
            screen,
            BLACK,
            (alien.x + 30, alien.y + 7, 7, 7)
        )

        # Alien legs
        pygame.draw.rect(
            screen,
            PURPLE,
            (alien.x + 5, alien.bottom, 8, 8)
        )

        pygame.draw.rect(
            screen,
            PURPLE,
            (alien.right - 13, alien.bottom, 8, 8)
        )


# --------------------------------------------------
# DRAW BULLETS
# --------------------------------------------------

def draw_bullets():

    for bullet in player_bullets:

        pygame.draw.rect(
            screen,
            YELLOW,
            bullet
        )

    for bullet in enemy_bullets:

        pygame.draw.rect(
            screen,
            RED,
            bullet
        )


# --------------------------------------------------
# MOVE PLAYER
# --------------------------------------------------

def move_player(keys):

    if keys[pygame.K_LEFT] or keys[pygame.K_a]:

        player.x -= player_speed

    if keys[pygame.K_RIGHT] or keys[pygame.K_d]:

        player.x += player_speed

    # Keep player inside screen

    if player.left < 0:
        player.left = 0

    if player.right > WIDTH:
        player.right = WIDTH


# --------------------------------------------------
# SHOOT PLAYER BULLET
# --------------------------------------------------

def shoot():

    bullet = pygame.Rect(
        player.centerx - bullet_width // 2,
        player.top - bullet_height,
        bullet_width,
        bullet_height
    )

    player_bullets.append(bullet)


# --------------------------------------------------
# MOVE PLAYER BULLETS
# --------------------------------------------------

def move_player_bullets():

    for bullet in player_bullets[:]:

        bullet.y -= bullet_speed

        if bullet.bottom < 0:

            player_bullets.remove(bullet)


# --------------------------------------------------
# MOVE ALIENS
# --------------------------------------------------

def move_aliens():

    global alien_direction

    move_down = False

    # Move entire formation horizontally

    for alien in aliens:

        alien.x += alien_speed * alien_direction

        if alien.right >= WIDTH or alien.left <= 0:

            move_down = True

    # Change direction when edge is reached

    if move_down:

        alien_direction *= -1

        for alien in aliens:

            alien.y += 20


# --------------------------------------------------
# ENEMY SHOOTING
# --------------------------------------------------

def enemy_shoot():

    if len(aliens) == 0:
        return

    # Random alien shoots

    shooter = random.choice(aliens)

    bullet = pygame.Rect(
        shooter.centerx - 3,
        shooter.bottom,
        6,
        14
    )

    enemy_bullets.append(bullet)


# --------------------------------------------------
# MOVE ENEMY BULLETS
# --------------------------------------------------

def move_enemy_bullets():

    for bullet in enemy_bullets[:]:

        bullet.y += enemy_bullet_speed

        if bullet.top > HEIGHT:

            enemy_bullets.remove(bullet)


# --------------------------------------------------
# PLAYER BULLET COLLISIONS
# --------------------------------------------------

def check_player_bullet_collisions():

    global score

    for bullet in player_bullets[:]:

        for alien in aliens[:]:

            if bullet.colliderect(alien):

                if bullet in player_bullets:

                    player_bullets.remove(bullet)

                if alien in aliens:

                    aliens.remove(alien)

                score += 10

                break


# --------------------------------------------------
# ENEMY BULLET COLLISIONS
# --------------------------------------------------

def check_enemy_bullet_collisions():

    global lives
    global game_over

    for bullet in enemy_bullets[:]:

        if bullet.colliderect(player):

            enemy_bullets.remove(bullet)

            lives -= 1

            if lives <= 0:

                game_over = True


# --------------------------------------------------
# CHECK ALIEN COLLISION WITH PLAYER
# --------------------------------------------------

def check_alien_attack():

    global game_over

    for alien in aliens:

        if alien.colliderect(player):

            game_over = True

        # Aliens reaching the bottom

        if alien.bottom >= HEIGHT - 100:

            game_over = True


# --------------------------------------------------
# LEVEL SYSTEM
# --------------------------------------------------

def check_level():

    global level
    global alien_speed
    global alien_direction

    if len(aliens) == 0:

        level += 1

        alien_speed += 0.5

        alien_direction = 1

        create_aliens()


# --------------------------------------------------
# DRAW HUD
# --------------------------------------------------

def draw_hud():

    score_text = font.render(
        f"Score: {score}",
        True,
        WHITE
    )

    lives_text = font.render(
        f"Lives: {lives}",
        True,
        GREEN
    )

    level_text = font.render(
        f"Level: {level}",
        True,
        CYAN
    )

    screen.blit(
        score_text,
        (20, 20)
    )

    screen.blit(
        lives_text,
        (WIDTH // 2 - 50, 20)
    )

    screen.blit(
        level_text,
        (WIDTH - 130, 20)
    )


# --------------------------------------------------
# DRAW STARS
# --------------------------------------------------

stars = []

for i in range(100):

    x = random.randint(0, WIDTH)
    y = random.randint(0, HEIGHT)

    stars.append((x, y))


def draw_stars():

    for x, y in stars:

        pygame.draw.circle(
            screen,
            WHITE,
            (x, y),
            1
        )


# --------------------------------------------------
# GAME OVER SCREEN
# --------------------------------------------------

def draw_game_over():

    overlay = pygame.Surface(
        (WIDTH, HEIGHT)
    )

    overlay.set_alpha(180)
    overlay.fill(BLACK)

    screen.blit(
        overlay,
        (0, 0)
    )

    text = large_font.render(
        "ALIEN INVASION",
        True,
        RED
    )

    restart = font.render(
        "Press R to restart",
        True,
        WHITE
    )

    final_score = font.render(
        f"Final Score: {score}",
        True,
        YELLOW
    )

    screen.blit(
        text,
        (
            WIDTH // 2 - text.get_width() // 2,
            HEIGHT // 2 - 100
        )
    )

    screen.blit(
        final_score,
        (
            WIDTH // 2 - final_score.get_width() // 2,
            HEIGHT // 2
        )
    )

    screen.blit(
        restart,
        (
            WIDTH // 2 - restart.get_width() // 2,
            HEIGHT // 2 + 60
        )
    )


# --------------------------------------------------
# RESET GAME
# --------------------------------------------------

def reset_game():

    global score
    global lives
    global level
    global alien_speed
    global alien_direction
    global game_over

    score = 0
    lives = 3
    level = 1

    alien_speed = 1
    alien_direction = 1

    player.x = WIDTH // 2 - player_width // 2

    player_bullets.clear()
    enemy_bullets.clear()

    create_aliens()

    game_over = False


# --------------------------------------------------
# CREATE FIRST ALIENS
# --------------------------------------------------

create_aliens()


# --------------------------------------------------
# MAIN GAME LOOP
# --------------------------------------------------

running = True

while running:

    clock.tick(60)

    # ------------------------------------------------
    # EVENTS
    # ------------------------------------------------

    for event in pygame.event.get():

        if event.type == pygame.QUIT:

            running = False

        # Shoot with SPACE

        if event.type == pygame.KEYDOWN:

            if event.key == pygame.K_SPACE:

                if not game_over and shoot_cooldown <= 0:

                    shoot()

                    shoot_cooldown = 15

            # Restart game

            if event.key == pygame.K_r:

                if game_over:

                    reset_game()

    # ------------------------------------------------
    # GAME LOGIC
    # ------------------------------------------------

    if not game_over:

        keys = pygame.key.get_pressed()

        move_player(keys)

        move_player_bullets()

        move_aliens()

        move_enemy_bullets()

        check_player_bullet_collisions()

        check_enemy_bullet_collisions()

        check_alien_attack()

        check_level()

        # Reduce shooting cooldown

        if shoot_cooldown > 0:

            shoot_cooldown -= 1

        # Random enemy shooting

        if random.randint(1, 50) == 1:

            enemy_shoot()

    # ------------------------------------------------
    # DRAW EVERYTHING
    # ------------------------------------------------

    screen.fill(BLACK)

    draw_stars()

    draw_player()

    draw_aliens()

    draw_bullets()

    draw_hud()

    if game_over:

        draw_game_over()

    pygame.display.flip()


# --------------------------------------------------
# QUIT
# --------------------------------------------------

pygame.quit()
sys.exit()
