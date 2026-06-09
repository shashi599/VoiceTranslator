import pygame
import speech_recognition as sr
from googletrans import Translator
from gtts import gTTS
import os
import pyttsx3
from langdetect import detect
import pycountry

all_languages = {
    'afrikaans': 'af',
    'albanian': 'sq',
    'amharic': 'am',
    'arabic': 'ar',
    'armenian': 'hy',
    'azerbaijani': 'az',
    'basque': 'eu',
    'belarusian': 'be',
    'bengali': 'bn',
    'bosnian': 'bs',
    'bulgarian': 'bg',
    'catalan': 'ca',
    'cebuano': 'ceb',
    'chichewa': 'ny',
    'chinese (simplified)': 'zh-cn',
    'chinese (traditional)': 'zh-tw',
    'corsican': 'co',
    'croatian': 'hr',
    'czech': 'cs',
    'danish': 'da',
    'dutch': 'nl',
    'english': 'en',
    'esperanto': 'eo',
    'estonian': 'et',
    'filipino': 'tl',
    'finnish': 'fi',
    'french': 'fr',
    'frisian': 'fy',
    'galician': 'gl',
    'georgian': 'ka',
    'german': 'de',
    'greek': 'el',
    'gujarati': 'gu',
    'haitian creole': 'ht',
    'hausa': 'ha',
    'hawaiian': 'haw',
    'hebrew': 'he',
    'hindi': 'hi',
    'hmong': 'hmn',
    'hungarian': 'hu',
    'icelandic': 'is',
    'igbo': 'ig',
    'indonesian': 'id',
    'irish': 'ga',
    'italian': 'it',
    'japanese': 'ja',
    'javanese': 'jw',
    'kannada': 'kn',
    'kazakh': 'kk',
    'khmer': 'km',
    'korean': 'ko',
    'kurdish (kurmanji)': 'ku',
    'kyrgyz': 'ky',
    'lao': 'lo',
    'latin': 'la',
    'latvian': 'lv',
    'lithuanian': 'lt',
    'luxembourgish': 'lb',
    'macedonian': 'mk',
    'malagasy': 'mg',
    'malay': 'ms',
    'malayalam': 'ml',
    'maltese': 'mt',
    'maori': 'mi',
    'marathi': 'mr',
    'mongolian': 'mn',
    'myanmar (burmese)': 'my',
    'nepali': 'ne',
    'norwegian': 'no',
    'odia': 'or',
    'pashto': 'ps',
    'persian': 'fa',
    'polish': 'pl',
    'portuguese': 'pt',
    'punjabi': 'pa',
    'romanian': 'ro',
    'russian': 'ru',
    'samoan': 'sm',
    'serbian': 'sr',
    'sesotho': 'st',
    'shona': 'sn',
    'sindhi': 'sd',
    'sinhala': 'si',
    'slovak': 'sk',
    'slovenian': 'sl',
    'somali': 'so',
    'spanish': 'es',
    'sundanese': 'su',
    'swahili': 'sw',
    'swedish': 'sv',
    'tajik': 'tg',
    'tamil': 'ta',
    'telugu': 'te',
    'thai': 'th',
    'turkish': 'tr',
    'ukrainian': 'uk',
    'urdu': 'ur',
    'uyghur': 'ug',
    'uzbek': 'uz',
    'vietnamese': 'vi',
    'welsh': 'cy',
    'xhosa': 'xh',
    'yiddish': 'yi',
    'yoruba': 'yo',
    'zulu': 'zu'
}

# Initialize Text-to-Speech Engine
engine = pyttsx3.init('sapi5')
voices = engine.getProperty('voices')
engine.setProperty('voice', voices[1].id)


def speak(audio):
    engine.say(audio)
    engine.runAndWait()


def getLangName(lang_code):
    language = pycountry.languages.get(alpha_2=lang_code)
    return language.name if language else lang_code


def takecommand():
    """Capture voice input from microphone"""
    r = sr.Recognizer()

    with sr.Microphone() as source:
        print("Listening....")
        r.pause_threshold = 1
        audio = r.listen(source)

    try:
        print("Recognizing....")
        query = r.recognize_google(audio, language='en-in')
        print(f"The user said: {query}\n")

    except Exception:
        print("Say that again please....")
        return "None"

    return query


def get_language_code(language_name):
    language_name = language_name.lower()
    return all_languages.get(language_name)


def destination_language():
    print(
        "Enter the language in which you want to convert "
        "(e.g., Hindi, English, Spanish, etc.):"
    )

    to_lang = takecommand()

    while to_lang == "None":
        to_lang = takecommand()

    return to_lang.lower()


# Main Program
print("Welcome to the translator!")
speak("Welcome to the translator!")

print(
    "Say the sentence you want to translate once you see "
    "the word 'Listening'"
)

query = takecommand()

while query == "None":
    query = takecommand()

from_lang = detect(query)
print("The user's sentence is in", getLangName(from_lang))

to_lang = destination_language()
to_lang_code = get_language_code(to_lang)

while not to_lang_code:
    print("Language not supported. Please choose another language.")
    to_lang = destination_language()
    to_lang_code = get_language_code(to_lang)

translator = Translator()

text_to_translate = translator.translate(
    query,
    src=from_lang,
    dest=to_lang_code
)

translated_text = text_to_translate.text

print("Translated text:", translated_text)

tts = gTTS(
    text=translated_text,
    lang=to_lang_code,
    slow=False
)

tts.save("play.mp3")

pygame.mixer.init()
pygame.mixer.music.load("play.mp3")
pygame.mixer.music.play()

while pygame.mixer.music.get_busy():
    pygame.time.Clock().tick(10)

pygame.mixer.music.stop()
pygame.mixer.quit()

pygame.time.delay(500)

if os.path.exists("play.mp3"):
    os.remove("play.mp3")