import random
from datetime import datetime
import time

# Welcome Screen
def welcome():
    print("=" * 50)
    print("🤖        WELCOME TO RULEBOT AI")
    print("=" * 50)
    print("Hello! I'm a Rule-Based AI Chatbot.")
    print("\nI can help you with:")
    print("• Greetings")
    print("• Date & Time")
    print("• Simple Math")
    print("• Jokes")
    print("• Motivation")
    print("• About Me")
    print("• Help Menu")
    print("\nType 'help' to see commands.")
    print("Type 'bye' to exit.")
    print("=" * 50)



# Typing Effect

def bot_reply(message):
    print("\n🤖 RuleBot is typing...", end="")
    time.sleep(1)
    print("\r🤖 RuleBot:", message)



# Help Menu

def show_help():
    print("\n========== AVAILABLE COMMANDS ==========")
    print("hello / hi / hey")
    print("how are you")
    print("what is your name")
    print("who created you")
    print("what can you do")
    print("time")
    print("date")
    print("tell me a joke")
    print("motivate me")
    print("calculator")
    print("help")
    print("bye / exit / quit")
    print("========================================")



# Time

def show_time():
    current_time = datetime.now().strftime("%I:%M:%S %p")
    bot_reply(f"The current time is {current_time}")



# Date

def show_date():
    today = datetime.now().strftime("%d %B %Y")
    bot_reply(f"Today's date is {today}")



# Jokes

def tell_joke():
    jokes = [
        "Why don't programmers like nature? It has too many bugs!",
        "Why did the computer go to the doctor? It caught a virus!",
        "Debugging is like being a detective in a crime movie where you are also the criminal.",
        "Why was the keyboard always tired? Because it had too many shifts.",
        "Why do Java developers wear glasses? Because they don't C#."
    ]

    bot_reply(random.choice(jokes))



# Motivation

def motivate():
    quotes = [
        "Success is the sum of small efforts repeated every day.",
        "Dream big. Start small. Act now.",
        "Consistency beats talent when talent doesn't work hard.",
        "Believe in yourself and all that you are.",
        "Every expert was once a beginner."
    ]

    bot_reply(random.choice(quotes))



# Calculator

def calculator():
    print("\nSimple Calculator")

    try:
        num1 = float(input("Enter first number: "))
        operator = input("Enter operator (+ - * /): ")
        num2 = float(input("Enter second number: "))

        if operator == "+":
            result = num1 + num2

        elif operator == "-":
            result = num1 - num2

        elif operator == "*":
            result = num1 * num2

        elif operator == "/":
            if num2 == 0:
                bot_reply("Division by zero is not allowed.")
                return
            result = num1 / num2

        else:
            bot_reply("Invalid operator.")
            return

        bot_reply(f"The answer is {result}")

    except ValueError:
        bot_reply("Please enter valid numbers.")


# About Bot
def about():
    bot_reply(
        "I am RuleBot AI, a rule-based chatbot created using Python. "
        "I respond using predefined rules and if-else decision making."
    )


# Main Program
def main():

    welcome()

    while True:

        user = input("\n👤 You: ").strip().lower()

        # Greetings
        if user in ["hi", "hello", "hey", "good morning", "good evening"]:
            bot_reply("Hello! 😊 Nice to meet you.")

        elif user == "how are you":
            bot_reply("I'm doing great! Thanks for asking.")

        elif user == "what is your name":
            bot_reply("My name is RuleBot AI.")

        elif user == "who created you":
            bot_reply("I was created using Python by my developer, Nysa.")

        elif user == "what can you do":
            bot_reply("I can chat, tell jokes, show date & time, motivate you and perform simple calculations.")

        #current time
        elif user == "time":
            show_time()
        #current date
        elif user == "date":
            show_date()

        elif user == "tell me a joke":
            tell_joke()

        elif user == "motivate me":
            motivate()

        elif user == "calculator":
            calculator()

        elif user == "about":
            about()

        elif user == "help":
            show_help()

        elif user in ["bye", "exit", "quit"]:
            bot_reply("Goodbye! Have a wonderful day. 👋")
            break

        else:
            bot_reply("Sorry, I don't understand that command. Type 'help' to see available commands.")


# Start Program
if __name__ == "__main__":
    main()