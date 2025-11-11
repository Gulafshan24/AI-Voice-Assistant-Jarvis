import speech_recognition as sr
import webbrowser
import pyttsx3
import time
import musicLibrary
import requests

r = sr.Recognizer()
engine = pyttsx3.init()
newsapi = "380ea7fa429c4a7bbb3025e47ba78568"

def speak(text):
    print(f"Jarvis says: {text}")
    engine.say(text)
    engine.runAndWait()

def processCommand(c):
    c = c.lower()
    print(f"DEBUG: Command received -> '{c}'")  # 👈 Add this line
    if "open google" in c:
        speak("opening Google")
        webbrowser.open("https://google.com")
    elif "open youtube" in c:
        speak("opening YouTube")
        webbrowser.open("https://youtube.com")
    elif "open instagram" in c:
        speak("opening Instagram")
        webbrowser.open("https://instagram.com")
    elif "open linkedin" in c:
        speak("opening LinkedIn")
        webbrowser.open("https://linkedin.com")
    elif "news" in c.lower():
        r=requests.get(f"https://newsapi.org/v2/top-headlines?country=us&apiKey={newsapi}")
        if r.status_code==200:
        #Parse the JSON response
          data = r.json()
          #extract the articles
          articles= data.get('articles', [])
          #speak the headline
          for article in articles:
              speak(article['title'])


    elif c.lower().startswith("play"):
        song =c.lower().split(" ")[1]
        link=musicLibrary.music(song)
        webbrowser.open(link)
    else:
        # ✅ NEW fallback for when you say just the song name
        link = musicLibrary.music(c.lower().strip())
        if link:
            speak(f"Playing {c}")
            webbrowser.open(link)
        else:
            #let openai handle the request
            pass
print("Initializing Jarvis...")
speak("Initializing Jarvis")

while True:
    try:
        with sr.Microphone() as source:
            print("Listening for wake word...")
            r.adjust_for_ambient_noise(source, duration=0.5)
            audio = r.listen(source, timeout=5, phrase_time_limit=4)

        word = r.recognize_google(audio)
        print(f"You said: {word}")

        if "jarvis" in word.lower():
            print("Wake word detected!")
            speak("Yeah, I am here")

            # Now listen for the actual command
            with sr.Microphone() as source:
                print("Listening for command...")
                r.adjust_for_ambient_noise(source, duration=0.5)
                audio = r.listen(source, timeout=5, phrase_time_limit=5)

            command = r.recognize_google(audio)
            print(f"Command: {command}")
            processCommand(command)

    except sr.UnknownValueError:
        print("Sorry, could not understand audio.")
    except sr.WaitTimeoutError:
        print("No speech detected, listening again...")
    except Exception as e:
        print(f"Error: {e}")
