import pygame

WIDTH, HEIGHT = 900,700
# screen = pygame.display.set_mode((WIDTH, HEIGHT))
# pygame.display.set_caption("🚀 Rocket Dodge — Survive the Cosmos!")
# clock = pygame.time.clock()
FPS = 60
TITLE  = "Rocket Dodge — Survive the Cosmos!"

BLACK        = (0,   0,   0)
WHITE        = (255, 255, 255)
YELLOW       = (255, 220,  50)
ORANGE       = (255, 140,   0)
RED          = (220,  50,  50)
CYAN         = ( 80, 220, 255)
PURPLE       = (140,  60, 220)
PINK         = (255,  80, 180)
LIGHT_BLUE   = (100, 180, 255)
DARK_BLUE    = ( 10,  10,  40)
GRAY         = (160, 160, 160)
DARK_GRAY    = ( 80,  80,  80)
SILVER       = (192, 192, 192)
GOLD         = (255, 200,   0)
GREEN        = ( 50, 220, 100)

# font_big = pygame.font.SysFont("Arial", 56, bold=True)
# font_med = pygame.font.sysFont("Arial", 32, bold=True)
# font_small = pygame.font.SysFont("Arial", 22)

rocket_speed =6
starting_lives = 3
invincibility_frames = 120
flash_duration = 30

base_obstacle_speed = 3.0
spawn_interval_base = 70
spawn_interval_min = 25
speed_per_level = 0.7
spawn_reduction = 5
level_score_step = 600

explosion_particle_count = 40

_fonts: dict = {}

def get_font(size: str) -> pygame.font.Font:
    if not _fonts:
        _fonts["big"] = pygame.font.SysFont("Arial", 56, bold=True)
        _fonts["med"] = pygame.font.SysFont("Arial", 56, bold=True)
        _fonts["small"] = pygame.font.SysFont("Arial", 22)
    return _fonts[size]
