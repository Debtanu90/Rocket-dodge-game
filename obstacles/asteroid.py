import math
import random
import pygame

# Rock colour palette
_COLOURS = [
    (110,  80,  60),
    ( 90,  70,  55),
    (130, 100,  70),
    ( 70,  60,  50),
    (100,  85,  65),
]

_OUTLINE = (30, 20, 10)
_CRATER  = (80, 60, 40)

class Asteroid:
    def __init__(self, radius: int) -> None:
        self.radius           = radius
        self.collision_radius = radius
        self.color            = random.choice(_COLOURS)
        self._seed            = random.randint(0, 99_999)

    # ── Drawing
    def draw(
        self,
        surf: pygame.Surface,
        x: int,
        y: int,
        angle: float,
        speed: float,   # unused but kept for interface parity
    ) -> None:
        rng    = random.Random(self._seed)
        n_pts  = 10
        pts: list[tuple[float, float]] = []

        for i in range(n_pts):
            a = angle + (2 * math.pi / n_pts) * i
            r = self.radius * rng.uniform(0.68, 1.0)
            pts.append((x + r * math.cos(a), y + r * math.sin(a)))
 
        pygame.draw.polygon(surf, self.color,   pts)
        pygame.draw.polygon(surf, _OUTLINE,     pts, 2)

        # Craters — use a different seed offset so they don't correlate
        rng2 = random.Random(self._seed + 7)
        half = int(self.radius * 0.4)
        for _ in range(3):
            cx = x + rng2.randint(-half, half)
            cy = y + rng2.randint(-half, half)
            cr = rng2.randint(3, max(4, int(self.radius * 0.25)))
            pygame.draw.circle(surf, _OUTLINE, (cx, cy), cr)
            pygame.draw.circle(surf, _CRATER,  (cx, cy), cr, 1)