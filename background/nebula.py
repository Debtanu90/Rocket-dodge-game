import random
import pygame

from core.settings import WIDTH, HEIGHT, DARK_BLUE

# Colour hues for nebula clouds
_HUES = [
    ( 80,  20, 120),   # violet
    ( 20,  60, 120),   # deep blue
    (120,  40,  20),   # burnt orange
    ( 20, 100,  80),   # teal
    ( 60,  10, 100),   # dark purple
]

class Nebula:

    def __init__(self) -> None:
        self.x     = float(random.randint(0, WIDTH))
        self.y     = float(random.randint(0, HEIGHT))
        self.rx    = random.randint(60, 150)    # horizontal radius
        self.ry    = random.randint(40, 110)    # vertical radius
        self.color = random.choice(_HUES)
        self.alpha = random.randint(16, 42)     # peak alpha of the cloud
        self.drift = random.uniform(-0.12, 0.12)

        # Pre-render cloud onto its own surface once
        self._surf = pygame.Surface((self.rx * 2, self.ry * 2), pygame.SRCALPHA)
        self._render()

    # ── Pre-rendering

    def _render(self) -> None:

        self._surf.fill((0, 0, 0, 0))
        min_r = min(self.rx, self.ry)
 
        for r in range(min_r, 0, -4):
            t   = r / min_r                          # 1 at centre, 0 at edge
            a   = min(80, int(self.alpha * (1 - t) * 2.8))
            col = (*self.color, a)
 
            ex = int(2 * r * self.rx / min_r)
            ey = int(2 * r * self.ry / min_r)
            ox = self.rx - int(r * self.rx / min_r)
            oy = self.ry - int(r * self.ry / min_r)
 
            pygame.draw.ellipse(self._surf, col, (ox, oy, ex, ey))

    # ── Per-frame

    def update(self) -> None:
        self.y += 0.15
        self.x += self.drift
        if self.y - self.ry > HEIGHT:
            self.y  = float(-self.ry)
            self.x  = float(random.randint(0, WIDTH))
    
    def draw(self, surf: pygame.Surface) -> None:
        surf.blit(self._surf, (int(self.x - self.rx), int(self.y - self.ry)))

# ── Module-level gradient helper

def draw_space_gradient(surf: pygame.Surface) -> None:

    for yy in range(0, HEIGHT, 4):
        t = yy / HEIGHT
        r = int(DARK_BLUE[0] + (10  - DARK_BLUE[0]) * t)
        g = int(DARK_BLUE[1] + ( 0  - DARK_BLUE[1]) * t)
        b = int(DARK_BLUE[2] + (30  - DARK_BLUE[2]) * t)
        pygame.draw.line(surf, (r, g, b), (0, yy), (WIDTH, yy), 4)