import pygame

pygame.init()

#Screen Setup
WIDTH = 800
HEIGHT = 600

screen = pygame.display.set_mode((800, 600))
pygame.display.set_caption("My First Game")

clock = pygame.time.Clock()

#Colors
BLACK = (0, 0, 0)
WHITE = (255, 255, 255)

#Fonts
font = pygame.font.Font(None, 36)
large_font = pygame.font.Font(None, 72)

#--Player Settings--

#Player Size
player_width = 40
player_height = 40

#Player's initial position when the game starts
player_x = WIDTH // 2 - player_width // 2
player_y = HEIGHT - 80

#Player's movement speed and lives
player_speed = 6
player_lives = 3

#Lasers shooting out of the player's spaceship
lasers = []

laser_width = 6
laser_height = 15
laser_speed = 9

#Enemies
enemies = []

enemy_width = 45
enemy_height = 35
enemy_speed = 3

enemy_moves_right = 1
enemy_moves_left = -1

#Boss
boss_width = 150
boss_height = 100
boss_speed = 2
boss_max_health = 20

#Lasers shooting out of the enemies' spaceships
enemy_lasers = []

enemy_laser_width = 6
enemy_laser_height = 15
enemy_laser_speed = 9

enemy_shoot_delay = 1000
boss_shoot_delay = 500
last_enemy_shot = pygame.time.get_ticks()

#Game variables
score = 0
level = 1
level_started = False
game_over = False
game_won = False

"""Draws the player's spaceship"""
def draw_player(x, y):
    points = [
        (x + player_width // 2, y),
        (x, y + player_height),
        (x + player_width, y + player_height),
    ]

    pygame.draw.polygon(screen, WHITE, points)

"""Draws an enemy spaceship."""
def draw_enemy(x, y):
    points = [
        (x, y),
        (x + enemy_width, y),
        (x + enemy_width // 2, y + enemy_height),
    ]

    pygame.draw.polygon(screen, WHITE, points)

"""Draws the boss spaceship."""
def draw_boss(x, y):
    points = [
        (x, y),
        (x + boss_width, y),
        (x + boss_width // 2, y + boss_height)
    ]

    pygame.draw.polygon(screen, WHITE, points)

"""Draws the player's laser."""
def draw_laser(x, y):
    pygame.draw.rect(
        screen,
        WHITE,
        (x, y, laser_width, laser_height)
    )

"""Draws an enemy's laser."""
def draw_enemy_laser(x, y):
    pygame.draw.rect(
        screen,
        WHITE,
        (x, y, laser_width, laser_height)
    )

"""Resets all game variables."""
def reset_game():

    global player_x
    global player_y
    global player_lives
    global score
    global lasers
    global enemies
    global enemy_lasers
    global enemy_speed
    global enemy_moves_right
    global enemy_moves_left
    global level
    global level_started
    global game_over
    global game_won

    player_x = WIDTH // 2 - player_width // 2
    player_y = HEIGHT - 80

    player_lives = 3
    score = 0

    lasers = []
    enemies.clear()
    enemy_lasers.clear()

    game_over = False
    game_won = False

    level = 1
    level_started = False

#--Main Game Loop--

running = True

while running:

    #Get the current game time
    current_time = pygame.time.get_ticks()

    #Events
    for event in pygame.event.get():
        if event.type == pygame.QUIT:
            running = False

        if event.type == pygame.KEYDOWN:

            #Fire laser
            if event.key == pygame.K_SPACE and not game_over:
                laser_x = (
                        player_x
                        + player_width // 2
                        - laser_width // 2
                )

                laser_y = player_y

                lasers.append(
                    pygame.Rect(
                        laser_x,
                        laser_y,
                        laser_width,
                        laser_height
                    )
                )

            #Restart game
            if event.key == pygame.K_r and game_over:
                reset_game()

            #Replay game
            if event.key == pygame.K_p and game_won:
                reset_game()

    #Player movement
    keys = pygame.key.get_pressed()

    #Everything that happens while the game is playing
    if not game_over:

        #Player moves left
        if keys[pygame.K_LEFT] or keys[pygame.K_a]:
            player_x -= player_speed

        #Player moves right
        if keys[pygame.K_RIGHT] or keys[pygame.K_d]:
            player_x += player_speed

        #Keep player on screen
        player_x = max(
            0,
            min(WIDTH - player_width, player_x)
        )

        player_y = max(
            0,
            min(HEIGHT - player_height, player_y)
        )

        #Spawn a set number of enemies per level
        if not level_started:

            #Spawn Level 1 enemies
            if level == 1:
                enemy1_x = 20
                enemy1_y = 60
                enemy2_x = WIDTH - enemy_width - 20
                enemy2_y = 60

                enemy1 = pygame.Rect(
                    enemy1_x,
                    enemy1_y,
                    enemy_width,
                    enemy_height
                )

                enemy2 = pygame.Rect(
                    enemy2_x,
                    enemy2_y,
                    enemy_width,
                    enemy_height
                )

                enemies.append(enemy1)
                enemies.append(enemy2)

                level_started = True

                pass

            #Spawn Level 2 enemies
            elif level == 2:
                enemy1_x = 240
                enemy1_y = 100
                enemy2_x = WIDTH - enemy_width - 240
                enemy2_y = 100
                enemy3_x = 380
                enemy3_y = 200

                enemy1 = pygame.Rect(
                    enemy1_x,
                    enemy1_y,
                    enemy_width,
                    enemy_height
                )

                enemy2 = pygame.Rect(
                    enemy2_x,
                    enemy2_y,
                    enemy_width,
                    enemy_height
                )

                enemy3 = pygame.Rect(
                    enemy3_x,
                    enemy3_y,
                    enemy_width,
                    enemy_height
                )

                enemies.append(enemy1)
                enemies.append(enemy2)
                enemies.append(enemy3)

                level_started = True

                pass

            #Spawn Level 3 enemies
            elif level == 3:
                enemy1_x = 20
                enemy1_y = 60
                enemy2_x = WIDTH - enemy_width - 20
                enemy2_y = 160

                enemy1 = {
                "rect": pygame.Rect(
                    enemy1_x,
                    enemy1_y,
                    enemy_width,
                    enemy_height
                ),
                "direction": 1
                }

                enemy2 = {
                "rect": pygame.Rect(
                    enemy2_x,
                    enemy2_y,
                    enemy_width,
                    enemy_height
                ),
                "direction": -1
                }

                enemies.append(enemy1)
                enemies.append(enemy2)

                level_started = True

                pass

            #Spawn Level 4 enemies
            elif level == 4:
                enemy1 = {
                    "rect": pygame.Rect(
                        20,
                        20,
                        enemy_width,
                        enemy_height
                    ),
                    "x_direction": 1,
                    "y_direction": 1
                }

                enemy2 = {
                    "rect": pygame.Rect(
                        WIDTH - enemy_width - 20,
                        20,
                        enemy_width,
                        enemy_height
                    ),
                    "x_direction": -1,
                    "y_direction": 1
                }

                enemies.append(enemy1)
                enemies.append(enemy2)

                level_started = True

                pass

            #Spawn Level 5 boss
            elif level == 5:
                boss = {
                    "rect": pygame.Rect(
                        WIDTH // 2 - boss_width // 2,
                        100,
                        boss_width,
                        boss_height
                    ),
                    "health": boss_max_health,
                    "direction": 1
                }

                enemies.append(boss)

                level_started = True

                pass

        #Level 1 ends and Level 2 starts
        if level == 1 and level_started and len(enemies) == 0:
            level = 2
            level_started = False

        #Level 2 ends and Level 3 starts
        if level == 2 and level_started and len(enemies) == 0:
            level = 3
            level_started = False

        #Level 3 ends and Level 4 starts
        if level == 3 and level_started and len(enemies) == 0:
            level = 4
            level_started = False

        #Level 4 ends and Level 5 starts
        if level == 4 and level_started and len(enemies) == 0:
            level = 5
            level_started = False

        #Level 5 ends and the game is won
        if level == 5 and level_started and len(enemies) == 0:
            game_won = True

        #Level 1 enemies shoot lasers
        if level == 1 and current_time - last_enemy_shot >= enemy_shoot_delay:
            for enemy in enemies:
                enemy_laser_x = enemy.centerx - enemy_laser_height // 2
                enemy_laser_y = enemy.bottom

                enemy_laser = pygame.Rect(
                    enemy_laser_x,
                    enemy_laser_y,
                    enemy_laser_width,
                    enemy_laser_height
                )

                enemy_lasers.append(enemy_laser)

            last_enemy_shot = current_time

        #Level 2 enemies shoot lasers
        if level == 2 and current_time - last_enemy_shot >= enemy_shoot_delay:
            for enemy in enemies:
                enemy_laser_x = enemy.centerx - enemy_laser_height // 2
                enemy_laser_y = enemy.bottom

                enemy_laser = pygame.Rect(
                    enemy_laser_x,
                    enemy_laser_y,
                    enemy_laser_width,
                    enemy_laser_height
                )

                enemy_lasers.append(enemy_laser)

            last_enemy_shot = current_time

        #Level 3 enemies shoot lasers
        if level == 3 and current_time - last_enemy_shot >= enemy_shoot_delay:
            for enemy in enemies:
                enemy_rect = enemy["rect"]

                laser_x = (
                        enemy_rect.centerx
                        - enemy_laser_width // 2
                )

                laser_y = enemy_rect.bottom

                enemy_laser = pygame.Rect(
                    laser_x,
                    laser_y,
                    enemy_laser_width,
                    enemy_laser_height
                )

                enemy_lasers.append(enemy_laser)

            last_enemy_shot = current_time

        #Level 4 enemies shoot lasers
        if level == 4 and current_time - last_enemy_shot >= enemy_shoot_delay:
            for enemy in enemies:
                enemy_rect = enemy["rect"]

                enemy_laser = pygame.Rect(
                    enemy_rect.centerx - enemy_laser_width // 2,
                    enemy_rect.bottom,
                    enemy_laser_width,
                    enemy_laser_height
                )

                enemy_lasers.append(enemy_laser)

            last_enemy_shot = current_time

        #Level 5 boss shoots lasers
        if level == 5 and current_time - last_enemy_shot >= boss_shoot_delay:
            for enemy in enemies:
                boss_rect =  enemy["rect"]

                laser = pygame.Rect(
                    boss_rect.centerx - enemy_laser_width // 2,
                    boss_rect.bottom,
                    enemy_laser_width,
                    enemy_laser_height
                )

                enemy_lasers.append(laser)

            last_enemy_shot = current_time

        #Move lasers
        for laser in lasers[:]:

            laser.y -= laser_speed

            if laser.bottom < 0:
                lasers.remove(laser)

        #Move Levels 3 and 4 enemies
        if level == 3:
            for enemy in enemies:
                enemy["rect"].x += enemy_speed * enemy["direction"]

                if enemy["rect"].left <= 0:
                    enemy["rect"].left = 0
                    enemy["direction"] = 1

                elif enemy["rect"].right >= WIDTH:
                    enemy["rect"].right = WIDTH
                    enemy["direction"] = -1

        if level == 4:
            for enemy in enemies:
                enemy_rect = enemy["rect"]

                enemy_rect.x += enemy_speed * enemy["x_direction"]
                enemy_rect.y += enemy_speed * enemy["y_direction"]

                #Bounce off left/right edges
                if enemy_rect.left <= 0:
                    enemy_rect.left = 0
                    enemy["x_direction"] = 1

                elif enemy_rect.right >= WIDTH:
                    enemy_rect.right = WIDTH
                    enemy["x_direction"] = -1

                #Bounce off top/bottom area
                if enemy_rect.top <= 0:
                    enemy_rect.top = 0
                    enemy["y_direction"] = 1

                elif enemy_rect.bottom >= HEIGHT:
                    enemy_rect.bottom = HEIGHT
                    enemy["y_direction"] = -1

        #Move Level 5 boss
        if level == 5:
            for enemy in enemies:
                boss_rect = enemy["rect"]

                boss_rect.x += boss_speed * enemy["direction"]

                if boss_rect.left <= 0:
                    boss_rect.left = 0
                    enemy["direction"] = 1

                elif boss_rect.right >= WIDTH:
                    boss_rect.right = WIDTH
                    enemy["direction"] = -1

        #Move enemy lasers
        for laser in enemy_lasers:

            laser.y += enemy_laser_speed

            if laser.top > HEIGHT:
                enemy_lasers.remove(laser)

        #Player rectangle
        player_rect = pygame.Rect(
            player_x,
            player_y,
            player_width,
            player_height
        )

        #Laser/enemy collisions
        for laser in lasers[:]:
            for enemy in enemies[:]:

                if level >= 3:
                    enemy_rect = enemy["rect"]
                else:
                    enemy_rect = enemy

                if laser.colliderect(enemy_rect):

                    if laser in lasers:
                        lasers.remove(laser)

                    if level == 5:
                        enemy["health"] -= 1

                        if enemy["health"] <= 0:
                            enemies.remove(enemy)
                            score += 100

                    else:
                        enemies.remove(enemy)
                        score += 10

                    break

        #Enemy_Laser/player collisions
        for laser in enemy_lasers[:]:

            if laser.colliderect(player_rect):

                enemy_lasers.remove(laser)

                player_lives -= 1

                if player_lives <= 0:
                    game_over = True

        #Player/enemy collisions
        for enemy in enemies[:]:

            if level >= 3:
                enemy_rect = enemy["rect"]
            else:
                enemy_rect = enemy

            if player_rect.colliderect(enemy_rect):
                enemies.remove(enemy)
                player_lives -= 1

                if player_lives <= 0:
                    game_over = True

        #--Drawing--

        #Black color screen
        screen.fill(BLACK)

        #Stars
        for i in range(40):
            star_x = (i * 97) % WIDTH
            star_y = (i * 53) % HEIGHT

            pygame.draw.circle(
                screen,
                WHITE,
                (star_x, star_y),
                1
            )

        #The player and enemies are drawn if the main game is running
        if not game_over and not game_won:

            draw_player(player_x, player_y)

            for laser in lasers:
                draw_laser(laser.x, laser.y)

            for enemy in enemies:
                if level == 3 or level == 4:
                    draw_enemy(
                        enemy["rect"].x,
                        enemy["rect"].y
                    )
                elif level == 5:
                    boss_rect = enemy["rect"]

                    draw_boss(
                        boss_rect.x,
                        boss_rect.y
                    )
                else:
                    draw_enemy(enemy.x, enemy.y)

            for laser in enemy_lasers:
                pygame.draw.rect(screen, WHITE, laser)

        #Level 5 boss health bar
        if level == 5 and len(enemies) > 0:
            boss = enemies[0]

            health_ratio = boss["health"] / boss_max_health

            bar_width = 300
            bar_height = 20

            bar_x = WIDTH // 2 - bar_width // 2
            bar_y = 60

            #This color shows on health bar when the boss is damaged
            pygame.draw.rect(
                screen,
                BLACK,
                (bar_x, bar_y, bar_width, bar_height)
            )

            #Boss' health bar color
            pygame.draw.rect(
                screen,
                WHITE,
                (
                    bar_x,
                    bar_y,
                    int(bar_width * health_ratio),
                    bar_height
                )
            )

        #Score
        score_text = font.render(
            f"Score: {score}",
            True,
            WHITE
        )

        screen.blit(
            score_text,
            (WIDTH - score_text.get_width() - 20, 20)
        )

        #Lives
        lives_text = font.render(
            f"Lives: {player_lives}",
            True,
            WHITE
        )

        screen.blit(
            lives_text,
            (20, 20)
        )

        #Levels
        level_text = font.render(
            f"Level: {level}",
            True,
            WHITE
        )

        screen.blit(
            level_text,
            (WIDTH - level_text.get_width() - 350, 20)
        )

        #Game Over screen
        if game_over:

            game_over_text = large_font.render(
                "GAME OVER",
                True,
                WHITE
            )

            restart_text = font.render(
                "Press R to restart",
                True,
                WHITE
            )

            screen.blit(
                game_over_text,
                (
                    WIDTH // 2 - game_over_text.get_width() // 2,
                    HEIGHT // 2 - 60
                )
            )

            screen.blit(
                restart_text,
                (
                    WIDTH // 2 - restart_text.get_width() // 2,
                    HEIGHT // 2 + 20
                )
            )

        #"YOU WIN" screen
        if game_won:

            win_text = large_font.render(
                "YOU WIN!",
                True,
                WHITE
            )

            restart_text = font.render(
                "Press P to play again",
                True,
                WHITE
            )

            screen.blit(
                win_text,
                (
                    WIDTH // 2 - win_text.get_width() // 2,
                    HEIGHT // 2 - 50
                )
            )

            screen.blit(
                restart_text,
                (
                    WIDTH // 2 - restart_text.get_width() // 2,
                    HEIGHT // 2 + 20
                )
            )
        pygame.display.flip()

        clock.tick(60)

pygame.quit()