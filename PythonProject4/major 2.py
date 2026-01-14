import pygame
import random
import os

pygame.init()
pygame.font.init()

width, height = 1000, 600
screen = pygame.display.set_mode((width, height))
pygame.display.set_caption("Slope")

MENU = 0
PLAYING = 1
GAME_OVER = 2
SHOP = 3
CHARACTERS = 4
UPGRADES_MENU = 5
PAUSED = 6

game_state = MENU

sky = (135, 206, 235)
red = (255, 0, 0)
black = (0, 0, 0)
white = (255, 255, 255)
yellow = (255, 255, 0)
green = (0, 255, 0)

title_font = pygame.font.SysFont("comicsans", 40)
menu_font = pygame.font.SysFont("comicsans", 24)
coin_font = pygame.font.SysFont("comicsans", 32)

clock = pygame.time.Clock()
running = True

SAVE_FILE = "slope_save.txt"


def load_game_data():
    default_data = {
        "total_coins": 0,
        "upgrades": {
            "speed": {"level": 0, "cost": 50, "max_level": 5},
            "shield": {"level": 0, "cost": 100, "max_level": 3},
            "magnet": {"level": 0, "cost": 150, "max_level": 3}
        },
        "selected_character": 0,
        "high_score": 0
    }

    try:
        if os.path.exists(SAVE_FILE):
            data = default_data.copy()
            with open(SAVE_FILE, "r") as f:
                lines = f.readlines()
                for line in lines:
                    line = line.strip()
                    if line and "=" in line:
                        key, value = line.split("=", 1)

                        if key == "total_coins":
                            data["total_coins"] = int(value)
                        elif key == "selected_character":
                            data["selected_character"] = int(value)
                        elif key == "high_score":
                            data["high_score"] = int(value)
                        elif key.startswith("upgrade_"):
                            parts = key.split("_")
                            if len(parts) == 3:
                                upgrade_name = parts[1]
                                upgrade_field = parts[2]
                                if upgrade_name in data["upgrades"]:
                                    data["upgrades"][upgrade_name][upgrade_field] = int(value)

            return data
        else:
            return default_data
    except:
        return default_data


def save_game_data():
    try:
        with open(SAVE_FILE, "w") as f:
            f.write(f"total_coins={total_coins}\n")
            f.write(f"selected_character={selected_character}\n")
            f.write(f"high_score={high_score}\n")

            for upgrade_name, upgrade_data in upgrades.items():
                for field, value in upgrade_data.items():
                    f.write(f"upgrade_{upgrade_name}_{field}={value}\n")
    except:
        print("Error saving game data")


initial_data = load_game_data()
total_coins = initial_data["total_coins"]
upgrades = initial_data["upgrades"]
selected_character = initial_data.get("selected_character", 0)
high_score = initial_data.get("high_score", 0)


class Button:
    def __init__(self, text, x, y, w, h, color, hover, font):
        self.text = text
        self.rect = pygame.Rect(x, y, w, h)
        self.color = color
        self.hover = hover
        self.font = font

    def draw(self, surf):
        c = self.hover if self.rect.collidepoint(pygame.mouse.get_pos()) else self.color
        pygame.draw.rect(surf, c, self.rect)
        t = self.font.render(self.text, True, black)
        surf.blit(t, (self.rect.centerx - t.get_width() // 2, self.rect.centery - t.get_height() // 2))

    def clicked(self, event):
        return event.type == pygame.MOUSEBUTTONDOWN and event.button == 1 and self.rect.collidepoint(event.pos)


play_btn = Button("Play", width // 2 - 100, 250, 200, 60, white, sky, menu_font)
shop_btn = Button("Shop", width // 2 - 100, 330, 200, 60, white, sky, menu_font)
quit_btn = Button("Quit", width // 2 - 100, 410, 200, 60, white, sky, menu_font)

restart_btn = Button("Restart", width // 2 - 100, 300, 200, 60, white, sky, menu_font)
menu_btn = Button("Main Menu", width // 2 - 100, 380, 200, 60, white, sky, menu_font)
go_quit_btn = Button("Quit", width // 2 - 100, 460, 200, 60, white, sky, menu_font)

shop_characters_btn = Button("Characters", width // 2 - 220, 220, 180, 50, white, sky, menu_font)
shop_upgrades_btn = Button("Upgrades", width // 2 + 40, 220, 180, 50, white, sky, menu_font)

char_1_btn = Button("Sprite 1", 180, 240, 160, 60, white, sky, menu_font)
char_2_btn = Button("Sprite 2", 420, 240, 160, 60, white, sky, menu_font)
char_3_btn = Button("Sprite 3", 660, 240, 160, 60, white, sky, menu_font)
char_4_btn = Button("Sprite 4", 420, 330, 160, 60, white, sky, menu_font)

speed_upgrade_btn = Button("Speed Boost", width // 2 - 220, 300, 180, 60, white, sky, menu_font)
shield_upgrade_btn = Button("Shield", width // 2 + 40, 300, 180, 60, white, sky, menu_font)
magnet_upgrade_btn = Button("Coin Magnet", width // 2 - 220, 400, 180, 60, white, sky, menu_font)
back_btn = Button("Back", width // 2 + 40, 400, 180, 60, white, sky, menu_font)

pause_resume_btn = Button("Resume", width // 2 - 100, 250, 200, 60, white, sky, menu_font)
pause_restart_btn = Button("Restart", width // 2 - 100, 330, 200, 60, white, sky, menu_font)
pause_menu_btn = Button("Main Menu", width // 2 - 100, 410, 200, 60, white, sky, menu_font)


def draw_main_menu():
    screen.fill(red)
    title = title_font.render("Slope Game", True, black)
    coins_text = coin_font.render(f"Total Coins: {total_coins}", True, yellow)
    high_score_text = coin_font.render(f"High Score: {high_score}", True, green)
    screen.blit(title, (width // 2 - title.get_width() // 2, 100))
    screen.blit(coins_text, (width // 2 - coins_text.get_width() // 2, 160))
    screen.blit(high_score_text, (width // 2 - high_score_text.get_width() // 2, 200))
    play_btn.draw(screen)
    shop_btn.draw(screen)
    quit_btn.draw(screen)
    pygame.display.flip()


def draw_game_over(score, coins_earned):
    screen.fill(black)
    title = title_font.render("Game Over", True, white)
    score_text = title_font.render(f"Score: {int(score)}", True, white)
    coins_text = title_font.render(f"Coins Earned: {coins_earned}", True, yellow)
    total_text = title_font.render(f"Total Coins: {total_coins}", True, green)
    high_score_text = title_font.render(f"High Score: {high_score}", True, green)
    screen.blit(title, (width // 2 - title.get_width() // 2, 100))
    screen.blit(score_text, (width // 2 - score_text.get_width() // 2, 150))
    screen.blit(coins_text, (width // 2 - coins_text.get_width() // 2, 190))
    screen.blit(total_text, (width // 2 - total_text.get_width() // 2, 230))
    screen.blit(high_score_text, (width // 2 - high_score_text.get_width() // 2, 270))
    restart_btn.draw(screen)
    menu_btn.draw(screen)
    go_quit_btn.draw(screen)
    pygame.display.flip()


def draw_upgrades_menu():
    screen.fill(black)
    title = title_font.render("Upgrades Shop", True, white)
    coins_text = coin_font.render(f"Total Coins: {total_coins}", True, yellow)
    screen.blit(title, (width // 2 - title.get_width() // 2, 100))
    screen.blit(coins_text, (width // 2 - coins_text.get_width() // 2, 150))
    speed_upgrade_btn.draw(screen)
    shield_upgrade_btn.draw(screen)
    magnet_upgrade_btn.draw(screen)
    back_btn.draw(screen)
    speed_cost = upgrades["speed"]["cost"] * (upgrades["speed"]["level"] + 1)
    shield_cost = upgrades["shield"]["cost"] * (upgrades["shield"]["level"] + 1)
    magnet_cost = upgrades["magnet"]["cost"] * (upgrades["magnet"]["level"] + 1)
    speed_text = menu_font.render(
        f"Level: {upgrades['speed']['level']}/{upgrades['speed']['max_level']} Cost: {speed_cost}", True, white)
    shield_text = menu_font.render(
        f"Level: {upgrades['shield']['level']}/{upgrades['shield']['max_level']} Cost: {shield_cost}", True, white)
    magnet_text = menu_font.render(
        f"Level: {upgrades['magnet']['level']}/{upgrades['magnet']['max_level']} Cost: {magnet_cost}", True, white)
    screen.blit(speed_text, (width // 2 - 220, 370))
    screen.blit(shield_text, (width // 2 + 40, 370))
    screen.blit(magnet_text, (width // 2 - 220, 470))
    pygame.display.flip()


def draw_pause_menu():
    overlay = pygame.Surface((width, height), pygame.SRCALPHA)
    overlay.fill((0, 0, 0, 150))
    screen.blit(overlay, (0, 0))

    title = title_font.render("PAUSED", True, white)
    screen.blit(title, (width // 2 - title.get_width() // 2, 150))

    pause_resume_btn.draw(screen)
    pause_restart_btn.draw(screen)
    pause_menu_btn.draw(screen)

    pygame.display.flip()


track_center = 500
speed = 3
track_speed = 3
bg_speed = track_speed / 2
player_w, player_h = 50, 50

player_imgs = [
    pygame.transform.scale(pygame.image.load(f"sprites/Player{i}.png").convert_alpha(), (player_w, player_h))
    for i in range(1, 5)
]

track_img = pygame.transform.scale(pygame.image.load("sprites/Track.png").convert(), (400, 600))
bg_img = pygame.transform.scale(pygame.image.load("sprites/bg1.png").convert(), (1200, 600))
block_img = pygame.transform.scale(pygame.image.load("sprites/BlockFrame1.png").convert_alpha(), (64, 82))
slow_img = pygame.transform.scale(pygame.image.load("sprites/Slow1.png").convert_alpha(), (25, 25))
coin_img = pygame.transform.scale(pygame.image.load("sprites/coin.png").convert_alpha(), (40, 40))

item_i_img = pygame.transform.scale(pygame.image.load("sprites/item_i.png").convert_alpha(), (25, 25))
item_p_img = pygame.transform.scale(pygame.image.load("sprites/item_p.png").convert_alpha(), (25, 25))
item_t_img = pygame.transform.scale(pygame.image.load("sprites/item_t.png").convert_alpha(), (25, 25))
projectile_img = pygame.transform.scale(pygame.image.load("sprites/projectile1.png").convert_alpha(), (20, 20))

KILL_RADIUS = 80
KILL_ACTIVE_TIME = 10000
KILL_COOLDOWN_TIME = 10000
kill_active_start = None
kill_cooldown_start = None


class Player(pygame.sprite.Sprite):
    def __init__(self):
        super().__init__()
        self.image = player_imgs[selected_character]
        self.rect = self.image.get_rect(center=(500, 550)).inflate(-10, -10)
        self.shield = upgrades["shield"]["level"] > 0
        self.shield_timer = 0
        self.magnet_radius = 100 + (upgrades["magnet"]["level"] * 50)
        self.inventory = [0, 0, 0]
        self.shield_active = False
        self.shield_duration = 2000
        self.speed_boost_active = False
        self.speed_boost_duration = 12000
        self.speed_boost_timer = 0
        self.item_cooldown = 0
        self.safe = False
        self.grounded = True


class Enemy(pygame.sprite.Sprite):
    def __init__(self):
        super().__init__()
        self.image = block_img
        self.y = -100
        edge_offset = 40
        left_edge = track_center - 200 + edge_offset
        right_edge = track_center + 200 - edge_offset
        mid_track = track_center
        x = random.choice([left_edge, right_edge, mid_track])
        self.rect = self.image.get_rect(center=(x, self.y)).inflate(-5, -5)

    def update(self):
        self.y += track_speed
        self.rect.y = self.y
        if self.y > 650:
            self.kill()


class SlowDown(pygame.sprite.Sprite):
    def __init__(self):
        super().__init__()
        self.image = slow_img
        self.y = -100
        self.rect = self.image.get_rect(center=(random.randint(track_center - 150, track_center + 150), self.y))

    def update(self):
        self.y += track_speed
        self.rect.y = self.y
        if self.y > 650:
            self.kill()


class Coin(pygame.sprite.Sprite):
    def __init__(self):
        super().__init__()
        self.image = coin_img
        self.y = -100
        self.rect = self.image.get_rect(center=(random.randint(track_center - 150, track_center + 150), self.y))

    def update(self):
        self.y += track_speed
        self.rect.y = self.y
        if self.y > 650:
            self.kill()


class Item(pygame.sprite.Sprite):
    def __init__(self, item_type):
        super().__init__()
        self.item_type = item_type
        if item_type == 0:
            self.image = item_i_img
        elif item_type == 1:
            self.image = item_p_img
        elif item_type == 2:
            self.image = item_t_img
        self.y = -100
        self.rect = self.image.get_rect(center=(random.randint(track_center - 150, track_center + 150), self.y))

    def update(self):
        self.y += track_speed
        self.rect.y = self.y
        if self.y > 650:
            self.kill()


class Projectile(pygame.sprite.Sprite):
    def __init__(self, x, y):
        super().__init__()
        self.image = projectile_img
        self.rect = self.image.get_rect(center=(x, y))
        self.speed = 10

    def update(self):
        self.rect.y -= self.speed
        if self.rect.y < -50:
            self.kill()


class Track:
    def __init__(self):
        self.surface = track_img
        self.h = self.surface.get_height()
        self.y = 0

    def move(self):
        self.y += track_speed
        if self.y > self.h:
            self.y = 0


class BackGround:
    def __init__(self):
        self.surface = bg_img
        self.h = self.surface.get_height()
        self.y = 0

    def move(self):
        self.y += bg_speed
        if self.y > self.h:
            self.y = 0


player = Player()
track = Track()
bg = BackGround()
enemies = pygame.sprite.Group()
slows = pygame.sprite.Group()
coins = pygame.sprite.Group()
items = pygame.sprite.Group()
projectiles = pygame.sprite.Group()

score = 0
coins_collected = 0
last_score_update = 0
last_speed_increase = 0

last_enemy_spawn = 0
last_slow_spawn = 0
last_coin_spawn = 0
last_item_spawn = 0

enemy_spawn_time = random.randint(1000, 6000)
slow_spawn_time = random.randint(6000, 9000)
coin_spawn_time = random.randint(1200, 4000)
item_spawn_time = random.randint(10000, 15000)


def reset_game():
    global player, enemies, slows, coins, items, projectiles, speed, track_speed, kill_active_start, kill_cooldown_start
    global last_enemy_spawn, last_slow_spawn, last_coin_spawn, last_item_spawn
    global score, coins_collected, last_score_update, last_speed_increase

    player = Player()
    enemies = pygame.sprite.Group()
    slows = pygame.sprite.Group()
    coins = pygame.sprite.Group()
    items = pygame.sprite.Group()
    projectiles = pygame.sprite.Group()
    base_speed = 3 + (upgrades["speed"]["level"] * 0.5)
    speed = base_speed
    track_speed = base_speed
    last_enemy_spawn = 0
    last_slow_spawn = 0
    last_coin_spawn = 0
    last_item_spawn = 0
    score = 0
    coins_collected = 0
    last_score_update = 0
    last_speed_increase = 0
    kill_active_start = None
    kill_cooldown_start = None


def stop_music():
    pygame.mixer.music.stop()


def start_music():
    pygame.mixer.music.load("music/sponge.mp3")
    pygame.mixer.music.play(loops=-1)


start_music()

while running:
    for event in pygame.event.get():
        if event.type == pygame.QUIT:
            save_game_data()
            running = False

        if event.type == pygame.KEYDOWN:
            if event.key == pygame.K_ESCAPE:
                if game_state == PLAYING:
                    game_state = PAUSED
                elif game_state == PAUSED:
                    game_state = PLAYING
                elif game_state in [SHOP, CHARACTERS, UPGRADES_MENU]:
                    game_state = MENU

        if game_state == MENU:
            if play_btn.clicked(event):
                reset_game()
                start_music()
                game_state = PLAYING
            if shop_btn.clicked(event):
                game_state = SHOP
            if quit_btn.clicked(event):
                save_game_data()
                running = False

        if game_state == SHOP:
            if shop_characters_btn.clicked(event):
                game_state = CHARACTERS
            if shop_upgrades_btn.clicked(event):
                game_state = UPGRADES_MENU

        if game_state == UPGRADES_MENU:
            if speed_upgrade_btn.clicked(event):
                level = upgrades["speed"]["level"]
                max_level = upgrades["speed"]["max_level"]
                cost = upgrades["speed"]["cost"] * (level + 1)
                if level < max_level and total_coins >= cost:
                    total_coins -= cost
                    upgrades["speed"]["level"] += 1
                    save_game_data()
            if shield_upgrade_btn.clicked(event):
                level = upgrades["shield"]["level"]
                max_level = upgrades["shield"]["max_level"]
                cost = upgrades["shield"]["cost"] * (level + 1)
                if level < max_level and total_coins >= cost:
                    total_coins -= cost
                    upgrades["shield"]["level"] += 1
                    save_game_data()
            if magnet_upgrade_btn.clicked(event):
                level = upgrades["magnet"]["level"]
                max_level = upgrades["magnet"]["max_level"]
                cost = upgrades["magnet"]["cost"] * (level + 1)
                if level < max_level and total_coins >= cost:
                    total_coins -= cost
                    upgrades["magnet"]["level"] += 1
                    save_game_data()
            if back_btn.clicked(event):
                game_state = SHOP

        if game_state == CHARACTERS:
            for i, btn in enumerate([char_1_btn, char_2_btn, char_3_btn, char_4_btn]):
                if btn.clicked(event):
                    selected_character = i
                    center = player.rect.center
                    player.image = player_imgs[i]
                    player.rect = player.image.get_rect(center=center).inflate(-10, -10)
                    save_game_data()

        if game_state == GAME_OVER:
            if restart_btn.clicked(event):
                reset_game()
                start_music()
                game_state = PLAYING
            if menu_btn.clicked(event):
                game_state = MENU
            if go_quit_btn.clicked(event):
                save_game_data()
                running = False

        if game_state == PAUSED:
            if pause_resume_btn.clicked(event):
                game_state = PLAYING
            if pause_restart_btn.clicked(event):
                reset_game()
                start_music()
                game_state = PLAYING
            if pause_menu_btn.clicked(event):
                game_state = MENU

    if game_state == MENU:
        draw_main_menu()
        clock.tick(60)
        continue

    if game_state == SHOP:
        screen.fill(black)
        shop_characters_btn.draw(screen)
        shop_upgrades_btn.draw(screen)
        pygame.display.flip()
        clock.tick(60)
        continue

    if game_state == UPGRADES_MENU:
        draw_upgrades_menu()
        clock.tick(60)
        continue

    if game_state == CHARACTERS:
        screen.fill(black)
        char_1_btn.draw(screen)
        char_2_btn.draw(screen)
        char_3_btn.draw(screen)
        char_4_btn.draw(screen)
        pygame.display.flip()
        clock.tick(60)
        continue

    if game_state == GAME_OVER:
        draw_game_over(score, coins_collected)
        clock.tick(60)
        continue

    if game_state == PAUSED:
        draw_pause_menu()
        clock.tick(60)
        continue

    now = pygame.time.get_ticks()

    if now % 120 == 0:
        speed += 0.5

    track_speed = speed
    bg_speed = track_speed / 2

    keys = pygame.key.get_pressed()
    move_x = move_y = 0

    if keys[pygame.K_SPACE]:
        track_speed *= 2

    if keys[pygame.K_RSHIFT]:
        player_speed = track_speed * 2
    else:
        player_speed = track_speed

    if keys[pygame.K_a] or keys[pygame.K_LEFT]:
        move_x = -player_speed
    if keys[pygame.K_d] or keys[pygame.K_RIGHT]:
        move_x = player_speed
    if keys[pygame.K_w] or keys[pygame.K_UP]:
        move_y = -player_speed
    if keys[pygame.K_s] or keys[pygame.K_DOWN]:
        move_y = player_speed

    if keys[pygame.K_j] and player.inventory[0] > 0 and player.item_cooldown < now:
        player.inventory[0] -= 1
        player.shield_active = True
        player.shield_timer = now + 2000
        player.item_cooldown = now + 100

    if keys[pygame.K_i] and player.inventory[1] > 0 and player.item_cooldown < now:
        player.inventory[1] -= 1
        projectile = Projectile(player.rect.centerx, player.rect.centery - 30)
        projectiles.add(projectile)
        player.item_cooldown = now + 100

    if keys[pygame.K_o] and player.inventory[2] > 0 and player.item_cooldown < now:
        player.inventory[2] -= 1
        player.speed_boost_active = True
        player.speed_boost_timer = now + 12000
        player.item_cooldown = now + 100

    if kill_active_start:
        if now - kill_active_start > KILL_ACTIVE_TIME:
            kill_active_start = None
            kill_cooldown_start = now
            player.safe = False

    if kill_cooldown_start:
        if now - kill_cooldown_start > KILL_COOLDOWN_TIME:
            kill_cooldown_start = None

    if keys[pygame.K_e] and not kill_cooldown_start:
        if not kill_active_start:
            kill_active_start = now
            player.safe = True

        for enemy in enemies:
            dx = enemy.rect.centerx - player.rect.centerx
            dy = enemy.rect.centery - player.rect.centery
            if dx * dx + dy * dy <= KILL_RADIUS * KILL_RADIUS:
                enemy.kill()
                score += track_speed * 2

    if player.shield_active and now > player.shield_timer:
        player.shield_active = False

    if player.speed_boost_active:
        track_speed = speed * 2
        if now > player.speed_boost_timer:
            player.speed_boost_active = False

    if now - last_score_update >= 100:
        score += track_speed * 0.05
        last_score_update = now

    screen.blit(bg.surface, (0, bg.y))
    screen.blit(bg.surface, (0, bg.y - bg.h))
    bg.move()

    screen.blit(track.surface, (track_center - 200, track.y))
    screen.blit(track.surface, (track_center - 200, track.y - track.h))
    track.move()

    if now - last_enemy_spawn > enemy_spawn_time:
        for _ in range(random.randint(1, 3)):
            enemies.add(Enemy())
        last_enemy_spawn = now
        enemy_spawn_time = max(400, random.randint(1000, 6000) / (track_speed / 3))

    if now - last_slow_spawn > slow_spawn_time:
        slows.add(SlowDown())
        last_slow_spawn = now
        slow_spawn_time = random.randint(6000, 9000)

    if now - last_coin_spawn > coin_spawn_time:
        coins.add(Coin())
        last_coin_spawn = now
        coin_spawn_time = random.randint(1200, 4000)

    if now - last_item_spawn > item_spawn_time:
        items.add(Item(random.randint(0, 2)))
        last_item_spawn = now
        item_spawn_time = random.randint(10000, 15000)

    for projectile in projectiles:
        if pygame.sprite.spritecollideany(projectile, enemies):
            projectile.kill()
            for enemy in pygame.sprite.spritecollide(projectile, enemies, True):
                score += track_speed * 2

    if pygame.sprite.spritecollide(player, slows, True):
        speed = max(3, speed * 0.7)

    if not player.safe:
        if player.shield_active and pygame.sprite.spritecollide(player, enemies, True):
            score += track_speed
        elif pygame.sprite.spritecollide(player, enemies, False):
            total_coins += coins_collected
            if score > high_score:
                high_score = int(score)
            save_game_data()
            stop_music()
            game_state = GAME_OVER

    coins_collected += len(pygame.sprite.spritecollide(player, coins, True))

    for item in pygame.sprite.spritecollide(player, items, True):
        player.inventory[item.item_type] += 1

    if upgrades["magnet"]["level"] > 0:
        for coin in coins:
            dx = coin.rect.centerx - player.rect.centerx
            dy = coin.rect.centery - player.rect.centery
            distance = (dx * dx + dy * dy) ** 0.5
            if distance < player.magnet_radius:
                coin.rect.x += (player.rect.centerx - coin.rect.centerx) * 0.1
                coin.rect.y += (player.rect.centery - coin.rect.centery) * 0.1

    track_left = track_center - 200
    track_right = track_center + 200

    if (player.rect.right < track_left or
            player.rect.left > track_right or
            player.rect.top > height):

        total_coins += coins_collected
        if score > high_score:
            high_score = int(score)
        save_game_data()
        stop_music()
        game_state = GAME_OVER

    if player.rect.top < 50:
        player.rect.top = 50

    enemies.update()
    slows.update()
    coins.update()
    items.update()
    projectiles.update()

    enemies.draw(screen)
    slows.draw(screen)
    coins.draw(screen)
    items.draw(screen)
    projectiles.draw(screen)

    player.rect.move_ip(move_x, move_y)
    screen.blit(player.image, player.rect)

    if player.shield_active or player.safe:
        pygame.draw.circle(screen, (0, 100, 255), player.rect.center, player.rect.width // 2 + 5, 3)

    screen.blit(title_font.render(f"Score: {int(score)}", True, white), (800, 460))
    screen.blit(coin_font.render(f"Coins: {coins_collected}", True, yellow), (20, 20))

    inventory_text = menu_font.render(f"I:{player.inventory[0]} P:{player.inventory[1]} T:{player.inventory[2]}", True,
                                      white)
    screen.blit(inventory_text, (20, 60))

    speedometer = menu_font.render(f"{float(track_speed * 10):.1f} Kph", True, white)
    screen.blit(speedometer, (800, 500))

    if kill_active_start is not None:
        remaining_seconds = KILL_ACTIVE_TIME - (now - kill_active_start)
        remaining_seconds = max(0, remaining_seconds // 1000)
        activestart_text = coin_font.render(f"Invincibility: {remaining_seconds}s", True, (255, 255, 0))
        screen.blit(activestart_text, (20, 100))

    if kill_cooldown_start is not None:
        remaining_secondss = KILL_COOLDOWN_TIME - (now - kill_cooldown_start)
        remaining_secondss = max(0, remaining_secondss // 1000)
        cooldown_text = coin_font.render(f"Cooldown: {remaining_secondss}s", True, (255, 100, 100))
        screen.blit(cooldown_text, (20, 140))

    if player.shield_active:
        shield_time = max(0, player.shield_timer - now)
        shield_text = coin_font.render(f"SHIELD: {shield_time / 1000:.1f}s", True, green)
        screen.blit(shield_text, (width // 2 - shield_text.get_width() // 2, 20))

    if player.speed_boost_active:
        boost_time = max(0, player.speed_boost_timer - now)
        boost_text = coin_font.render(f"SPEED BOOST: {boost_time / 1000:.1f}s", True, green)
        screen.blit(boost_text, (width // 2 - boost_text.get_width() // 2, 60))

    pygame.display.update()
    clock.tick(60)

pygame.quit()