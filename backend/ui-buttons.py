from operator import index
import os
import tkinter as tk
from tkinter import filedialog
from command_recognition import get_voice_command
from control_music import load_song, play, pause, resume, stop, forward, backward, jump_to, set_current_song
from favorites import get_favorites, add_to_favorites


file_path = ""
favorites = []

def choose_song():
    global file_path
    if not file_path:
        file_path = filedialog.askopenfilename()
    if file_path:
        load_song(file_path)
        play()

def refresh_favorites():
    listbox.delete(0, tk.END)
    for path in get_favorites():
        name = os.path.basename(path)
        listbox.insert(tk.END, name)

def play_selected_favorite(event):
    selection = listbox.curselection()
    if not selection:
        return

    index = selection[0]
    path = get_favorites()[index]
    
    set_current_song(path)
    play(path)

# 🖥 UI
root = tk.Tk()
root.title("Music Player 🎵")
root.geometry("400x500")

status = tk.StringVar()
status.set("Sẵn sàng")

tk.Label(root, textvariable=status).pack(pady=10)

# Buttons
tk.Button(root, text="Choose Song", command=choose_song).pack(fill="x")
tk.Button(root, text="Play", command=play).pack(fill="x")
tk.Button(root, text="Pause", command=pause).pack(fill="x")
tk.Button(root, text="Stop", command=stop).pack(fill="x")
tk.Button(root, text="Resume", command=resume).pack(fill="x")
tk.Button(root, text="Skip +10s", command=lambda: forward(10)).pack(fill="x")
tk.Button(root, text="Skip -10s", command=lambda: backward(10)).pack(fill="x")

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
listbox.bind("<Double-Button-1>", play_selected_favorite)
refresh_favorites()

root.mainloop()