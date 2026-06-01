import math
import random
import pygame

from core.settings import WIDTH, HEIGHT, WHITE, CYAN, YELLOW

_TINTS = [
    WHITE,
    CYAN,
    YELLOW,
    (255, 220, 255),   
    (180, 220, 255),   
]

class Star:

    def __init__(self, layer: int) -> None:
        if layer not in (1, 2, 3):
            raise ValueError("layer must be 1, 2 or 3")
        
        self.layer         = layer
        self.x             = float(random.randint(0, WIDTH))
        self.y             = float(random.randint(0, HEIGHT))
        self.size          = layer                          # radius in pixels
        self.speed         = 0.3 * layer                   # px / frame
        self.twinkle_phase = random.uniform(0.0, 2 * math.pi)
        self.twinkle_speed = random.uniform(0.03, 0.08)
        self.base_bright   = random.randint(130, 255)
        self.tint          = random.choice(_TINTS)

    # ── Update
    def update(self) -> None:
        self.y             += self.speed
        self.twinkle_phase += self.twinkle_speed
        if self.y > HEIGHT:
            self.y  = 0.0
            self.x  = float(random.randint(0, WIDTH))

    # ── Draw
    def draw(self, surf: pygame.Surface) -> None:
        # Modulate brightness by twinkle sine wave
        mod   = 0.65 + 0.35 * math.sin(self.twinkle_phase)
        bright = int(self.base_bright * mod)
        col   = tuple(min(255, int(c * bright / 255)) for c in self.tint)
        pygame.draw.circle(surf, col, (int(self.x), int(self.y)), self.size)
    
