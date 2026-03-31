import threading
import vlc
import json
import os
from ai_analyzing import analyze_song

player = vlc.MediaPlayer()
current_song = None

def load_song(path):
    global current_song
    current_song = path
    player.set_media(vlc.Media(path))

    # run AI in background
    threading.Thread(target=analyze_song, args=(path,)).start()

def play():
    player.set_time(0)
    player.play()

def pause():
    player.pause()

def resume():
    if not player.is_playing():
        player.play()

def stop():
    player.stop()

def forward(seconds):
    current = player.get_time()
    player.set_time(current + seconds * 1000)

def backward(seconds):
    current = player.get_time()
    player.set_time(max(0, current - seconds * 1000))

def jump_to(seconds):
    player.set_time(seconds * 1000)

current_song_path = None

def set_current_song(path):
    global current_song_path
    current_song_path = path

def get_current_song():
    return current_song_path

    
        