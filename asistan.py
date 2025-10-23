import time
import wave
from gtts import gTTS
import speech_recognition as sr
import os
from datetime import datetime
import random
import webbrowser
import pygame
from io import BytesIO

# Speech recognition instance
r = sr.Recognizer()

def filter_audio(audio):
    """Filters the audio data and returns relevant parameters."""
    wav_data = audio.get_wav_data()
    with wave.open(BytesIO(wav_data), 'rb') as wave_file:
        frame_rate = wave_file.getframerate()
        sample_width = wave_file.getsampwidth()
        num_channels = wave_file.getnchannels()
    return wav_data, frame_rate, sample_width

def record(ask=False):
    """Records audio from the microphone and processes it."""
    with sr.Microphone() as source:
        #if ask:
        #    print(ask)

        r.adjust_for_ambient_noise(source)  # Calibrate for ambient noise
        audio = r.listen(source)
        filtered_audio, sample_rate, sample_width = filter_audio(audio)
        voice = ""
        try:
            voice = r.recognize_google(sr.AudioData(filtered_audio, sample_rate, sample_width), language="tr-TR")
            return voice.lower()
        except sr.UnknownValueError:
            print("Asistan: Anlayamadım")
        except sr.RequestError:
            print("Asistan: Sistem çalışmıyor")
        return voice

def speak(string):
    """Converts text to speech and plays it using pygame."""
    tts = gTTS(text=string, lang="tr", slow=False)
    file = "answer.mp3"
    tts.save(file)
    pygame.mixer.init()
    pygame.mixer.music.load(file)
    pygame.mixer.music.play()
    while pygame.mixer.music.get_busy():
        pygame.time.Clock().tick(10)
    pygame.mixer.music.stop()
    pygame.mixer.quit()  # Ensure pygame is properly shut down
    os.remove(file)

def response(wake):
    """Generates appropriate responses based on the input wake word."""
    if "merhaba" in wake:
        speak("sana da merhaba")
    elif "teşekkür ederim" in wake:
        speak("rica ederim")
    elif "teşekkürler" in wake:
        speak("rica ederim")
    elif "görüşürüz" in wake:
        speak("görüşürüz")
        exit()
    elif "hangi gündeyiz" in wake:
        today = time.strftime("%A")
        days = {"Monday": "Pazartesi", "Tuesday": "Salı", "Wednesday": "Çarşamba",
                "Thursday": "Perşembe", "Friday": "Cuma", "Saturday": "Cumartesi",
                "Sunday": "Pazar"}
        today = days.get(today, today)
        speak(f"Bugün {today} günündeyiz.")
    elif "saat kaç" in wake:
        selection = ["Saat şu an: ", "Hemen bakıyorum: "]
        clock = datetime.now().strftime("%H:%M")
        speak(random.choice(selection) + clock)
    elif "google'da ara" in wake:
        speak("Ne aramamı istersiniz?")
        search = record()
        url = f"https://www.google.com/search?q={search}"
        webbrowser.get().open(url)
        speak(f"{search} için Google'da bulabildiklerimi listeliyorum.")

def test(wake):
    """Tests the wake word and generates a response if valid."""
    if wake:
        response(wake)
    else:
        print("Anlamadım")

# Greet the user
speak("Merhaba")

# Function to play sound files using pygame
def play_sound(file_path):
    pygame.mixer.init()
    pygame.mixer.music.load(file_path)
    pygame.mixer.music.play()
    while pygame.mixer.music.get_busy():
        pygame.time.Clock().tick(10)
    pygame.mixer.music.stop()
    pygame.mixer.quit()

# Play a sound file
play_sound("C:/Users/Zzz/Desktop/yeni_asistan/Waterflow.mp4")

# Main loop to continuously listen for wake words and respond
while True:
    wake = record()
    if wake:
        wake = wake.lower()
        print(wake)
        test(wake)
