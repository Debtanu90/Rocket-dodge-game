import math
import random
import pygame

from core.settings import WIDTH, HEIGHT
from obstacles.asteroid      import Asteroid
from obstacles.broken_rocket import BrokenRocket
from obstacles.satellite     import Satellite
from obstacles.comet         import Comet

# Weighted pool — asteroids appear three times as often as the others.
_POOL = [
    "asteroid", "asteroid", "asteroid",
    "broken_rocket",
    "satellite",
    "comet",
]
 
class Obstacle:
    """
    Container for one falling obstacle.
 
    Attributes
    ----------
    x, y      : current screen position (float)
    speed     : downward speed in px / frame
    angle     : current rotation in radians
    rot_sp    : rotation speed in radians / frame
    vx        : horizontal drift speed (non-zero only for comets)
    radius    : collision radius (delegated from concrete impl)
    """
    def __init__(self, base_speed: float) -> None:
        kind = random.choice(_POOL)
 
        self.x      = float(random.randint(50, WIDTH - 50))
        self.y      = float(random.randint(-120, -30))
        self.speed  = base_speed + random.uniform(-0.5, 1.5)
        self.angle  = random.uniform(0.0, 2 * math.pi)
        self.rot_sp = random.uniform(-0.05, 0.05)
        self.vx     = random.uniform(-1.0, 1.0) if kind == "comet" else 0.0
 
        # Concrete type object
        if kind == "asteroid":
            self._impl = Asteroid(random.randint(18, 40))
        elif kind == "broken_rocket":
            self._impl = BrokenRocket()
        elif kind == "satellite":
            self._impl = Satellite()
        else:                          # comet
            self._impl = Comet()
 
        self.radius: int = self._impl.collision_radius
    
    # ── Per-frame update
    def update(self) -> None:
        self.y     += self.speed
        self.x     += self.vx
        self.angle += self.rot_sp
    
    # ── Rendering 
    
    def draw(self, surf: pygame.Surface) -> None:
        self._impl.draw(surf, int(self.x), int(self.y), self.angle, self.speed)

    # ── Helpers 
    def off_screen(self) -> bool:
        """True when the obstacle has moved fully outside the visible area."""
        return (
            self.y > HEIGHT + 80 or
            self.x < -80 or
            self.x > WIDTH + 80
        )
 
    def collides(self, rx: float, ry: float, margin: int = 22) -> bool:
        """Simple circle-vs-circle test against the rocket position."""
        return math.hypot(self.x - rx, self.y - ry) < self.radius + margin