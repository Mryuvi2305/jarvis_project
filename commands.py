from speak import speak
import youtube_control as yt



def execute_command(command):
    print("You:", command)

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

    elif "pause" in command:
        speak("Pausing video")
        yt.play_pause()

    elif "next" in command:
        speak("Playing next song")
        yt.next_video()

    elif "previous" in command:
        speak("Playing previous song")
        yt.previous_video()

    
    elif "mute" in command:
        speak("Muting video")
        yt.mute_video()

    elif "exit" in command:
        speak("Goodbye")
        return False

    return True
