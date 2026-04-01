from control_music import jump, play, pause, stop, forward, backward, jump_to, set_current_song, play_youtube
from favorites import add_to_favorites
from favorites import get_favorites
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

    elif action == "JUMP":
        value = command.get("value")
        jump(value)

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

    elif action in ["PLAY_SONG", "PLAY_YOUTUBE"]:
        query = command.get("value")
        title = play_youtube(query)

        if root and title:
            # update UI
            from ui_buttons import update_now_playing_text
            update_now_playing_text(root, title)

    else:
        print("Unknown command")