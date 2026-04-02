import os
import json

FAV_FILE = "favorites.json"

def load_favorites():
    if os.path.exists(FAV_FILE):
        try:
            with open(FAV_FILE, "r") as f:
                return json.load(f)
        except json.JSONDecodeError:
            return []
    return []

def save_favorites(favorites):
    with open(FAV_FILE, "w") as f:
        json.dump(favorites, f, indent=2)

favorites = load_favorites()

def add_to_favorites(path):
    if not path:
        return False, "No song selected"

    if path in favorites:
        return False, "Already in favorites"

    favorites.append(path)
    save_favorites(favorites)
    return True, "Added to favorites"

def get_favorites():
    return favorites