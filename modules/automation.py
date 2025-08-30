import os
import webbrowser
import datetime

def handle_task(query):
    if "open google" in query:
        webbrowser.open("https://www.google.com")
    elif "open youtube" in query:
        webbrowser.open("https://www.youtube.com")
    elif "time" in query:
        now = datetime.datetime.now().strftime("%H:%M")
        print("⏰ Time is:", now)
    elif "notepad" in query:
        os.system("notepad.exe")
