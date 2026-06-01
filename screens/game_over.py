import sys
import pygame

from core.settings import WIDTH, HEIGHT, RED, GOLD, CYAN, WHITE, get_font
from background.nebula import draw_space_gradient

def game_over_screen(
        screen: pygame.Surface,
        clock: pygame.time.Clock,
        score: int,
        nebulae, stars, shooting_stars,

) -> bool:
    font_big   = get_font("big")
    font_med   = get_font("med")
    font_small = get_font("small")

    tick = 0

    while True:
        clock.tick(60)

        # ── Events
        for event in pygame.event.get():
            if event.type == pygame.QUIT:
                pygame.quit(); sys.exit()
            if event.type == pygame.KEYDOWN:
                if event.key in  (pygame.K_RETURN, pygame.K_SPACE):
                    return True
                if event.key == pygame.K_ESCAPE:
                    return False
                
        # ── Background update
        for n  in nebulae:n.update()
        for s  in stars:s.update()
        for ss in shooting_stars: ss.update()
        tick += 1

        # ── Draw
        draw_space_gradient(screen)
        for n  in nebulae:n.draw(screen)
        for s  in stars:s.draw(screen)
        for ss in shooting_stars: ss.draw(screen)
 
        mid_y = HEIGHT // 2
 
        _shadow_text(screen, font_big,   "GAME  OVER",       RED,   mid_y - 90)
        _shadow_text(screen, font_med,   f"Score:  {score}", GOLD,  mid_y - 10)
        _shadow_text(screen, font_small, "Your rocket didn't make it …",
                     WHITE, mid_y + 40)
        
        # Pulsing restart prompt
        if (tick // 28) % 2 == 0:
            _shadow_text(screen, font_med,
                         "SPACE = Play Again     ESC = Quit",
                         CYAN, mid_y + 80
                         )
            
        pygame.display.flip()

 
# ── Utility

def  _shadow_text(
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
