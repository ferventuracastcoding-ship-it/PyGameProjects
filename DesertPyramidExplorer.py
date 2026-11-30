import pygame
import random
import sys

# ==========================================================
# DESERT PYRAMID EXPLORER
# ==========================================================

pygame.init()

# ==========================================================
# SCREEN
# ==========================================================

WIDTH = 1000
HEIGHT = 700

screen = pygame.display.set_mode((WIDTH, HEIGHT))
pygame.display.set_caption("Desert Pyramid Explorer")

clock = pygame.time.Clock()

# ==========================================================
# COLORS
# ==========================================================

BLACK = (10, 8, 5)
DARK_BROWN = (55, 35, 15)
BROWN = (110, 70, 30)
SAND = (210, 175, 100)
LIGHT_SAND = (240, 210, 140)
GOLD = (255, 210, 40)
WHITE = (255, 255, 255)
RED = (220, 50, 50)
GREEN = (60, 220, 90)
BLUE = (60, 150, 255)
PURPLE = (170, 80, 220)
GRAY = (100, 100, 100)

# ==========================================================
# FONTS
# ==========================================================

font = pygame.font.Font(None, 32)
small_font = pygame.font.Font(None, 24)
large_font = pygame.font.Font(None, 70)

# ==========================================================
# TILE SETTINGS
# ==========================================================

TILE = 40

MAP_WIDTH = 20
MAP_HEIGHT = 15

MAP_X = 100
MAP_Y = 50

# ==========================================================
# PLAYER
# ==========================================================

player = pygame.Rect(
    MAP_X + TILE,
    MAP_Y + TILE,
    28,
    28
)

player_speed = 4

health = 100
score = 0
level = 1

# ==========================================================
# GAME STATE
# ==========================================================

game_over = False
victory = False

treasures = []
traps = []
enemies = []
walls = []
exit_rect = None

# ==========================================================
# PYRAMID MAP
# ==========================================================

# # = wall
# . = floor
# T = treasure
# X = trap
# E = exit
# P = player
#
# The pyramid interior is represented by a maze.

BASE_MAP = [
    "####################",
    "#P.................#",
    "#.######.#########.#",
    "#......#.#.........#",
    "######.#.#.#########",
    "#......#.#.........#",
    "#.######.#########.#",
    "#..................#",
    "#.###########.######",
    "#.#...........#....#",
    "#.#.###########.##.#",
    "#.#...............#.#",
    "#.#################.#",
    "#.................E.#",
    "####################"
]

# ==========================================================
# BUILD MAP
# ==========================================================

def build_map():

    global player
    global exit_rect

    walls.clear()
    treasures.clear()
    traps.clear()
    enemies.clear()

    for row in range(MAP_HEIGHT):

        for col in range(MAP_WIDTH):

            character = BASE_MAP[row][col]

            x = MAP_X + col * TILE
            y = MAP_Y + row * TILE

            tile = pygame.Rect(
                x,
                y,
                TILE,
                TILE
            )

            if character == "#":

                walls.append(tile)

            elif character == "P":

                player.x = x + 6
                player.y = y + 6

            elif character == "E":

                exit_rect = pygame.Rect(
                    x + 5,
                    y + 5,
                    TILE - 10,
                    TILE - 10
                )

    # Random treasures

    floor_tiles = []

    for row in range(MAP_HEIGHT):

        for col in range(MAP_WIDTH):

            x = MAP_X + col * TILE
            y = MAP_Y + row * TILE

            tile = pygame.Rect(
                x + 6,
                y + 6,
                TILE - 12,
                TILE - 12
            )

            blocked = False

            for wall in walls:

                if tile.colliderect(wall):

                    blocked = True
                    break

            if not blocked:

                floor_tiles.append(tile)

    # Create treasures

    random.shuffle(floor_tiles)

    for i in range(min(10, len(floor_tiles))):

        treasures.append(floor_tiles[i])

    # Create traps

    remaining = floor_tiles[10:]

    random.shuffle(remaining)

    for i in range(min(8, len(remaining))):

        traps.append(remaining[i])

    # Create enemies

    remaining = floor_tiles[18:]

    random.shuffle(remaining)

    for i in range(min(4, len(remaining))):

        enemy = pygame.Rect(
            remaining[i].x,
            remaining[i].y,
            26,
            26
        )

        enemies.append(enemy)


# ==========================================================
# DRAW PYRAMID
# ==========================================================

def draw_map():

    # Desert background

    screen.fill((230, 190, 110))

    # Pyramid entrance area

    pygame.draw.rect(
        screen,
        BROWN,
        (
            MAP_X - 20,
            MAP_Y - 20,
            MAP_WIDTH * TILE + 40,
            MAP_HEIGHT * TILE + 40
        )
    )

    # Floor

    pygame.draw.rect(
        screen,
        DARK_BROWN,
        (
            MAP_X,
            MAP_Y,
            MAP_WIDTH * TILE,
            MAP_HEIGHT * TILE
        )
    )

    # Walls

    for wall in walls:

        pygame.draw.rect(
            screen,
            SAND,
            wall
        )

        pygame.draw.rect(
            screen,
            BROWN,
            wall,
            2
        )

    # Exit

    if exit_rect:

        pygame.draw.rect(
            screen,
            GREEN,
            exit_rect
        )

        pygame.draw.rect(
            screen,
            WHITE,
            exit_rect,
            2
        )


# ==========================================================
# DRAW TREASURES
# ==========================================================

def draw_treasures():

    for treasure in treasures:

        # Treasure chest

        pygame.draw.rect(
            screen,
            GOLD,
            treasure
        )

        pygame.draw.rect(
            screen,
            BROWN,
            treasure,
            2
        )

        # Lock

        pygame.draw.rect(
            screen,
            BLACK,
            (
                treasure.centerx - 3,
                treasure.centery - 3,
                6,
                6
            )
        )


# ==========================================================
# DRAW TRAPS
# ==========================================================

def draw_traps():

    for trap in traps:

        # Spikes

        points = [
            (trap.left, trap.bottom),
            (trap.centerx, trap.top),
            (trap.right, trap.bottom)
        ]

        pygame.draw.polygon(
            screen,
            RED,
            points
        )


# ==========================================================
# DRAW ENEMIES
# ==========================================================

def draw_enemies():

    for enemy in enemies:

        pygame.draw.circle(
            screen,
            PURPLE,
            enemy.center,
            13
        )

        # Eyes

        pygame.draw.circle(
            screen,
            WHITE,
            (enemy.centerx - 5, enemy.centery - 3),
            3
        )

        pygame.draw.circle(
            screen,
            WHITE,
            (enemy.centerx + 5, enemy.centery - 3),
            3
        )


# ==========================================================
# DRAW PLAYER
# ==========================================================

def draw_player():

    # Body

    pygame.draw.rect(
        screen,
        BLUE,
        player
    )

    # Head

    pygame.draw.circle(
        screen,
        LIGHT_SAND,
        (
            player.centerx,
            player.top - 3
        ),
        9
    )

    # Backpack

    pygame.draw.rect(
        screen,
        BROWN,
        (
            player.left - 5,
            player.y + 5,
            5,
            17
        )
    )


# ==========================================================
# COLLISION WITH WALLS
# ==========================================================

def move_player(dx, dy):

    # Horizontal movement

    player.x += dx

    for wall in walls:

        if player.colliderect(wall):

            if dx > 0:
                player.right = wall.left

            elif dx < 0:
                player.left = wall.right

    # Vertical movement

    player.y += dy

    for wall in walls:

        if player.colliderect(wall):

            if dy > 0:
                player.bottom = wall.top

            elif dy < 0:
                player.top = wall.bottom


# ==========================================================
# TREASURE COLLECTION
# ==========================================================

def collect_treasures():

    global score

    for treasure in treasures[:]:

        if player.colliderect(treasure):

            treasures.remove(treasure)

            score += 100


# ==========================================================
# TRAP COLLISION
# ==========================================================

def check_traps():

    global health

    for trap in traps[:]:

        if player.colliderect(trap):

            health -= 1

            # Remove trap after activation

            traps.remove(trap)


# ==========================================================
# ENEMY MOVEMENT
# ==========================================================

def move_enemies():

    for enemy in enemies:

        dx = player.centerx - enemy.centerx
        dy = player.centery - enemy.centery

        distance = max(
            1,
            (dx * dx + dy * dy) ** 0.5
        )

        speed = 1

        enemy.x += int(dx / distance * speed)
        enemy.y += int(dy / distance * speed)

        # Stop enemy inside walls

        for wall in walls:

            if enemy.colliderect(wall):

                if dx > 0:
                    enemy.right = wall.left

                else:
                    enemy.left = wall.right

                if dy > 0:
                    enemy.bottom = wall.top

                else:
                    enemy.top = wall.bottom


# ==========================================================
# ENEMY DAMAGE
# ==========================================================

def check_enemy_damage():

    global health

    for enemy in enemies:

        if player.colliderect(enemy):

            health -= 1


# ==========================================================
# CHECK EXIT
# ==========================================================

def check_exit():

    global victory

    if exit_rect and player.colliderect(exit_rect):

        if len(treasures) == 0:

            victory = True


# ==========================================================
# HUD
# ==========================================================

def draw_hud():

    # Top information bar

    pygame.draw.rect(
        screen,
        BLACK,
        (0, 0, WIDTH, 40)
    )

    score_text = font.render(
        f"Score: {score}",
        True,
        GOLD
    )

    health_text = font.render(
        f"Health: {health}",
        True,
        RED
    )

    treasure_text = font.render(
        f"Treasures: {len(treasures)}",
        True,
        WHITE
    )

    level_text = font.render(
        f"Level: {level}",
        True,
        GREEN
    )

    screen.blit(
        score_text,
        (20, 8)
    )

    screen.blit(
        health_text,
        (180, 8)
    )

    screen.blit(
        treasure_text,
        (350, 8)
    )

    screen.blit(
        level_text,
        (550, 8)
    )

    instructions = small_font.render(
        "WASD / Arrow Keys = Move",
        True,
        BLACK
    )

    screen.blit(
        instructions,
        (700, 10)
    )


# ==========================================================
# VICTORY SCREEN
# ==========================================================

def draw_victory():

    overlay = pygame.Surface(
        (WIDTH, HEIGHT)
    )

    overlay.set_alpha(190)
    overlay.fill(BLACK)

    screen.blit(
        overlay,
        (0, 0)
    )

    title = large_font.render(
        "PYRAMID ESCAPED!",
        True,
        GOLD
    )

    message = font.render(
        "You collected every treasure.",
        True,
        WHITE
    )

    restart = font.render(
        "Press R to explore again.",
        True,
        GREEN
    )

    screen.blit(
        title,
        (
            WIDTH // 2 - title.get_width() // 2,
            HEIGHT // 2 - 100
        )
    )

    screen.blit(
        message,
        (
            WIDTH // 2 - message.get_width() // 2,
            HEIGHT // 2
        )
    )

    screen.blit(
        restart,
        (
            WIDTH // 2 - restart.get_width() // 2,
            HEIGHT // 2 + 50
        )
    )


# ==========================================================
# GAME OVER SCREEN
# ==========================================================

def draw_game_over():

    overlay = pygame.Surface(
        (WIDTH, HEIGHT)
    )

    overlay.set_alpha(190)
    overlay.fill(BLACK)

    screen.blit(
        overlay,
        (0, 0)
    )

    title = large_font.render(
        "EXPLORER LOST",
        True,
        RED
    )

    score_text = font.render(
        f"Final Score: {score}",
        True,
        GOLD
    )

    restart = font.render(
        "Press R to restart.",
        True,
        WHITE
    )

    screen.blit(
        title,
        (
            WIDTH // 2 - title.get_width() // 2,
            HEIGHT // 2 - 100
        )
    )

    screen.blit(
        score_text,
        (
            WIDTH // 2 - score_text.get_width() // 2,
            HEIGHT // 2
        )
    )

    screen.blit(
        restart,
        (
            WIDTH // 2 - restart.get_width() // 2,
            HEIGHT // 2 + 50
        )
    )


# ==========================================================
# RESET GAME
# ==========================================================

def reset_game():

    global health
    global score
    global level
    global game_over
    global victory

    health = 100
    score = 0
    level = 1

    game_over = False
    victory = False

    build_map()


# ==========================================================
# INITIALIZE MAP
# ==========================================================

build_map()


# ==========================================================
# MAIN GAME LOOP
# ==========================================================

running = True

while running:

    # 60 FPS

    clock.tick(60)

    # ------------------------------------------------------
    # EVENTS
    # ------------------------------------------------------

    for event in pygame.event.get():

        if event.type == pygame.QUIT:

            running = False

        if event.type == pygame.KEYDOWN:

            if event.key == pygame.K_r:

                if game_over or victory:

                    reset_game()

    # ------------------------------------------------------
    # GAMEPLAY
    # ------------------------------------------------------

    if not game_over and not victory:

        keys = pygame.key.get_pressed()

        dx = 0
        dy = 0

        # WASD controls

        if keys[pygame.K_a] or keys[pygame.K_LEFT]:

            dx = -player_speed

        if keys[pygame.K_d] or keys[pygame.K_RIGHT]:

            dx = player_speed

        if keys[pygame.K_w] or keys[pygame.K_UP]:

            dy = -player_speed

        if keys[pygame.K_s] or keys[pygame.K_DOWN]:

            dy = player_speed

        # Move player

        move_player(dx, dy)

        # Collect treasures

        collect_treasures()

        # Check traps

        check_traps()

        # Move enemies

        move_enemies()

        # Enemy damage

        check_enemy_damage()

        # Check exit

        check_exit()

        # Check health

        if health <= 0:

            game_over = True

    # ------------------------------------------------------
    # DRAW
    # ------------------------------------------------------

    draw_map()

    draw_traps()

    draw_treasures()

    draw_enemies()

    draw_player()

    draw_hud()

    # ------------------------------------------------------
    # GAME OVER
    # ------------------------------------------------------

    if game_over:

        draw_game_over()

    # ------------------------------------------------------
    # VICTORY
    # ------------------------------------------------------

    if victory:

        draw_victory()

    pygame.display.flip()


# ==========================================================
# EXIT
# ==========================================================

pygame.quit()
sys.exit()
