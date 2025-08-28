import datetime
import random

def chatbot():
    print("ChatBot: Hello! I am a rule-based chatbot. Type 'bye' to exit.")

    while True:
        user_input = input("You: ").lower()

        if "bye" in user_input:
            print(" ChatBot: Goodbye! Have a nice day.")
            break

        elif "hello" in user_input or "hi" in user_input:
            print("ChatBot: Hi there! How can I assist you today?")
        
        elif "how are you" in user_input:
            print("ChatBot: I'm just code, but I'm functioning perfectly!")
        
        elif "your name" in user_input:
               print("ChatBot: I'm just code, but thanks for asking!")     
        
        elif "time" in user_input:
            now = datetime.datetime.now()
            print(" ChatBot: The current time is", now.strftime("%H:%M:%S"))
        
        elif "date" in user_input:
            today = datetime.date.today()
            print(" ChatBot: Today's date is", today.strftime("%B %d, %Y"))
        
        elif "help" in user_input:
            print("ChatBot: You can ask me about time, date, or say hello!")
        
        elif "joke" in user_input:
            jokes = [
                "Why don't scientists trust atoms? Because they make up everything!",
                "What do you call a bear with no teeth? A gummy bear!",
                "Why was the math book sad? Because it had too many problems."
            ]
            print("ChatBot:", random.choice(jokes))
        elif "ok" in user_input:
                print("ChatBot: Ok, Thank you !")
        
        else:
            print(" ChatBot: I'm not sure how to respond to that. Try asking something else.")
chatbot()

