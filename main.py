import modules.speech_to_text as stt
import modules.text_to_speech as tts
import modules.nlp_processing as nlp
import modules.automation as auto

def main():
    tts.speak("Hello Anirudh, I am Jarvis. How can I help you today?")

    while True:
        query = stt.listen()

        if query is None:
            continue

        if "exit" in query or "quit" in query:
            tts.speak("Goodbye! Have a great day.")
            break

        response = nlp.process(query)

        if response:
            tts.speak(response)

        auto.handle_task(query)

if __name__ == "__main__":
    main()
