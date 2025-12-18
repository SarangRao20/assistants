import speech_recognition as sr
import pyttsx3
import pywhatkit
import datetime
import wikipedia
import pyjokes
import sys
import webbrowser
import random

listener = sr.Recognizer()
engine = pyttsx3.init()
voices = engine.getProperty('voices')
engine.setProperty('voice', voices[len(voices)-1].id)


def talk(text):
    engine.say(text)
    engine.runAndWait()

def greetMe():
    currentH = int(datetime.datetime.now().hour)
    if currentH >= 0 and currentH < 12:
        talk('Good Morning!')

    if currentH >= 12 and currentH < 18:
        talk('Good Afternoon!')

    if currentH >= 18 and currentH !=0:
        talk('Good Evening!')


def take_command():
    try:
        with sr.Microphone() as source:
            talk('hello sir i am your digital assistant friday')
            print('listening...')
            
            voice = listener.listen(source)
            command = listener.recognize_google(voice)
            command = command.lower()
            if 'friday' in command:
                command = command.replace('friday', '')
                print(command)
    except:
        pass
    return command


def run_friday():
    command = take_command()
    print(command)
    if 'play' in command:
        song = command.replace('play', '')
        talk('playing ' + song)
        pywhatkit.playonyt(song)
    elif 'time' in command:
        time = datetime.datetime.now().strftime('%I:%M %p')
        print(time)
        talk('Current time is ' + time)
        
    elif 'who the heck is' in command:
        person = command.replace('who the heck is', '')
        info = wikipedia.summary(person, 1)
        print(info)
        talk(info)
    elif 'date' in command:
        talk('sorry, I have a headache')
    elif 'are you single' in command:
        talk('I am in a relationship with wifi')
        
    elif 'joke' in command:
        talk(pyjokes.get_joke())

    elif 'who are you' in command:
            talk('Actualy, i am friday. I am made by Sarang Rao... And he is mine father he gave me birth in January 2022')

    elif 'search for' in command:
        search = command.replace('search for', '')
        talk('searching for  ' + search)
        pywhatkit.search(search)

    elif 'get information about' in command:
        info = command.replace('get information about', '')
        talk('finding information about  ' + info)
        pywhatkit.info(info)
        talk(info)

    elif 'where are you from' in command:
        talk('I also dont know actually where am i from. but i think My owner Sarang is from India so, i am too a Indian')

    elif 'hello' in command:
        talk('Hello Sir')

    elif 'bye' in command:
        talk('Bye Sir, have a good day.')
        sys.exit()

    elif 'open google' in command:
        talk('okay')
        webbrowser.open('www.google.co.in')

    elif 'open gmail' in command:
        talk('okay')
        webbrowser.open('www.gmail.com')
        

    elif "what\'s up" in command or 'how are you' in command:
        stMsgs = ['Just doing my thing!', 'I am fine!', 'Nice!', 'I am nice and full of energy']
        talk(random.choice(stMsgs))
    
    elif 'nothing' in command or 'abort' in command or 'stop' in command:
        talk('okay')
        talk('Bye Sir, have a good day.')
        sys.exit()


    else:
        talk('Please say the command again.')

    


while True:
    greetMe()
    run_friday()
