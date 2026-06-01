import pygame

from core.settings import(
    WIDTH,
    rocket_speed,
    CYAN, SILVER, DARK_GRAY, LIGHT_BLUE,
    ORANGE, YELLOW, RED, WHITE,
)

class Rocket:

    def __init__(self, x: int, y: int) -> None:
        self.x: float = float(x)
        self.y: float = float(y)
        self.speed = rocket_speed

    # ── Input
    def handle_input(self) -> None:

        keys = pygame.key.get_pressed()
        if keys[pygame.K_LEFT] or keys[pygame.K_a]:
            self.x -= self.speed
        if keys[pygame.K_RIGHT] or keys[pygame.K_d]:
            self.x += self.speed
        self.x = max(30.0, min(float(WIDTH) - 30.0, self.x))
    
    # ── Draw 

    def draw(self, surf: pygame.Surface, tick: int) -> None:
        draw_rocket(surf, int(self.x), int(self.y), tick)

# ── Module-level drawing helper
def draw_rocket(surf: pygame.Surface, x:int, y: int, flame_tick: int) -> None:
    if flame_tick % 10 < 5:
        outer_pts = [(x, y+36), (x-10, y+52), (x,   y+44), (x+10, y+52)]
        inner_pts = [(x, y+36), (x- 5, y+46), (x,   y+44), (x+ 5, y+46)]
        outer_col, inner_col = ORANGE, YELLOW
    else:
        outer_pts = [(x, y+36), (x-14, y+58), (x,   y+48), (x+14, y+58)]
        inner_pts = [(x, y+36), (x- 6, y+48), (x,   y+46), (x+ 6, y+48)]
        outer_col, inner_col = RED, ORANGE

    pygame.draw.polygon(surf, outer_col, outer_pts)
    pygame.draw.polygon(surf, inner_col, inner_pts)

    # ── Nose cone
    nose = [(x, y-44), (x-14, y-22), (x+14, y-22)]
    pygame.draw.polygon(surf, CYAN,  nose)
    pygame.draw.polygon(surf, WHITE, nose, 2)

    # ── Fins 
    lfin = [(x-14, y+20), (x-28, y+36), (x-14, y+36)]
    rfin = [(x+14, y+20), (x+28, y+36), (x+14, y+36)]
    pygame.draw.polygon(surf, LIGHT_BLUE, lfin)
    pygame.draw.polygon(surf, WHITE,      lfin, 1)
    pygame.draw.polygon(surf, LIGHT_BLUE, rfin)
    pygame.draw.polygon(surf, WHITE,      rfin, 1)

    # ── Porthole window 
    pygame.draw.circle(surf, CYAN,           (x, y-4), 8)
    pygame.draw.circle(surf, WHITE,          (x, y-4), 8, 2)
    pygame.draw.circle(surf, (200, 240, 255),(x-2, y-6), 3)  
    