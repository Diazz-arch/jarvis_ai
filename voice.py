import speech_recognition as sr
from gtts import gTTS
from playsound import playsound
from langdetect import detect
import os
import uuid

def speak(text):
    try:
        # deteksi bahasa
        lang = detect(text)

        if lang == "id":
            tts_lang = "id"
        else:
            tts_lang = "en"

        filename = f"temp_{uuid.uuid4()}.mp3"

        tts = gTTS(text=text, lang=tts_lang)
        tts.save(filename)

        playsound(filename)
        os.remove(filename)

    except Exception as e:
        print("TTS Error:", e)


def listen():
    r = sr.Recognizer()

    with sr.Microphone() as source:
        print("🎤 Listening...")
        r.adjust_for_ambient_noise(source, duration=0.5)
        audio = r.listen(source, timeout=5, phrase_time_limit=7)

    try:
        text = r.recognize_google(audio, language="id-ID")
        print("Kamu (voice):", text)
        return text
    except:
        return None