from app.core.listener import listen
from app.core.speaker import speak
from app.agents.assistant import handle

def run():
    speak("IIYA is online.")
    while True:
        text = listen()
        if not text:
            continue
        response = handle(text)
        speak(response)

if __name__ == "__main__":
    run()
