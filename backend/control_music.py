import threading
import vlc
import json
import os
from mp3PlayerProject2.backend.ai_analyzing import analyze_song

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

# FAVORITES
FAV_FILE = "favorites.json"

def load_favorites():
    if os.path.exists(FAV_FILE):
        with open(FAV_FILE, "r") as f:
            return json.load(f)
    return []

def save_favorites(favorites):
    with open(FAV_FILE, "w") as f:
        json.dump(favorites, f)

favorites = load_favorites()

def add_to_favorites(path):
    if path not in favorites:
        favorites.append(path)
        save_favorites(favorites)
        