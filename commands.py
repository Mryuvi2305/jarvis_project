from speak import speak
import youtube_control as yt
import pyautogui
import webbrowser
import datetime

def execute_command(command):
    command = command.lower()
    print("Command:", command)

    if "hello" in command:
        speak("Hello bhai")

    elif "open youtube" in command:
        speak("Opening YouTube")
        yt.open_youtube()

    elif "play" in command:
        speak("Playing song")
        song = command.replace("play", "").strip()
        if song == "":
            song = "top songs"
        yt.search_video(song)

    elif "search" in command:
        speak("Searching")
        query = command.replace("search", "").strip()
        if query == "":
            speak("Kya search karna hai?")
        else:
            webbrowser.open(f"https://www.google.com/search?q={query}")

    elif "open google" in command:
        speak("Opening Google")
        webbrowser.open("https://www.google.com")

    elif "time" in command:
        time = datetime.datetime.now().strftime("%H:%M")
        speak(f"Time is {time}")

    elif "how are you" in command:
        speak("Main thik hoon bhai")

    elif "your name" in command:
        speak("Mera naam Jarvis hai")

    elif "pause" in command:
        speak("Pausing")
        pyautogui.press("k")

    elif "mute" in command:
        speak("Muting")
        pyautogui.press("m")

    elif "next" in command:
        speak("Next video")
        pyautogui.hotkey("shift", "n")

    elif "previous" in command:
        speak("Previous video")
        pyautogui.hotkey("shift", "p")

    elif any(word in command for word in ["exit", "stop", "quit", "bye"]):
        speak("Good bye bhai")
        return False

    else:
        speak("Samajh nahi aaya bhai")

    return True
