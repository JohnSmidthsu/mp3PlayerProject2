import tkinter as tk
from tkinter import filedialog
import speech_recognition as sr
from command_recognition import get_voice_command
from control_music import load_song, play, pause, resume, stop, forward, backward, jump_to, add_to_favorites


file_path = ""
favorites = []

def choose_song():
    path = filedialog.askopenfilename(
        filetypes=[("Audio Files", "*.mp3")]
    )
    if path:
        load_song(path)

# 🖥 UI
root = tk.Tk()
root.title("Music Player 🎵")
root.geometry("400x500")

status = tk.StringVar()
status.set("Sẵn sàng")

tk.Label(root, textvariable=status).pack(pady=10)

# Buttons
tk.Button(root, text="Choose Song", command=choose_song).pack()
tk.Button(root, text="Play", command=play).pack(fill="x")
tk.Button(root, text="Pause", command=pause).pack(fill="x")
tk.Button(root, text="Stop", command=stop).pack(fill="x")
tk.Button(root, text="Resume", command=resume).pack(fill="x")
tk.Button(root, text="Skip +10s", command=lambda: forward(10)).pack(fill="x")
tk.Button(root, text="Skip -10s", command=lambda: backward(-10)).pack(fill="x")

# Jump
entry_jump = tk.Entry(root)
entry_jump.pack(fill="x", pady=5)
tk.Button(root, text="Jump (giây)", command=lambda: jump_to(int(entry_jump.get()))).pack(fill="x")

# Favorite
tk.Button(root, text="Favorite ❤️", command=lambda: add_to_favorites(file_path)).pack(fill="x")

# Voice
tk.Button(root, text="Wake 🎤", command=get_voice_command).pack(fill="x")

# List favorites
listbox = tk.Listbox(root)
listbox.pack(fill="both", expand=True)

root.mainloop()