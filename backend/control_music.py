import threading
import vlc
from ai_analyzing import analyze_song
import yt_dlp

player = vlc.MediaPlayer()
current_song = None

def load_song(path):
    global current_song
    current_song = path
   
    if player.is_playing():
        player.stop()

    media = vlc.Media(path)
    player.set_media(media)
    player.play()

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
    global current_song
    player.stop()
    current_song = None

def forward(seconds):
    current = player.get_time()
    player.set_time(current + seconds * 1000)

def backward(seconds):
    current = player.get_time()
    player.set_time(max(0, current - seconds * 1000))

def jump_to(seconds):
    player.set_time(seconds * 1000)

def set_current_song(path):
    current_song = path

def get_current_song():
    return current_song

def play_youtube(url):
    global player

    try:
        # Stop previous playback
        if player:
            player.stop()

        ydl_opts = {
            'format': 'bestaudio',
            'quiet': True
        }

        with yt_dlp.YoutubeDL(ydl_opts) as ydl:
            info = ydl.extract_info(url, download=False)
            audio_url = info['url']
            title = info.get('title', 'Unknown')

        player = vlc.MediaPlayer(audio_url)
        player.play()

        print("Playing:", title)

    except Exception as e:
        print("Error playing YouTube:", e)