import pyttsx3

engine = pyttsx3.init()

def speak(text):
    print("Jarvis:", text)   # 👈 Ye text show karega
    engine.say(text)         # 👈 Ye bolega
    engine.runAndWait()