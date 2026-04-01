import os
import tkinter as tk
from tkinter import filedialog, simpledialog
from command_recognition import get_voice_command, parse_command
from control_music import jump, load_song, play, pause, resume, stop, forward, backward, jump_to, set_current_song, get_current_song, play_youtube
from favorites import get_favorites, add_to_favorites
from command_handler import handle_command
from ai_analyzing import sections


file_path = ""

# 🖥 UI
root = tk.Tk()
root.title("Music Player 🎵")
root.geometry("400x500")

status = tk.StringVar()
status.set("This is 'Hey my App'")

tk.Label(root, textvariable=status).pack(pady=10)

def choose_song():
    global file_path
    if not file_path:
        file_path = filedialog.askopenfilename()
    if file_path:
        load_song(file_path)
        play()
        update_now_playing() 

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
    
    load_song(path)
    play()
    update_now_playing()

def clear_status():
    status.set("")

def add_favorite_and_refresh():
    song = get_current_song()
    if song["path"]:
        path = song["path"]
    elif song["url"]:
        path = song["url"]
    else:     
        return

    success, msg = add_to_favorites(path)

    status.set(msg)
    root.after(2000, clear_status)

    if success:
        refresh_favorites()

def update_now_playing():
    song = get_current_song()

    if song and song["title"]:
        status.set(f"Now Playing: {song['title']}")
    else:
        status.set("")

def play_youtube_ui(root):
    url = simpledialog.askstring("YouTube", "Enter YouTube song:")
    if url:
        command = {"action": "PLAY_YOUTUBE", "value": url}
        handle_command(command, root)

def voice_control():
    command = get_voice_command()
    if command:
        handle_command(command, root)

def on_jump_click():
    text = entry_jump.get()

    command = parse_command(text, sections)

    if command["action"] == "JUMP":
        handle_command(command, root)
    else:
        print("Invalid jump input")

# Buttons
tk.Button(root, text="Choose Song", command=choose_song).pack(fill="x")
tk.Button(root, text="Choose song from YouTube", command=lambda: play_youtube_ui(root)).pack(fill="x")
tk.Button(root, text="Play", command=lambda: [play(), update_now_playing()]).pack(fill="x")
tk.Button(root, text="Pause", command=pause).pack(fill="x")
tk.Button(root, text="Stop", command=lambda: [stop(), update_now_playing()]).pack(fill="x")
tk.Button(root, text="Resume", command=resume).pack(fill="x")
tk.Button(root, text="Skip +10s", command=lambda: forward(10)).pack(fill="x")
tk.Button(root, text="Skip -10s", command=lambda: backward(10)).pack(fill="x")

# Jump
entry_jump = tk.Entry(root)
entry_jump.pack(fill="x", pady=5)
tk.Button(root, text="Jump", command=on_jump_click).pack(fill="x")

# Favorite
tk.Button(root, text="Favorite ❤️", command=add_favorite_and_refresh).pack(fill="x")

# Voice
tk.Button(root, text="Wake 🎤", command=voice_control).pack(fill="x")

# List favorites
listbox = tk.Listbox(root)
listbox.pack(fill="both", expand=True)
listbox.bind("<Double-Button-1>", play_selected_favorite)
refresh_favorites()

root.mainloop()