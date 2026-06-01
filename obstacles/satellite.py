import math
import pygame

from core.settings import SILVER, DARK_GRAY, CYAN, GRAY

class Satellite:

    collision_radius = 26

    def draw(self, surf: pygame.Surface,
            x: int,
            y:int,
            angle: float,
            speed: float,) -> None:
        ca, sa = math.cos(angle) , math.sin(angle)

        def r(px: float, py: float) -> tuple[int, int]:
            return (
                int(x + px * ca - py * sa),
                int(y + px * sa + py * ca),
            )
        
        # ── Central body
        body = [r(-12, -8), r(12, -8), r(12, 8), r(-12, 8)]
        pygame.draw.polygon(surf, SILVER,    body)
        pygame.draw.polygon(surf, DARK_GRAY, body, 2)
 
        # Detail stripe across the middle of the body
        pygame.draw.line(surf, DARK_GRAY, r(-12, 0), r(12, 0), 1)

        #---Left solar panel
        lp = [r(-12, -6), r(-30, -6), r(-30, 6), r(-12, 6)]
        pygame.draw.polygon(surf, (25, 75, 170), lp)
        pygame.draw.polygon(surf, CYAN,lp, 1)
        for gx in (-16, -20, -24):
            pygame.draw.line(surf, CYAN, r(gx, -6), r(gx, 6), 1)

        # ── Right solar panel
        rp = [r(12, -6), r(30, -6), r(30, 6), r(12, 6)]
        pygame.draw.polygon(surf, (25, 75, 170), rp)
        pygame.draw.polygon(surf, CYAN, rp, 1)
        for gx in (16, 20, 24):
            pygame.draw.line(surf, CYAN, r(gx, -6), r(gx, 6), 1)

        # ── Antenna mast
        pygame.draw.line(surf, GRAY, r(0, -8), r(0, -18), 2)

        # ── Dish 
        pygame.draw.circle(surf, GRAY,      r(0, -18), 7)
        pygame.draw.circle(surf, DARK_GRAY, r(0, -18), 7, 1)
        pygame.draw.circle(surf, DARK_GRAY, r(0, -18), 3)

        