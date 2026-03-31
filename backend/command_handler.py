from control_music import play, pause, stop, forward, backward, jump_to, set_current_song
from mp3PlayerProject2.backend.favorites import add_to_favorites
from favorites import get_favorites
from ui_buttons import play_youtube_ui
import random

current_song_path = None

def handle_command(command, root=None):
    global current_song_path

    action = command.get("action")

    if action == "PLAY":
        play()
    
    elif action == "PAUSE":
        pause()
    
    elif action == "STOP":
        stop()
        set_current_song(None)

    elif action == "FORWARD":
        forward(command["value"])

    elif action == "BACKWARD":
        backward(command["value"])

    elif action == "JUMP_TO":
        jump_to(command["value"])

    elif action == "ADD_FAVORITE":
        success, message = add_to_favorites(current_song_path)

    elif action == "PLAY_FAVORITE":
        favs = get_favorites()
        
        if not favs:
            print("No favorites yet")
            return

        path = random.choice(favs)

        set_current_song(path)
        play(path)

    elif action == "PLAY_YOUTUBE":
        play_youtube_ui(root)

    else:
        print("Unknown command")