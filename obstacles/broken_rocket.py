import math
import random
import pygame

from core.settings import DARK_GRAY, RED, ORANGE, YELLOW, GRAY

class BrokenRocket:

    collision_radius = 24

    def draw(
            self, surf: pygame.Surface,
            x: int,
            y:int,
            angle: float,
            speed: float,

    )-> None:
        
        ca, sa = math.cos(angle), math.sin(angle)

        def r(px: float, py: float) -> tuple[int, int]:
            return (
                int(x + px * ca - py * sa),
                int(y + px * sa + py * ca),
            )
        
        # Main body fragment
        body = [r(-10, -20), r(10, -20), r(12, 10), r(-12, 10)]
        pygame.draw.polygon(surf, DARK_GRAY, body)
        pygame.draw.polygon(surf, RED,       body, 2)
 
        # Score line (battle damage)
        pygame.draw.line(surf, RED, r(-6, -15), r(3, 0), 1)
 
        # Torn nose piece
        nose = [r(-6, -20), r(6, -20), r(0, -34)]
        pygame.draw.polygon(surf, ORANGE, nose)
        pygame.draw.polygon(surf, YELLOW, nose, 1)
 
        # Debris arms
        pygame.draw.line(surf, GRAY, r(-12,  5), r(-22, 18), 2)
        pygame.draw.line(surf, GRAY, r( 12,  5), r( 22, 18), 2)

        # Random sparks 
        for _ in range(5):
            sx = x + random.randint(-18, 18)
            sy = y + random.randint(-18, 18)
            col = YELLOW if random.random() > 0.45 else ORANGE
            pygame.draw.circle(surf, col, (sx, sy), random.randint(1, 3))