import random
import pygame

class Particle:

    def __init__(self, x: float, y:float, color: tuple) -> None:
        self.x     = x + random.uniform(-15.0, 15.0)
        self.y     = y + random.uniform(-15.0, 15.0)
        self.vx    = random.uniform(-4.0,  4.0)
        self.vy    = random.uniform(-4.0,  4.0)
        self.life  = random.randint(20, 50)
        self.age   = 0
        self.color = color
        self.size  = random.randint(2, 6)

    # ── Update
    def update(self) -> None:
        self.x   += self.vx
        self.y   += self.vy
        self.vy  += 0.12      # slight downward gravity
        self.age += 1

    # ── Draw
    def draw(self, surf: pygame.Surface) -> None:
        fade  = 1.0 - self.age / max(1, self.life)
        alpha = int(255 * fade)
        s = pygame.Surface((self.size * 2, self.size * 2), pygame.SRCALPHA)
        pygame.draw.circle(
            s,
            self.color,
            (self.size, self.size),
            self.size,
        )
        s.set_alpha(alpha)
        surf.blit(s, (int(self.x) - self.size, int(self.y) - self.size))

    # ── Lifecycle
    def dead(self) -> bool:
        return self.age >= self.life