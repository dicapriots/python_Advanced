class Dog:
    def speak(self): return "Woof"

class Robot:
    def speak(self): return "Beep"

class Radio:
    def speak(self): return "...and now the news"

def announce(thing):
    print(thing.speak())

for x in (Dog(), Robot(), Radio()):
    announce(x)