import speech_recognition as sr
import pyttsx3
from googletrans import Translator
import asyncio

# Initialize text-to-speech engine
def speak(text, language="en"):
    engine = pyttsx3.init()
    engine.setProperty('rate', 150)  # Speed of speech
    voices = engine.getProperty('voices')

    # Try to select a voice based on language
    selected_voice = None
    for voice in voices:
        if language in voice.languages or language in voice.id or language in voice.name.lower():
            selected_voice = voice.id
            break

    # Fallback: use first available voice
    if not selected_voice:
        selected_voice = voices[0].id

    engine.setProperty('voice', selected_voice)
    engine.say(text)
    engine.runAndWait()

# Speech-to-Text: Recognize spoken language (English)
def speech_to_text():
    recognizer = sr.Recognizer()
    with sr.Microphone() as source:
        print("🎙️ Please speak now in English...")
        audio = recognizer.listen(source, timeout=5, phrase_time_limit=10)

    try:
        print("🔎 Recognizing speech...")
        text = recognizer.recognize_google(audio, language="en-US")
        print(f"✅ You said: {text}")
        return text
    except sr.UnknownValueError:
        print("❌ Could not understand the audio.")
    except sr.RequestError as e:
        print(f"❌ API Error: {e}")
    return ""

# Async Translate text using Google Translate API
async def translate_text(text, target_language="es"):
    translator = Translator()
    translation = await translator.translate(text, dest=target_language)
    print(f"🌐 Translated text: {translation.text}")
    return translation.text

# Display language options to the user
def display_language_options():
    print("🌐 Available translation languages: ")
    print("1. Hindi (hi)")
    print("2. Tamil (ta)")
    print("3. Telugu (te)")
    print("4. Bengali (bn)")
    print("5. Marathi (mr)")
    print("6. Gujarati (gu)")
    print("7. Malayalam (ml)")
    print("8. Punjabi (pa)")

    choice = input("Please select the target language number (1-8): ")
    language_dict = {
        "1": "hi",
        "2": "ta",
        "3": "te",
        "4": "bn",
        "5": "mr",
        "6": "gu",
        "7": "ml",
        "8": "pa"
    }

    return language_dict.get(choice, "es")  # Default to Spanish if invalid input

# Main function to combine all steps
def main():
    target_language = display_language_options()
    original_text = speech_to_text()

    if original_text:
        translated_text = asyncio.run(translate_text(original_text, target_language=target_language))
        speak(translated_text, language=target_language)  # Speak in target language if possible
        print("✅ Translation spoken out!")

if __name__ == "__main__":
    main()