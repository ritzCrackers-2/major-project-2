import pygame
import random
pygame.init()
pygame.font.init()

width, height = 1000, 600
screen = pygame.display.set_mode((width, height))
pygame.display.set_caption("Slope")

pygame.mixer.music.load("music/sponge.mp3")
pygame.mixer.music.play(loops=-1)

MENU = 0
PLAYING = 1
game_state = MENU

sky = (135, 206, 235)
red = (255, 0, 0)
black = (0, 0, 0)

title_font = pygame.font.SysFont('comicsans', 40)
menu_font = pygame.font.SysFont('comicsans', 24)

clock = pygame.time.Clock()
running = True

def draw_main_menu():
    screen.fill(red)
    title = title_font.render("Slope Game", True, black)
    start = menu_font.render("Press ENTER to Play", True, black)
    quit_game = menu_font.render("Press ESC to Quit", True, black)
    screen.blit(title, (width // 2 - title.get_width() // 2, 150))
    screen.blit(start, (width // 2 - start.get_width() // 2, 330))
    screen.blit(quit_game, (width // 2 - quit_game.get_width() // 2, 380))
    pygame.display.flip()

x_velocity = 0
y_velocity = 0
player_radius = 20

track_center = 500
track_speed = 3
speed = 3

bg_speed = track_speed / 2

player_h = 50
player_w = 50

screen1 = pygame.display.set_mode((1000, 600))

track_surface = pygame.image.load("sprites/Track.png").convert()
track_surface = pygame.transform.scale(track_surface, (400, 600))

ball_sur = pygame.image.load("sprites/Player1.png").convert_alpha()
ball_sur = pygame.transform.scale(ball_sur, (player_w, player_h))

target_sur = pygame.image.load("sprites/BlockFrame1.png").convert_alpha()
target_sur = pygame.transform.scale(target_sur, (64, 82))

class Player(pygame.sprite.Sprite):
    def __init__(self):
        super().__init__()
        self.image = pygame.image.load("sprites/Player1.png").convert_alpha()
        self.image = pygame.transform.scale(self.image, (player_w, player_h))
        self.posx = 500
        self.posy = 550
        self.rect = self.image.get_rect(center=(self.posx, self.posy)).inflate(-10, -10)
    safe = False
    grounded = True

self = Player()

enemies = pygame.sprite.Group()

class Enemy(pygame.sprite.Sprite):
    def __init__(self, number, image):
        super().__init__()
        self.image = image

        # spawn
        edge_offset = 40
        left_edge = track_center - 200 + edge_offset
        right_edge = track_center + 200 - edge_offset
        mid_track = track_center
        self.spawnx = random.choice([left_edge, right_edge, mid_track])

        self.posy = -100
        self.rect = self.image.get_rect(center=(self.spawnx, self.posy + 16))
        self.rect = self.rect.inflate(-5, -5)
        self.number = number

    def update(self):
        self.posy += track_speed
        self.rect.y = self.posy + 16
        if self.posy > 650:
            self.kill()

class Track:
    def __init__(self):
        self.surface = pygame.image.load("sprites/Track.png").convert()
        self.surface = pygame.transform.scale(self.surface, (400, 600))
        self.track_width, self.track_height = self.surface.get_size()
        self.y = 0

    def move(self):
        self.y += track_speed
        if self.y > self.track_height:
            self.y = 0

class BackGround:
    def __init__(self):
        self.surface = pygame.image.load("sprites/bg1.png").convert()
        self.surface = pygame.transform.scale(self.surface, (1200, 600))
        self.bg_width, self.bg_height = self.surface.get_size()
        self.y = 0

    def move(self):
        self.y += bg_speed
        if self.y > self.bg_height:
            self.y = 0

bg = BackGround()
track = Track()

Enemy_spawn_time = random.randint(1000, 6000)
last_spawn = 0

enemy_image = pygame.image.load("sprites/BlockFrame1.png").convert_alpha()

track_rect = track.surface.get_rect()

coin_image = pygame.image.load("sprites/coin.png").convert_alpha()
coin_image = pygame.transform.scale(coin_image, (40, 40))

class Coin(pygame.sprite.Sprite):
    def __init__(self):
        super().__init__()
        self.x = random.randint(track_center - 200 + 50, track_center + 200 - 50)
        self.y = -100
        self.image = coin_image
        self.rect = self.image.get_rect(center=(self.x, self.y))


    def update(self):
        self.y += track_speed
        self.rect.y = self.y
        if self.y > 650:
            self.kill()

coins = pygame.sprite.Group()
coin_spawn_time = random.randint(1200, 4000)
last_coin = 0

coins_collected = 0
coin_font = pygame.font.SysFont('comicsans', 24)
coin_font2 = pygame.font.SysFont('comicsans', 24)

# Kill ability
KILL_RADIUS = 80
KILL_ACTIVE_TIME = 10000
KILL_COOLDOWN_TIME = 10000
kill_active_start = None
kill_cooldown_start = None
kill_text = None
remaining_seconds = 0
remaining_secondss = 0

while running:
    for event in pygame.event.get():
        if event.type == pygame.QUIT:
            running = False
        if event.type == pygame.KEYDOWN:
            if game_state == MENU:
                if event.key == pygame.K_RETURN:
                    game_state = PLAYING
                if event.key == pygame.K_ESCAPE:
                    running = False

    if game_state == MENU:
        draw_main_menu()
        clock.tick(60)
        continue

    now = pygame.time.get_ticks()
    keys = pygame.key.get_pressed()

    x_velocity = 0
    y_velocity = 0

    if now % 120 == 0:
        speed += 0.5

    track_speed = speed

    if keys[pygame.K_SPACE]:
        track_speed *= 2

    bg_speed = track_speed / 2
    player_speed = track_speed

    if keys[pygame.K_RSHIFT]:
        player_speed *= 2

    if keys[pygame.K_a] or keys[pygame.K_LEFT]:
        x_velocity = -player_speed
    if keys[pygame.K_d] or keys[pygame.K_RIGHT]:
        x_velocity = player_speed
    if keys[pygame.K_w] or keys[pygame.K_UP]:
        y_velocity = -player_speed
    if keys[pygame.K_s] or keys[pygame.K_DOWN]:
        y_velocity = player_speed

    track_rect.x = track_center - 200
    track_rect.y = 0

    screen1.blit(bg.surface, (0, bg.y))
    screen1.blit(bg.surface, (0, bg.y - bg.bg_height))
    bg.move()

    screen.blit(track.surface, (track_center - 200, track.y))
    screen.blit(track.surface, (track_center - 200, track.y - track.track_height))
    track.move()

    if now - last_spawn > Enemy_spawn_time:
        Enemy_spawn_time = random.randint(1000, 6000) / (track_speed / 3)
        for _ in range(random.randint(1, 3)):
            enemies.add(Enemy(0, enemy_image))
        last_spawn = now

    if now - last_coin > coin_spawn_time:
        coins.add(Coin())
        last_coin = now
        coin_spawn_time = random.randint(1200, 4000)

    # kill ability
    if kill_active_start:
        if now - kill_active_start > KILL_ACTIVE_TIME:
            kill_active_start = None
            kill_cooldown_start = now

    if kill_cooldown_start:
        if now - kill_cooldown_start > KILL_COOLDOWN_TIME:
            kill_cooldown_start = None

    if keys[pygame.K_e] and not kill_cooldown_start:
        if not kill_active_start:
            kill_active_start = now

        for enemy in enemies:
            dx = enemy.rect.centerx - self.rect.centerx
            dy = enemy.rect.centery - self.rect.centery
            if dx * dx + dy * dy <= KILL_RADIUS * KILL_RADIUS:
                enemy.kill()

    if not self.safe:
        if pygame.sprite.spritecollide(self, enemies, False):
            running = False

    enemies.update()
    enemies.draw(screen1)

    coins.update()
    coins.draw(screen1)

    collected_list = pygame.sprite.spritecollide(self, coins, True)
    coins_collected += len(collected_list)

    counter_text = coin_font.render(f"Coins: {coins_collected}", True, (255, 255, 0))
    screen1.blit(counter_text, (20, 20))

    screen1.blit(self.image, self.rect)

    if self.grounded:
        if not self.rect.colliderect(track_rect):
            running = False

    self.rect.move_ip(x_velocity, y_velocity)

    if kill_active_start is not None:

        remaining_seconds = KILL_ACTIVE_TIME - (now - kill_active_start)
        remaining_seconds = max(0, remaining_seconds // 1000)

    activestart_text = coin_font2.render(
        "e for invincibility: " + str(remaining_seconds) + "s",
        True,
        (255, 255, 0)
    )

    if kill_cooldown_start is not None:

        remaining_secondss = KILL_COOLDOWN_TIME - (now - kill_cooldown_start)
        remaining_secondss = max(0, remaining_secondss // 1000)

    cooldown_text = coin_font2.render(
        "Cooldown ends in: " + str(remaining_secondss) + "s",
        True,
        (255, 255, 0)
    )
    screen1.blit(activestart_text, (20, 60))
    screen1.blit(cooldown_text, (20, 100))


    pygame.display.update()
    clock.tick(60)

pygame.quit()
