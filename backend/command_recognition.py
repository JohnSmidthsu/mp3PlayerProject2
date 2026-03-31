import speech_recognition as sr
import re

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

def parse_command(text, sections=None):
    if not text:
        return {"action": "NONE"}

    text = text.lower()

    # ---- FORWARD ----
    match = re.search(r"(forward|fast)\s+(\d+)", text)
    if match:
        return {"action": "FORWARD", "value": int(match.group(2))}

    # ---- BACKWARD ----
    match = re.search(r"(back)\s+(\d+)", text)
    if match:
        return {"action": "BACKWARD", "value": -int(match.group(2))}

    # ---- JUMP TO SECTION ----
    if "jump" in text or "go to" in text or "move to" in text:
        for sec in sections:
            label = sec["label"].lower()
            aliases = [a.lower() for a in sec.get("aliases", [])]

            # check label + aliases
            if label in text or any(alias in text for alias in aliases):
                return {"action": "JUMP_TO", "value": sec["start_time"]}
            
    # --- PLAY FAVORITES ---
    if "favorite" in text or "play favorites" in text:
        return {"action": "PLAY_FAVORITE"}
    
    # --- PLAY FROM YOUTUBE ---
    if "youtube" in text:
        return {"action": "PLAY_YOUTUBE"}
            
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
    return parse_command(command, sections)

if "__main__" == __name__:
    command = recognize_command()

    if command:
        print(f"You said: {command}")
        print(parse_command(command))