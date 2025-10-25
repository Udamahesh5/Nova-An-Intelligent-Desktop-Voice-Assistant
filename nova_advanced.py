import speech_recognition as sr
import pyttsx3
import datetime
import webbrowser
import os
import requests
import random
import openai

# === OPENAI SETUP ===
openai.api_key = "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"  # Replace with a valid OpenAI API key

# === VOICE ENGINE SETUP ===
engine = pyttsx3.init()
engine.setProperty('rate', 200)

# ✅ Ensure English voice
for voice in engine.getProperty('voices'):
    if "english" in voice.name.lower():
        engine.setProperty('voice', voice.id)
        break


def speak(text):
    print("🗣️", text)
    engine.say(text)
    engine.runAndWait()

def listen():
    r = sr.Recognizer()
    with sr.Microphone() as source:
        print("🎤 Listening...")
        r.adjust_for_ambient_noise(source)
        audio = r.listen(source)
    try:
        command = r.recognize_google(audio)
        print("👂 You said:", command)
        return command.lower()
    except sr.UnknownValueError:
        speak("Sorry, I didn't catch that.")
        return ""
    except sr.RequestError:
        speak("Network error.")
        return ""

def tell_joke():
    try:
        res = requests.get("https://official-joke-api.appspot.com/random_joke")
        joke = res.json()
        speak(f"{joke['setup']} ... {joke['punchline']}")
    except:
        speak("Sorry, couldn't fetch a joke.")

def play_music():
    music_folder = "/Users/udamahesh/Music"  # Set your folder
    try:
        songs = [f for f in os.listdir(music_folder) if f.endswith(".mp3")]
        if songs:
            song = random.choice(songs)
            speak(f"Playing {song}")
            os.system(f"open '{os.path.join(music_folder, song)}'")
        else:
            speak("No songs found.")
    except:
        speak("Couldn't access music.")

def ask_chatgpt(prompt):
    try:
        response = openai.ChatCompletion.create(
            model="gpt-3.5-turbo",  # or gpt-4 if you have access
            messages=[{"role": "user", "content": prompt}]
        )
        reply = response.choices[0].message.content.strip()
        speak(reply)
    except Exception as e:
        speak("Couldn't get a reply from ChatGPT.")
        print(e)

def run_nova():
    speak("Hello Mahesh! I'm Nova. What would you like to do?")
    while True:
        command = listen()

        # === SYSTEM TASKS ===
        if "time" in command:
            now = datetime.datetime.now().strftime("%I:%M %p")
            speak(f"The time is {now}")

        elif "date" in command:
            today = datetime.date.today().strftime("%B %d, %Y")
            speak(f"Today is {today}")

        elif "search" in command:
            speak("What should I search?")
            query = listen()
            webbrowser.open(f"https://www.google.com/search?q={query}")
            speak(f"Searching for {query}")

        elif "open youtube" in command:
            speak("Opening YouTube")
            webbrowser.open("https://youtube.com")

        elif "close youtube" in command:
            speak("Closing YouTube")
            os.system("killall Safari")
            os.system("killall Google\\ Chrome")

        elif "open google" in command:
            speak("Opening Google")
            webbrowser.open("https://google.com")

        elif "open whatsapp" in command:
            speak("Opening WhatsApp Web")
            webbrowser.open("https://web.whatsapp.com")

        elif "open notes" in command:
            speak("Opening Notes")
            os.system("open -a Notes")

        elif "joke" in command:
            tell_joke()

        elif "play music" in command:
            play_music()

        elif "open downloads" in command:
            speak("Opening Downloads")
            os.system("open ~/Downloads")

        elif "close folder" in command or "close window" in command:
            speak("Closing Finder window")
            os.system("osascript -e 'tell application \"Finder\" to close front window'")

        elif "increase volume" in command:
            os.system("osascript -e 'set volume output volume ((output volume of (get volume settings)) + 10)'")
            speak("Volume increased")

        elif "decrease volume" in command:
            os.system("osascript -e 'set volume output volume ((output volume of (get volume settings)) - 10)'")
            speak("Volume decreased")

        elif "open camera" in command:
            speak("Opening Camera")
            os.system("open -a 'Photo Booth'")

        elif "close camera" in command:
            speak("Closing Camera")
            os.system("killall 'Photo Booth'")

        elif "take screenshot" in command:
            speak("Taking a screenshot")
            os.system("screencapture ~/Desktop/voice_screenshot.png")

        elif "exit" in command or "stop" in command:
            speak("Goodbye Mahesh. Talk to you soon!")
            break

        # === CHATGPT (ONLY IF ASKED) ===
        elif "chatgpt" in command or "ask chatgpt" in command or "use chatgpt" in command:
            cleaned = (
                command.replace("chatgpt", "")
                .replace("ask", "")
                .replace("use", "")
                .replace("tell me", "")
                .strip()
            )
            if cleaned == "":
                speak("What should I ask ChatGPT?")
                cleaned = listen()
            speak("Asking ChatGPT...")
            ask_chatgpt(cleaned)

        # === UNRECOGNIZED ===
        else:
            speak("I can't do that yet. Try something else.")

# === START NOVA ===
run_nova()
