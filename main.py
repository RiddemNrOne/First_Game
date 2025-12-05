import pygame
import sys

from player import Player
from weapon import Weapon
from world import World
from enemy import Enemy

pygame.init()

# --- SPIEL INITIALISIEREN ---
player = Player(5, 5)       # Spielerobjekt auf Grid-Position (5,5)
world = World()              # Weltobjekt, enthält Gegner und Attack-Funktionen

# --- FENSTER ---
WIDTH, HEIGHT = 800, 600
screen = pygame.display.set_mode((WIDTH, HEIGHT))
pygame.display.set_caption("First Step in Game-Development")
clock = pygame.time.Clock()  # Taktgeber für FPS

# --- GRÖSSEN & POSITIONEN ---
TILE_SIZE = 48              # Größe einer Kachel in Pixel
PLAYER_SIZE = 32            # Spielergröße in Pixel

player_grid_x = 5           # aktuelle Grid-Position X
player_grid_y = 5           # aktuelle Grid-Position Y
target_x = 5                # Zielposition X (für flüssige Pixelbewegung)
target_y = 5                # Zielposition Y
player_px = 5 * TILE_SIZE   # Pixel-Position X
player_py = 5 * TILE_SIZE   # Pixel-Position Y

# --- GESCHWINDIGKEITEN ---
normal_speed = 8
grass_speed = 4
sand_speed = 6

# --- INVENTAR ---
player_inventory = []
MAX_INVENTORY = 5
COLOR_BOOT = (139, 69, 19)
boot_item = {"name": "Boot", "color": COLOR_BOOT}
boot_pos = (12, 5)          # Position des Boots auf der Karte
has_boot = False

# --- SCHWERT ---
COLOR_SWORD = (200, 200, 30)
sword_pos = (8, 10)          # Position des Schwerts auf der Karte

# --- FARBEN ---
COLOR_WALL = (80, 80, 80)
COLOR_FLOOR = (150, 200, 150)
COLOR_GRASS = (0, 100, 0)
COLOR_WATER = (0, 0, 150)
COLOR_SAND = (194, 178, 128)
COLOR_PLAYER = (255, 100, 100)

# --- KARTENDEFINITION ---
MAP_WIDTH = 50
MAP_HEIGHT = 40
tilemap = [[0 for _ in range(MAP_WIDTH)] for _ in range(MAP_HEIGHT)]

for y in range(MAP_HEIGHT):
    for x in range(MAP_WIDTH):
        # Wände am Rand
        if y == 0 or y == MAP_HEIGHT - 1 or x == 0 or x == MAP_WIDTH - 1:
            tilemap[y][x] = 1
        # Wasser unten links
        elif x < MAP_WIDTH // 2 and y > MAP_HEIGHT // 2:
            tilemap[y][x] = 3
        # Sand oben rechts
        elif x > MAP_WIDTH // 2 and y < MAP_HEIGHT // 2:
            tilemap[y][x] = 4
        # Gras unten rechts
        elif x > MAP_WIDTH // 2 and y > MAP_HEIGHT // 2:
            tilemap[y][x] = 2
        else:
            tilemap[y][x] = 0  # Boden

# --- PRÜFUNG, OB SPIELER SICH BEWEGEN KANN ---
def can_move(x, y):
    """Überprüft, ob der Spieler auf die Kachel (x,y) gehen darf."""
    if x < 0 or y < 0 or x >= MAP_WIDTH or y >= MAP_HEIGHT:
        return False
    tile = tilemap[y][x]
    if tile == 1:  # Wand
        return False
    if tile == 3:  # Wasser
        return any(item["name"] == "Boot" for item in player_inventory)
    return True

# --- PRÜFUNG, OB GEGNER AUF DER KACHEL IST ---
def is_enemy_at(x, y, world):
    """Gibt True zurück, wenn auf der Kachel (x,y) ein Gegner steht."""
    for enemy in world.enemies:
        if enemy.x == x and enemy.y == y:
            return True
    return False

# --- HAUPTSCHLEIFE ---
running = True
while running:
    dt = clock.tick(60)  # 60 FPS, dt für Zeit-basiertes Update

    # --- EVENT HANDLING ---
    for event in pygame.event.get():
        if event.type == pygame.QUIT:
            pygame.quit()
            sys.exit()

        # Boot oder Schwert aufnehmen
        if event.type == pygame.KEYDOWN and event.key == pygame.K_y:
            # Boot aufnehmen
            if not has_boot and (player_grid_x, player_grid_y) == boot_pos:
                has_boot = True
                player_inventory.append(boot_item)
                boot_pos = None
            elif has_boot:
                has_boot = False
                boot_pos = (player_grid_x, player_grid_y)
                player_inventory = [item for item in player_inventory if item["name"] != "Boot"]

            # Schwert aufnehmen
            if sword_pos and (player_grid_x, player_grid_y) == sword_pos:
                player.weapon = Weapon("Sword", damage=1)
                sword_pos = None

        # Angriff ausführen
        if event.type == pygame.KEYDOWN and event.key == pygame.K_SPACE:
            player.attack(world)

    keys = pygame.key.get_pressed()  # Prüft, welche Tasten gerade gedrückt werden

    # --- GRID-BASIERTE BEWEGUNG ---
    # Spieler kann nur neue Richtung wählen, wenn er die aktuelle Kachel erreicht hat
    if player_px == target_x * TILE_SIZE and player_py == target_y * TILE_SIZE:
        if keys[pygame.K_UP] and can_move(player_grid_x, player_grid_y - 1) \
                and not is_enemy_at(player_grid_x, player_grid_y - 1, world):
            player.set_direction(0, -1)
            target_y -= 1
        elif keys[pygame.K_DOWN] and can_move(player_grid_x, player_grid_y + 1) \
                and not is_enemy_at(player_grid_x, player_grid_y + 1, world):
            player.set_direction(0, 1)
            target_y += 1
        elif keys[pygame.K_LEFT] and can_move(player_grid_x - 1, player_grid_y) \
                and not is_enemy_at(player_grid_x - 1, player_grid_y, world):
            player.set_direction(-1, 0)
            target_x -= 1
        elif keys[pygame.K_RIGHT] and can_move(player_grid_x + 1, player_grid_y) \
                and not is_enemy_at(player_grid_x + 1, player_grid_y, world):
            player.set_direction(1, 0)
            target_x += 1

        # Grid-Koordinaten aktualisieren
        player_grid_x = target_x
        player_grid_y = target_y
        player.x = player_grid_x
        player.y = player_grid_y

    # --- PIXEL-BEWEGUNG ---
    current_tile = tilemap[player_grid_y][player_grid_x]
    player.update()  # Hier kann Animation oder Richtung aktualisiert werden

    # Geschwindigkeit je nach Untergrund
    if current_tile == 2:
        speed = grass_speed
    elif current_tile == 4:
        speed = sand_speed
    elif current_tile == 3 and any(item["name"] == "Boot" for item in player_inventory):
        speed = normal_speed + 4
    else:
        speed = normal_speed

    # Fließende Pixelbewegung
    if player_px < target_x * TILE_SIZE:
        player_px += speed
    elif player_px > target_x * TILE_SIZE:
        player_px -= speed
    if player_py < target_y * TILE_SIZE:
        player_py += speed
    elif player_py > target_y * TILE_SIZE:
        player_py -= speed

    # --- KAMERA ZENTRIERUNG ---
    cam_x = player_px - WIDTH // 2 + PLAYER_SIZE // 2
    cam_y = player_py - HEIGHT // 2 + PLAYER_SIZE // 2
    cam_x = max(0, min(cam_x, MAP_WIDTH * TILE_SIZE - WIDTH))
    cam_y = max(0, min(cam_y, MAP_HEIGHT * TILE_SIZE - HEIGHT))

    # --- ZEICHNEN ---
    screen.fill((30, 30, 30))  # Hintergrund

    # Tiles zeichnen
    for y in range(MAP_HEIGHT):
        for x in range(MAP_WIDTH):
            rect = pygame.Rect(x * TILE_SIZE - cam_x, y * TILE_SIZE - cam_y, TILE_SIZE, TILE_SIZE)
            tile = tilemap[y][x]
            if tile == 1:
                pygame.draw.rect(screen, COLOR_WALL, rect)
            elif tile == 2:
                pygame.draw.rect(screen, COLOR_GRASS, rect)
            elif tile == 3:
                pygame.draw.rect(screen, COLOR_WATER, rect)
            elif tile == 4:
                pygame.draw.rect(screen, COLOR_SAND, rect)
            else:
                pygame.draw.rect(screen, COLOR_FLOOR, rect)

    # Boot zeichnen
    if boot_pos:
        bx, by = boot_pos
        rect = pygame.Rect(bx * TILE_SIZE - cam_x + 8, by * TILE_SIZE - cam_y + 8, PLAYER_SIZE, PLAYER_SIZE)
        pygame.draw.rect(screen, COLOR_BOOT, rect)

    # Schwert zeichnen
    if sword_pos:
        sx, sy = sword_pos
        rect = pygame.Rect(sx * TILE_SIZE - cam_x + 8, sy * TILE_SIZE - cam_y + 8, PLAYER_SIZE, PLAYER_SIZE)
        pygame.draw.rect(screen, COLOR_SWORD, rect)

    # Gegner zeichnen
    for enemy in world.enemies:
        rect = pygame.Rect(enemy.x * TILE_SIZE - cam_x + 8, enemy.y * TILE_SIZE - cam_y + 8, PLAYER_SIZE, PLAYER_SIZE)
        pygame.draw.rect(screen, (200, 50, 50), rect)

    # Inventar zeichnen
    inv_x, inv_y, inv_size, padding = 10, 10, 32, 5
    for idx, item in enumerate(player_inventory):
        rect = pygame.Rect(inv_x + idx * (inv_size + padding), inv_y, inv_size, inv_size)
        pygame.draw.rect(screen, item["color"], rect)
        pygame.draw.rect(screen, (255, 255, 255), rect, 2)

    # Spieler zeichnen
    offset = (TILE_SIZE - PLAYER_SIZE) // 2
    player_rect = pygame.Rect(player_px - cam_x + offset, player_py - cam_y + offset, PLAYER_SIZE, PLAYER_SIZE)
    pygame.draw.rect(screen, COLOR_PLAYER, player_rect)

    # Schwert-Angriff Animation
    if player.is_attacking and player.attack_rect:
        ax, ay = player.attack_rect
        sword_rect = pygame.Rect(ax * TILE_SIZE - cam_x + offset, ay * TILE_SIZE - cam_y + offset, PLAYER_SIZE, PLAYER_SIZE)
        pygame.draw.rect(screen, (255, 200, 0), sword_rect)

    # Richtungs-Pfeil anzeigen
    arrow_size = 6
    arrow_x = player_rect.centerx + player.dir_x * 12
    arrow_y = player_rect.centery + player.dir_y * 12
    pygame.draw.circle(screen, (255, 255, 0), (arrow_x, arrow_y), arrow_size)

    # Fenster aktualisieren
    pygame.display.flip()
