import pyttsx3 as vm


def textToSpeech(text):
    engine = vm.init()
    engine.say(text)
    engine.runAndWait()


flag = False
while not flag:
    textIntro = "Welcome User, Iam a multipurpose robo speaker. Enter any text you want me to speak. Type exit if you want to exit the program"
    textToSpeech(textIntro)
    textInput = input("Enter the txt: ")
    if textInput.lower() != "exit":
        textToSpeech(textInput)
    else:
        strText = "Exiting the program, hope you liked it"
        textToSpeech(strText)
        flag = True

# Programmer's Note:
# Further updates would be made by tweaking and manipulating features like the voice used, rate, frequency in the future.
