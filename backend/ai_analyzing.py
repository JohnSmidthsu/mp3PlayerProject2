from dotenv import load_dotenv
import os
from google import genai
from google.genai import types
import time
import json

load_dotenv()
api_key = os.getenv("GEMINI_API_KEY")

if not api_key:
    raise ValueError("API key not found. Check your .env file.")

client = genai.Client(api_key=api_key)

sections = []

# --- ANALYZE SONG WITH AI ---
def analyze_song(song_path):
    global sections
    cache_file = song_path + ".json"
    
    # --- 1. Kiểm tra cache ---
    if os.path.exists(cache_file):
        with open(cache_file, "r") as f:
            sections.clear()
            sections.extend(json.load(f))
            return sections

    try:
        print(f"Đang tải lên và xử lý: {song_path}...")

        with open(song_path, "rb") as f:
            uploaded_file = client.files.upload(
                file=f,
                config={
                    "mime_type": "audio/mpeg"  # Chỉ định rõ định dạng tệp
                }
            )
        
        while uploaded_file.state == "PROCESSING":
            time.sleep(5)
            uploaded_file = client.files.get(name=uploaded_file.name)

        if uploaded_file.state == "FAILED":
            raise Exception("File processing failed on server.")

        response = client.models.generate_content(
            model="models/gemini-2.5-flash",
            contents=[
                """Analyze this song and return JSON with sections: intro, 1 chorus, bridge, outro. 
                Format: {"sections": [{"label": "chorus", "start_time": 40, "aliases": ["hook"]}]}""",
                uploaded_file
            ],
            config=types.GenerateContentConfig(
                response_mime_type="application/json" # Ép model trả về JSON chuẩn
            )
        )

        try:
            result = json.loads(response.text)
        except:
            print("❌ Invalid JSON:", response.text)
            sections.clear()
            return

        sections.clear()
        sections.extend(result.get("sections", []))

        print("✅ FINAL sections:", sections)

        # --- SAVE CACHE ---
        with open(cache_file, "w") as f:
            json.dump(sections, f, indent=2)

        return sections

    except Exception as e:
        print(f"Lỗi xử lý: {e}")
        return None


if __name__ == "__main__":
    test_path = "happier.mp3"  # put a real file here

    sections = analyze_song(test_path)

    print("Result:")
    print(sections)