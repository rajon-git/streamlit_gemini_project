from google import genai
from dotenv import load_dotenv
import os
from gtts import gTTS
import io


load_dotenv()
api_key = os.getenv("GEMINI_API_KEY")
client = genai.Client(api_key=api_key)


#note generator
def note_generator(images):
    prompt = """Summarize the picture in note format in bangla language at max 100 words, make sure to 
        add necessary markdown tp differenciate different section"""
    response = client.models.generate_content(
        model="gemini-3-flash-preview",
        contents=[
            images,prompt
        ]
    )
    return response.text

def audio_transcription(text):
    speech = gTTS(text, lang="bn", slow=False)
    audio_buffer = io.BytesIO()
    speech.write_to_fp(audio_buffer)
    return audio_buffer
def quiz_generator(images, difficulty):
    prompt = """Generate 3 quizes based on the {difficulty}.Make sure to add 
    markdown to differentiate the options. Add correct answer too, after the quiz."""
    response = client.models.generate_content(
        model="gemini-3-flash-preview",
        contents=[
            images,prompt
        ]
    )
    return response.text