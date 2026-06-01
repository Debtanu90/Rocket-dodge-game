import pygame 

from core.settings import WHITE, YELLOW, ORANGE

class Comet:

    collision_radius = 6

    def draw(self, surf: pygame.Surface,
            x: int,
            y:int,
            angle: float,
            speed: float,) -> None:
        tail_len  = int(55 + speed * 3)

        # Draw tail from far end to head, fading in brightness
        step = 4
        for i in range(tail_len, 0, -step):
            t         = 1.0 - i / tail_len          # 0 at tip, 1 at head
            alpha     = int(210 * t)
            r_chan    = min(255, 120 + alpha)
            g_chan    = min(255,  80 + alpha // 2)
            b_chan    = 40
            thickness = max(1, int(t * 5))
            end_x     = x + i // 4
            end_y     = y - i
            pygame.draw.line(
                surf, (r_chan, g_chan, b_chan),
                (x, y), (end_x, end_y), thickness,
            )

        # Outer glow ring
        pygame.draw.circle(surf, ORANGE, (x, y), 7)
        # Core
        pygame.draw.circle(surf, WHITE,  (x, y), 5)
        pygame.draw.circle(surf, YELLOW, (x, y), 3)
        # Bright centre point
        pygame.draw.circle(surf, WHITE,  (x, y), 1)

