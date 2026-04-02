import speech_recognition as sr
import re
import sounddevice as sd
from scipy.io.wavfile import write

r = sr.Recognizer()
m = sr.Microphone()

with m as source:
    r.adjust_for_ambient_noise(source, duration=1)

def recognize_command():
    try:
        with m as source:
            print("Listening...")
            audio = r.listen(source)  # wait max 5s for speech

        text = r.recognize_google(audio)
        return text.lower()

    except sr.WaitTimeoutError:
        print("The app didn't catch what you said")
        return None

    except sr.UnknownValueError:
        print("Could not understand audio")
        return None

    except sr.RequestError:
        print("API unavailable")
        return None
    
    except Exception as e:
        print("Unexpected error:", e)
        return None

def clean_text(text):
    if not text:
        return text

    text = text.replace("for word", "forward")
    text = text.replace("back word", "backward")

    return text

def parse_command(text, sections=None):
    if not text:
        return {"action": "NONE"}

    text = text.lower()

    # ---- FORWARD ----
    match = re.search(r"(forward|fast|skip)\s+(\d+)", text)
    if match:
        return {"action": "FORWARD", "value": int(match.group(2))}

    # ---- BACKWARD ----
    match = re.search(r"(back|backward)\s+(\d+)", text)
    if match:
        return {"action": "BACKWARD", "value": -int(match.group(2))}
            
    # --- ADD TO FAVORITES ---
    if "favorite" in text and "add" in text:
        return {"action": "ADD_FAVORITE"}

    # --- PLAY FAVORITES ---
    if "favorite" in text or "play favorites" in text:
        return {"action": "PLAY_FAVORITE"}

    # ---- PLAY YOUTUBE URL ----
    match = re.search(r"(https?://\S+)", text)
    if match:
        return {"action": "PLAY_YOUTUBE", "value": match.group(1)}
    
    # If text mentions "youtube" but no URL, treat the rest as query
    if "youtube" in text:
        # Remove "play" and "on youtube" from the command to extract query
        query = re.sub(r"play\s+", "", text)
        query = re.sub(r"\s+on youtube", "", query)
        query = query.strip()
        if query:
            return {"action": "PLAY_YOUTUBE", "value": query}

    
    # ---- PLAY SONG NAME ----
    match = re.search(r"play (.+)", text)
    if match:
        return {"action": "PLAY_SONG", "value": match.group(1)}

    
        # ---- JUMP ----
    match = re.search(r"(jump to|go to|move to)?\s*(.+)", text)
    if match:
        value = match.group(2).strip()

    # if it's number, time, or possible section → treat as jump
    if value:
        return {"action": "JUMP", "value": value}
            
    # ---- BASIC ----
    if "play" in text:
        return {"action": "PLAY"}

    if "pause" in text:
        return {"action": "PAUSE"}

    if "stop" in text:
        return {"action": "STOP"}
    
    if "resume" in text:
        return {"action": "RESUME"}

    return {"action": "UNKNOWN"}


def get_voice_command(sections=None):
    command = recognize_command()
    command = clean_text(command)
    print(command)
    print(parse_command(command, sections))
    return parse_command(command, sections)

if "__main__" == __name__:
    command = recognize_command()

    if command:
        print(f"You said: {command}")
        print(parse_command(command))