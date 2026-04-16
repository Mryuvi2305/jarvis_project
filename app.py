from listen import listen
from commands import execute_command
from speak import speak

def main():
    speak("Jarvis activated")

    running = True
    while running:
        command = listen()
        if command:
            running = execute_command(command)

if __name__ == "__main__":
    main()