from faster_whisper import WhisperModel
import pyaudio

model = WhisperModel("base")

def listen():
    return input("You: ")

