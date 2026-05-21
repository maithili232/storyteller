import os
import sys
import subprocess
import openai
from utils.config import CATEGORY_VOICES


def narrate_story(story: str, category: str) -> None:
    voice = CATEGORY_VOICES.get(category, "nova")
    client = openai.OpenAI(api_key=os.getenv("OPENAI_API_KEY"))
    audio_path = "story_narration.mp3"

    print("Generating narration...")
    with client.audio.speech.with_streaming_response.create(
        model="tts-1",
        voice=voice,
        input=story,
    ) as response:
        response.stream_to_file(audio_path)

    print(f"Playing narration (voice: {voice})...")
    if sys.platform == "win32":
        os.startfile(audio_path)
    elif sys.platform == "darwin":
        subprocess.Popen(["afplay", audio_path])
    else:
        subprocess.Popen(["xdg-open", audio_path])
