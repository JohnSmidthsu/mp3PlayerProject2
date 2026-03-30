import speech_recognition as sr

r = sr.Recognizer()
m = sr.Microphone()

with m as source:
    r.adjust_for_ambient_noise(source, duration=1)


def recognize_command():
    try:
        with m as source:
            print("Listening...")
            audio = r.listen(source, timeout=5)  # wait max 5s for speech

        text = r.recognize_google(audio)
        return text.lower()

    except sr.WaitTimeoutError:
        print("The app didn't catch what you said)")
        return None

    except sr.UnknownValueError:
        print("Could not understand audio")
        return None

    except sr.RequestError:
        print("API unavailable")
        return None

def parse_command(command):
    if "play" in command:
        return "play"
    elif "pause" in command:
        return "pause"
    elif "resume" in command:
        return "go"
    elif "skip" in command:
        return "skip"
    elif "jump" in command:
        return "jump"
    elif "favorite" in command:
        return "favorite"
    else:
        return None

if "__main__" == __name__:
    command = recognize_command()

    if command:
        print(f"You said: {command}")