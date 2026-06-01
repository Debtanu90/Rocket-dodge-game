import random
import pygame

from core.settings import WIDTH, HEIGHT, WHITE

class ShootingStar:

    def __init__(self) -> None:
        self.active = False
        self._reset()

    # ── Helpers 
    
    def _reset(self) -> None: 
        self.x    = float(random.randint(0, WIDTH))
        self.y    = float(random.randint(-50, HEIGHT // 3))
        self.vx   = random.uniform(-4.5, -0.8)
        self.vy   = random.uniform( 3.5,  8.0)
        self.life = random.randint(28, 72)
        self.age  = 0

    # ── Per-frame
    def update(self) -> None:
        if not self.active:
            # Small random chance to trigger each frame
            if random.random() < 0.003:
                self._reset()
                self.active = True
            return
 
        self.x   += self.vx
        self.y   += self.vy
        self.age += 1
 
        if self.age > self.life or self.x < 0 or self.y > HEIGHT:
            self.active = False

    def draw(self, surf: pygame.Surface) -> None:
        if not self.active:
            return 
        
        fade =  1.0 - self.age / max(1, self.life)
        trail = 22

        # Tail line (fading towards the leading dot)
        end_x = self.x - self.vx * (trail / 5)
        end_y = self.y - self.vy * (trail / 5)
        col   = (int(255 * fade), int(255 * fade), int(200 * fade))
        pygame.draw.line(surf, col,
                         (int(self.x), int(self.y)),
                         (int(end_x), int(end_y)), 2)
 
        # Bright leading dot
        bright = int(255 * fade)
        pygame.draw.circle(surf, (bright, bright, bright),
                           (int(self.x), int(self.y)), 2)


