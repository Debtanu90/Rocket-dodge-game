import pygame 
import random
import math, sys

# pygame.init()
from core.settings import(
    WIDTH, HEIGHT, FPS, TITLE,
    rocket_speed,starting_lives,invincibility_frames,flash_duration, 
    base_obstacle_speed,spawn_interval_base,spawn_interval_min,
    speed_per_level,spawn_reduction,level_score_step,explosion_particle_count,
    ORANGE, RED, YELLOW, WHITE
)
from core.hud import draw_hud
from entities.rocket import Rocket
from entities.obstacle     import Obstacle
from entities.particle     import Particle
from background.star       import Star
from background.nebula     import Nebula, draw_space_gradient
from background.shooting_star import ShootingStar
from screens.title         import title_screen
from screens.game_over     import game_over_screen

from core.sounds import load_sounds, play_music, play, start_thrust, stop_thrust

# ── Background helpers
def _build_background():
    nebulae        = [Nebula() for _ in range(8)]
    stars          = [
        Star(layer)
        for layer in [1, 1, 1, 1, 1, 2, 2, 2, 3, 3]
        for _     in range(18)
    ]
    shooting_stars = [ShootingStar() for _ in range(6)]
    return nebulae, stars, shooting_stars

def _update_background(nebulae, stars, shooting_stars) -> None:
    for n in nebulae:  n.update()
    for s in stars: s.update()
    for ss in shooting_stars: ss.update()

def draw_background(surf, nebulae, stars, shooting_stars) -> None:
    draw_space_gradient(surf)
    for n in nebulae: n.draw(surf)
    for s in stars: s.draw(surf)
    for ss in shooting_stars: ss.draw(surf)

# ── One play-session
def _play(screen, clock, nebulae, stars, shooting_stars) -> int:
    rocket    = Rocket(WIDTH // 2, HEIGHT - 100)
    score     = 0
    lives     = starting_lives
    level     = 1
    tick      = 0
 
    obstacles : list[Obstacle] = []
    particles : list[Particle] = []
 
    spawn_timer = 0
    invincible  = 0
    flash_timer = 0

    running = True
    while running:
        clock.tick(FPS)

        # ── Events
        for event in pygame.event.get():
            if event.type == pygame.QUIT:
                pygame.quit(); sys.exit()

            if event.type == pygame.KEYDOWN and event.key == pygame.K_ESCAPE:
                pygame.quit(); sys.exit()

        # ── Advance tick / difficulty 
        tick +=1 
        score += 1
        level = 1 + score // level_score_step

        current_speed = base_obstacle_speed + level + speed_per_level
        spawn_interval = max(
            spawn_interval_min,
            spawn_interval_base - level*spawn_reduction,
        )

        # ── Player input
        rocket.handle_input()

        keys = pygame.key.get_pressed()
        if keys[pygame.K_LEFT] or keys[pygame.K_RIGHT] or keys[pygame.K_a] or keys[pygame.K_d]:
            start_thrust()
        else:
            stop_thrust()

        # ── Spawn obstacles
        spawn_timer += 1
        if spawn_timer >= spawn_interval:
            spawn_timer = 0
            count = 1+ level // 3
            for _ in range(count):
                obstacles.append(Obstacle(current_speed))

        # ── Update everything
        _update_background(nebulae, stars, shooting_stars)

        for obs in obstacles:
            obs.update()
            obstacles = [ o for o in obstacles if not o.off_screen()]

            for p in particles:
                p.update()
            particles  = [ p for p in particles if not p.dead()]

        # ── Collision detection
        if invincible > 0:
            invincible -= 1

        if invincible == 0:
            for obs in obstacles[:]:
                if obs.collides(rocket.x, rocket.y):
                    lives -= 1
                    invincible = invincibility_frames
                    flash_timer = flash_duration
                    obstacles.remove(obs)

                    play("explosion")
                    
                    # Spawn explosion particles
                    for _ in range(explosion_particle_count):
                        col = random.choice([ORANGE, RED, YELLOW, WHITE])
                        particles.append(Particle(rocket.x, rocket.y, col))
                    break
        # ── Render
        draw_background(screen, nebulae, stars, shooting_stars)

        for obs in obstacles:
            obs.draw(screen)
        for p in particles:
            p.draw(screen)

        # Red screen flash immediately after a hit
        if flash_timer > 0:
            flash_timer -= 1
            if flash_timer % 6 < 3:
                overlay = pygame.Surface((WIDTH, HEIGHT), pygame.SRCALPHA)
                overlay.fill((255, 60, 60, 60))
                screen.blit(overlay, (0,0))
        
        # Rocket blinks while invincible
        show_rocket = not (invincible > 0 and(invincible // 8) % 2 == 0)
        if show_rocket:
            rocket.draw(screen, tick)
        draw_hud(screen, score, lives, level)

        # ── Win condition
        if lives <= 0:
            running = False
        pygame.display.flip()

    return score

# ── Public entry point
def run_game() -> None:
    pygame.init()
    screen = pygame.display.set_mode((WIDTH,HEIGHT))
    pygame.display.set_caption(TITLE)
    clock = pygame.time.Clock()

    load_sounds()
    play_music()

    nebulae, stars, shooting_stars = _build_background()

    title_screen(screen, clock, nebulae, stars, shooting_stars)

    while True:
        score = _play(screen,clock, nebulae, stars, shooting_stars)
        again = game_over_screen(screen, clock, score,
                                 nebulae, stars, shooting_stars)
        if not again:
            break

    pygame.quit()


        

    


