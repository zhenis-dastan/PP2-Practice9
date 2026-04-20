# player.py
import pygame
import os
import random

class Music:
    def __init__(self):
        self.playlist = []
        self.current_track = 0
        self.is_playing = False
        self.is_paused = False
        self.volume = 0.5
        pygame.mixer.music.set_volume(self.volume)

        BASE_DIR = os.path.dirname(os.path.abspath(__file__))
        music_folder = os.path.join(BASE_DIR, "music")

        if os.path.exists(music_folder):
            for f in sorted(os.listdir(music_folder)):
                if f.endswith((".mp3", ".wav")):
                    self.playlist.append(os.path.join(music_folder, f))

    def play(self):
        if not self.playlist:
            return
        pygame.mixer.music.load(self.playlist[self.current_track])
        pygame.mixer.music.play()
        self.is_playing = True
        self.is_paused = False

    def stop(self):
        pygame.mixer.music.stop()
        self.is_playing = False
        self.is_paused = False

    def pause(self):
        if self.is_playing and not self.is_paused:
            pygame.mixer.music.pause()
            self.is_paused = True
        elif self.is_paused:
            pygame.mixer.music.unpause()
            self.is_paused = False

    def next(self):
        if not self.playlist:
            return
        self.current_track = (self.current_track + 1) % len(self.playlist)
        if self.is_playing:
            self.play()

    def back(self):
        if not self.playlist:
            return
        self.current_track = (self.current_track - 1) % len(self.playlist)
        if self.is_playing:
            self.play()

    def shuffle(self):
        if not self.playlist:
            return
        self.current_track = random.randint(0, len(self.playlist) - 1)
        self.play()

    def volume_up(self):
        self.volume = min(1.0, self.volume + 0.1)
        pygame.mixer.music.set_volume(self.volume)

    def volume_down(self):
        self.volume = max(0.0, self.volume - 0.1)
        pygame.mixer.music.set_volume(self.volume)

    def get_current_track_name(self):
        if not self.playlist:
            return "Нет треков"
        return os.path.basename(self.playlist[self.current_track])

    def get_status(self):
        if self.is_paused:
            return "⏸ Paused"
        elif self.is_playing:
            return "▶ Playing"
        else:
            return "■ Stopped"

    def get_volume_bar(self):
        filled = int(self.volume * 10)
        return "█" * filled + "░" * (10 - filled)
