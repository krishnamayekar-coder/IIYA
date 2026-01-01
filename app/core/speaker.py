import os

def speak(text):
    print(f"🗣️ IIYA: {text}")
    os.system(f'say "{text}"')
