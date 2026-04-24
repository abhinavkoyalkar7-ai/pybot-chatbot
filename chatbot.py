import datetime
import webbrowser
import random
import os

def chatbot():
    print("🤖 PyBot: Hi! I'm your smart assistant. Type 'help' to see what I can do. Type 'bye' to exit.\n")

    while True:
        user_input = input("You: ").lower()

        # Exit
        if any(word in user_input for word in ["bye", "exit", "quit"]):
            print("🤖 PyBot: Goodbye! Have a great day!")
            break

        # Greetings (NEW FEATURE)
        elif any(word in user_input for word in ["hi", "hello", "hey"]):
            print("🤖 PyBot: Hello! How can I assist you today?")

        # Help
        elif "help" in user_input:
            print("""
I can do the following:
1. Tell time/date
2. Open websites (YouTube, Google, etc.)
3. Open apps (Notepad, Calculator, Command Prompt)
4. Tell jokes
5. Perform calculations (add, multiply)
6. Basic chatting
""")

        # Time
        elif "time" in user_input:
            now = datetime.datetime.now().strftime("%H:%M:%S")
            print(f"🤖 PyBot: Current time is {now}")

        # Date
        elif "date" in user_input:
            today = datetime.date.today()
            print(f"🤖 PyBot: Today's date is {today}")

        # Open websites
        elif "open youtube" in user_input:
            webbrowser.open("https://www.youtube.com")
            print("🤖 PyBot: Opening YouTube...")

        elif "open google" in user_input:
            webbrowser.open("https://www.google.com")
            print("🤖 PyBot: Opening Google...")

        elif user_input.startswith("open "):
            site = user_input.replace("open ", "").strip()
            webbrowser.open(f"https://{site}.com")
            print(f"🤖 PyBot: Opening {site}...")

        # System Apps
        elif "notepad" in user_input:
            os.system("notepad")
            print("🤖 PyBot: Opening Notepad...")

        elif "calculator" in user_input:
            os.system("calc")
            print("🤖 PyBot: Opening Calculator...")

        elif "cmd" in user_input or "command prompt" in user_input:
            os.system("start cmd")
            print("🤖 PyBot: Opening Command Prompt...")

        # Addition
        elif "add" in user_input or "plus" in user_input:
            numbers = [int(s) for s in user_input.split() if s.isdigit()]
            if numbers:
                print(f"🤖 PyBot: Sum is {sum(numbers)}")
            else:
                print("🤖 PyBot: Please provide valid numbers.")

        # Multiplication
        elif "multiply" in user_input or "times" in user_input:
            numbers = [int(s) for s in user_input.split() if s.isdigit()]
            if numbers:
                result = 1
                for n in numbers:
                    result *= n
                print(f"🤖 PyBot: Product is {result}")
            else:
                print("🤖 PyBot: Please provide valid numbers.")

        # Jokes
        elif "joke" in user_input:
            jokes = [
                "Why did the computer show up late? It had a hard drive!",
                "Why don’t programmers like nature? Too many bugs!",
                "Why do Java developers wear glasses? Because they don't see sharp!"
            ]
            print("🤖 PyBot:", random.choice(jokes))

        # About bot
        elif "your name" in user_input:
            print("🤖 PyBot: I'm PyBot, your assistant!")

        elif "who made you" in user_input:
            print("🤖 PyBot: I was developed using Python by Abhinav.")

        # Default
        else:
            print("🤖 PyBot: Sorry, I didn't understand that. Try 'help'.")

# Run chatbot
if __name__ == "__main__":
    chatbot()
