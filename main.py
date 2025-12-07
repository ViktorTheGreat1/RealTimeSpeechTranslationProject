import speech_recognition as sr
import pyttsx3
from googletrans import Translator

#Initialize text-to-speech engine
def speak(text, language='en'):
    engine = pyttsx3.init()
    engine.setProperty('rate', 150)
    voices = engine.getProperty('voices')

    #Set voice for English or other language if supported by pyttsx3
    if language == 'en':
        engine.setProperty('voice', voices[0].id)  # English voice
    else:
        engine.setProperty('voice', voices[1].id)  

    engine.say(text)
    engine.runAndWait()

#Speech-to-text: recognize spoken language
def speech_to_text(lanugageCode):
    recognizer = sr.Recognizer()
    with sr.Microphone() as source:
        print("Please speak now...")
        audio = recognizer.listen(source)
    
    try:
        print("???? Recognizing speech...")
        text = recognizer.recognize_google(audio, language=lanugageCode)
        print(f"You said: {text}")
        return text
    except sr.UnknownValueError:
        print("Sorry, I could not understand the audio.")
    except sr.RequestError as e:
        print(f"Could not request results; {e}")
    return ""

#Translate text using Google Translate API
def translate_text(text, dest_language='es'):
    translator = Translator()
    translated = translator.translate(text, dest=dest_language)
    print(f"Translated text: {translated.text}")
    return translated.text

#Display language options to the user
def display_language_options():
    print("???? Available translation languages:")
    print("1. Hindi (hi)")
    print("2. Tamil (ta)")
    print("3. Telugu (te)")
    print("4. Bengali (bn)")
    print("5. Marathi (mr)")
    print("6. Gujarati (gu)")
    print("7. Malayalam (ml)")
    print("8. Punjabi (pa)")

    #User selects language
    choice = input("Plase select the tarfet language number (1-8): ")
    language_dict = {
        '1': 'hi',  
        '2': 'ta',
        '3': 'te',
        '4': 'bn',
        '5': 'mr',
        '6': 'gu',
        '7': 'ml',
        '8': 'pa'
    }
    return language_dict.get(choice, 'es') 

def main():
    #Step 1: Display language options
    target_language = display_language_options()
    print("What language are you going to speak in?")
    print("1. English")
    print("2. Hungarian")
    print("3. Slovak")
    print("4. Spanish")
    language = input("Select the language number (1-4): ")
    if language == '1':
        speech_language_code = 'en-US'
    elif language == '2':
        speech_language_code = 'hu-HU'
    elif language == '3':
        speech_language_code = 'sk-SK'
    elif language == '4':
        speech_language_code = 'es-ES'

    #Step 2: Capture speech and convert to text
    original_text = speech_to_text(speech_language_code)

    if original_text:
        #Step 3: Translate to selected language
        translated_text = translate_text(original_text, dest_language=target_language)
        #Step 4: Text-to-speech output of translated text
        speak(translated_text, language='en')
        print("Translation spoken out.")
        
if __name__ == "__main__":
    main()