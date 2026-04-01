import threading
import vlc
import ai_analyzing as ai
import yt_dlp
import os

player = vlc.MediaPlayer()
current_song = {
    "type": None,   # "local" or "youtube"
    "title": None,
    "path": None,
    "url": None
}

def load_song(path):
    global current_song
   
    if player.is_playing():
        player.stop()

    media = vlc.Media(path)
    player.set_media(media)
    player.play()

    current_song = {
        "type": "local",
        "title": os.path.basename(path),
        "path": path,
        "url": None
    }

    # run AI in background
    threading.Thread(target=ai.analyze_song, args=(path,)).start()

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

def jump(value):
    if not value:
        print("Empty jump")
        return

    value = value.strip().lower()

    # --- seconds ---
    try:
        seconds = int(value)
        jump_to(seconds)
        return
    except:
        pass

    # --- mm:ss ---
    if ":" in value:
        try:
            m, s = value.split(":")
            seconds = int(m) * 60 + int(s)
            jump_to(seconds)
            return
        except:
            pass

    if not ai.sections:
        print("⚠ Sections not ready yet")
        return

    for sec in ai.sections:
        label = sec["label"].lower()
        aliases = [a.lower() for a in sec.get("aliases", [])]

        if value in label or any(value in a for a in aliases):
            jump_to(sec["start_time"])
            return

    print("❌ Invalid jump input:", value)

def set_current_song(path):
    current_song = path

def get_current_song():
    return current_song

def play_youtube(query):
    global player

    try:
        if player:
            player.stop()

        ydl_opts = {
            'format': 'bestaudio',
            'quiet': True
        }

        with yt_dlp.YoutubeDL(ydl_opts) as ydl:
            if query.startswith("http"):
                info = ydl.extract_info(query, download=False)
            else:
                info = ydl.extract_info(f"ytsearch:{query}", download=False)
                info = info['entries'][0]

            audio_url = info['url']
            title = info.get('title', 'Unknown')

        player = vlc.MediaPlayer(audio_url)
        player.play()

        print("Playing:", title)

        current_song = {
            "type": "youtube",
            "title": title,
            "path": None,
            "url": query
        }
        
        return title

    except Exception as e:
        print("Error:", e)
        return None
    