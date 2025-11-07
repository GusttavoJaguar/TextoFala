import pyttsx3

engine = pyttsx3.init()

fala = input('Digite o que deseja que seja falado:\n ')

engine.say(fala)

engine.runAndWait()