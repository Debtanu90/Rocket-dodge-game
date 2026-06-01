import pygame

_sounds: dict = {}
_music_playing = False

def load_sounds() -> None:
    pygame.mixer.init()
    try:
        _sounds["thrust"] = pygame.mixer.Sound("assets/sounds/thrust.wav")
        _sounds["explosion"] = pygame.mixer.Sound("assets/sounds/explosion.wav")
        _sounds["thrust"].set_volume(0.4)
        _sounds["explosion"].set_volume(0.8)
    except FileNotFoundError:
        pass

def play_music() -> None:
    pygame.mixer.music.load("assets/sounds/background.wav")
    pygame.mixer.music.set_volume(0.3)
    pygame.mixer.music.play(-1)

def play(name: str) -> None:
    if name in _sounds:
        _sounds[name].play()

def start_thrust() -> None:
    if "thrust" in _sounds:
        _sounds["thrust"].play(-1)

def stop_thrust() -> None:
    if "thrust" in _sounds:
        _sounds["thrust"].stop()