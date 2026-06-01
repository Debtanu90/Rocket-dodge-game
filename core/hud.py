import pygame
from core.settings import(
    WIDTH,
    GOLD, CYAN, WHITE, SILVER,DARK_GRAY, LIGHT_BLUE,
    get_font,
)

def draw_hud(surf: pygame.Surface, score:int, lives:int, level: int) -> None:
    font_med = get_font("med")
    font_small = get_font("small")

    # ── Score (top-left)
    score_surf = font_med.render(f"Score: {score}", True, CYAN)
    surf.blit(score_surf, (16,22))

     # ── Level (below score)
    level_surf = font_small.render(f"Level {level}", True, CYAN)
    surf.blit(level_surf, (16,50))

    # ── Lives — mini rocket icons (top-right)
    icon_spacing = 38
    for i in range(lives):
        lx = WIDTH -36 -i*icon_spacing
        # Nose cone
        pygame.draw.polygon(
            surf, CYAN,
            [(lx, 18), (lx - 8, 32), (lx + 8, 32)],
        )
        # Body
        pygame.draw.rect(surf, SILVER, pygame.Rect(lx - 6, 32, 12, 14))
        # Left fin
        pygame.draw.polygon(
            surf, LIGHT_BLUE,
             [(lx - 6, 38), (lx - 14, 46), (lx - 6, 46)],
        )
        # Right fin
        pygame.draw.polygon(
            surf, LIGHT_BLUE,
            [(lx + 6, 38), (lx + 14, 46), (lx + 6, 46)],
        )
        # Flame flicker 
        pygame.draw.circle(surf, (255,140,0), (lx,47), 3)

    # "Lives:" label
    lbl = font_small.render("Lives:",True, WHITE)
    label_x = WIDTH - 36- lives*icon_spacing - lbl.get_width() - 6
    surf.blit(lbl, (label_x,28))