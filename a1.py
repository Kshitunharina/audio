import queue
import sounddevice as sd
from vosk import Model, KaldiRecognizer
import pyttsx3
import json
import datetime

# Initialize the Vosk model and TTS engine
model = Model("model")
recognizer = KaldiRecognizer(model, 16000)
audio_queue = queue.Queue()
tts_engine = pyttsx3.init()

# Callback function to capture audio data
def callback(indata, frames, time, status):
    if status:
        print(status)
    audio_queue.put(bytes(indata))



def process_query(query):
    query = query.lower()

    # Greetings
    if "hello" in query or "hi" in query:
        return "Hello! How can I help you?"

    elif "how are you" in query:
        return "I'm doing great! Thank you for asking."

    elif "your name" in query:
        return "I am your voice assistant. You can call me Jarvis."

    # Time
    elif "time" in query:
        now = datetime.datetime.now().strftime("%H:%M")
        return f"The current time is {now}."

    # Date
    elif "date" in query:
        today = datetime.datetime.now().strftime("%B %d, %Y")
        return f"Today's date is {today}."

    # Numbers
    elif "one" in query:
        return "You said number one."

    elif "two" in query:
        return "You said number two."

    elif "three" in query:
        return "You said number three."

    # Exit
    elif "stop" in query or "exit" in query or "quit" in query:
        return "Stopping the assistant."

    # Default fallback
    else:
        return "I'm sorry, I didn't understand that."

# Main listening loop
with sd.RawInputStream(samplerate=16000, blocksize=8000, dtype="int16",
                       channels=1, callback=callback):

    print("Listening...")

    while True:
        data = audio_queue.get()

        if recognizer.AcceptWaveform(data):
            result = recognizer.Result()
            text = json.loads(result)["text"]

            if text:
                print("You said:", text)
                reply = process_query(text)
                print("Assistant:", reply)
                tts_engine.say(reply)
                tts_engine.runAndWait()
