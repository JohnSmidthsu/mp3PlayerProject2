import pygame
import tkinter as tk
from tkinter import filedialog
import speech_recognition as sr

# init
pygame.mixer.init()

file_path = ""
favorites = []

# ▶️ Play
def play():
    global file_path
    if not file_path:
        file_path = filedialog.askopenfilename()
    if file_path:
        pygame.mixer.music.load(file_path)
        pygame.mixer.music.play()
        status.set("Đang phát 🎵")

# ⏸ Pause
def pause():
    pygame.mixer.music.pause()
    status.set("Đã dừng ⏸")

# ▶️ Go (resume)
def go():
    pygame.mixer.music.unpause()
    status.set("Tiếp tục ▶️")

# ⏭ Skip
def skip(sec):
    pos = pygame.mixer.music.get_pos() // 1000
    new_pos = max(0, pos + sec)
    pygame.mixer.music.play(start=new_pos)
    status.set(f"Skip tới {new_pos}s")

# ⏩ Jump
def jump():
    try:
        sec = int(entry_jump.get())
        pygame.mixer.music.play(start=sec)
        status.set(f"Jump tới {sec}s")
    except:
        status.set("Nhập số giây hợp lệ")

# ❤️ Favorite
def favorite():
    pos = pygame.mixer.music.get_pos() // 1000
    favorites.append(pos)
    listbox.insert(tk.END, f"Favorite {len(favorites)}: {pos}s")

# 🎤 Wake (nghe 10s)
def wake():
    r = sr.Recognizer()
    with sr.Microphone() as source:
        status.set("Đang nghe 🎤...")
        audio = r.listen(source, phrase_time_limit=10)

    try:
        text = r.recognize_google(audio, language="vi-VN").lower()
        status.set(f"Bạn nói: {text}")

        if "play" in text or "phát" in text:
            play()
        elif "pause" in text or "dừng" in text:
            pause()
        elif "tiếp" in text or "go" in text:
            go()
        elif "skip" in text:
            skip(10)
        elif "lùi" in text:
            skip(-10)

    except:
        status.set("Không nghe rõ ❌")

# 🖥 UI
root = tk.Tk()
root.title("Music Player 🎵")
root.geometry("400x500")

status = tk.StringVar()
status.set("Sẵn sàng")

tk.Label(root, textvariable=status).pack(pady=10)

# Buttons
tk.Button(root, text="Play", command=play).pack(fill="x")
tk.Button(root, text="Pause", command=pause).pack(fill="x")
tk.Button(root, text="Go", command=go).pack(fill="x")
tk.Button(root, text="Skip +10s", command=lambda: skip(10)).pack(fill="x")
tk.Button(root, text="Skip -10s", command=lambda: skip(-10)).pack(fill="x")

# Jump
entry_jump = tk.Entry(root)
entry_jump.pack(fill="x", pady=5)
tk.Button(root, text="Jump (giây)", command=jump).pack(fill="x")

# Favorite
tk.Button(root, text="Favorite ❤️", command=favorite).pack(fill="x")

# Voice
tk.Button(root, text="Wake 🎤", command=wake).pack(fill="x")

# List favorites
listbox = tk.Listbox(root)
listbox.pack(fill="both", expand=True)

root.mainloop()