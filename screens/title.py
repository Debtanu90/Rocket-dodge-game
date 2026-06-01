import math
import sys
import pygame

from core.settings import WIDTH, HEIGHT, CYAN, YELLOW, WHITE, GREEN, get_font
from entities.rocket import draw_rocket
from background.nebula import draw_space_gradient

def title_screen(
        screen: pygame.Surface,clock:  pygame.time.Clock,
        nebulae,
    stars,
    shooting_stars,

) -> None:
    font_big   = get_font("big")
    font_med   = get_font("med")
    font_small = get_font("small")
 
    tick = 0
    #Rocket hovers above the vertical centre of the screen
    rx   = WIDTH  // 2
    ry   = HEIGHT // 2 - 90

    while True:
        clock.tick(60)
        
        # ── Events
        for event in pygame.event.get():
            if event.type == pygame.QUIT:
                pygame.quit(); sys.exit()
            if event.type == pygame.KEYDOWN:
                if event.key in (pygame.K_RETURN, pygame.K_SPACE):
                    return 
                if event.key == pygame.K_ESCAPE:
                    pygame.quit(); sys.exit()

        # ── Background update
        for n in nebulae: n.update()
        for s in stars: s.update()
        for ss in shooting_stars: ss.update()
        tick += 1

        # ── Background draw
        draw_space_gradient(screen)
        for n  in nebulae:n.draw(screen)
        for s  in stars:s.draw(screen)
        for ss in shooting_stars: ss.draw(screen)

        # ── Hovering rocket (gentle sine bob)
        hover_y = ry + int(9 * math.sin(tick * 0.04))
        draw_rocket(screen, rx, hover_y, tick)

        # ── Text
        centre_y = HEIGHT // 2 + 10
        _shadow_text(screen, font_big,   "ROCKET DODGE",             CYAN,   centre_y)
        _shadow_text(screen, font_small, "Survive the Cosmos!",      YELLOW, centre_y + 66)
        _shadow_text(screen, font_small, "Arrow Keys  /  A & D  to Move", WHITE, centre_y + 94)
 
        # Pulsing prompt — visible for 25 frames, hidden for 25 frames
        if (tick // 25) % 2 == 0:
            _shadow_text(screen, font_med,
                         "Press  SPACE  or  ENTER  to Start",
                         GREEN, centre_y + 136)
 
        pygame.display.flip()


# ── Utility

def _shadow_text(
        surf: pygame.Surface,
        font: pygame.font.Font,
        text: str,
        color: tuple,
        y: int,

) -> None:
    shadow = font.render(text, True, (0, 0, 0))
    img    = font.render(text, True, color)
    cx     = WIDTH // 2
    surf.blit(shadow, (cx - shadow.get_width() // 2 + 2, y + 2))
    surf.blit(img,    (cx - img.get_width()    // 2,     y))

    