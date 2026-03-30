import vlc

player = vlc.MediaPlayer()

def load_song(path):
    player.set_media(vlc.Media(path))

def play():
    player.play()

def pause():
    player.pause()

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