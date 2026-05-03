from google import genai 
from dotenv import load_dotenv 
import os,io
from gtts import gTTS

# load env variable 
load_dotenv()
api_key = os.getenv("GEMINI_API_KEY")

# Initialize a client for google gen-ai

client = genai.Client(api_key = api_key)


# 1. Note Generation

def note_generator(images):
    prompt = """Summarize the picture in note formate at max 70 words,make sure to add necessary markdown to differ section"""
    
    response = client.models.generate_content(
    model='gemini-2.5-flash',
    contents=[images,prompt],
    )
    return response.text

def speech_generator(text):
    speech = gTTS(text,lang='en',slow=False) #gTTS -> Google Text To Speech 
    audio_buffer = io.BytesIO() # Ram a slot korra for audio
    speech.write_to_fp(audio_buffer) # Ram ar slot a speech dokano
    return audio_buffer

def quiz_generator(images,difficulty):
    prompt = f"Generate 3 quizzes based on {difficulty}.Make sure to add Markdown to differ the options.Add Correct answer too."
    
    response = client.models.generate_content(
    model='gemini-2.5-flash',
    contents=[images,prompt],
    )
    return response.text
    
    