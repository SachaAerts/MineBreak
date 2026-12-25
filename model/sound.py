import pygame

from pathlib import Path

BASE_DIR = Path(__file__).resolve().parent.parent
MUSICS_PATH = BASE_DIR / "assets" / "musics"

class Sound:
    def __init__(self, volume, selected_music):
        pygame.mixer.init()
        self.music_volume_level = volume # de 0.0 à 1.0
        self.selected_music = selected_music

    def start_music(self):
        pygame.mixer.music.load(MUSICS_PATH / self.selected_music)
        pygame.mixer.music.set_volume(self.music_volume_level)
        pygame.mixer.music.play(loops=-1)

    def set_volume(self, new_volume):
        self.music_volume_level = new_volume
        pygame.mixer.music.set_volume(new_volume)

    def change_music(self, new_selected_music):
        self.selected_music = new_selected_music

    @staticmethod
    def pause_music():
        pygame.mixer.music.pause()

    @staticmethod
    def unpause_music():
        pygame.mixer.music.unpause()

    @staticmethod
    def stop_music():
        pygame.mixer.music.stop()