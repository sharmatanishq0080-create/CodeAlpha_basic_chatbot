
from datetime import datetime

print("====================================")
print("      SMART PYTHON CHATBOT")
print("====================================")
print("Developer: Tanishq Sharma")
print("Type 'help' to see available commands.")
print("Type 'bye' to exit.\n")

while True:
    user = input("You: ").lower().strip()

    # Greetings
    if "hello" in user or "hi" in user or "hey" in user:
        print("Bot: Hello! How can I help you today?")

    # General Conversation
    elif "how are you" in user:
        print("Bot: I am fine and working perfectly. Thanks for asking!")

    elif "i am fine" in user:
        print("Bot: That's great to hear!")

    elif "what is your name" in user or "your name" in user:
        print("Bot: My name is SmartBot.")

    elif ("who created you" in user or
          "created you" in user or
          "who made you" in user or
          "made you" in user):
        print("Bot: I was developed by Tanishq Sharma using Python.")

    elif "what can you do" in user:
        print("Bot: I can answer simple questions, tell the date, time, day, jokes and chat with you.")

    # Date and Time
    elif "time" in user:
        current_time = datetime.now().strftime("%H:%M:%S")
        print("Bot: Current Time =", current_time)

    elif "date" in user:
        current_date = datetime.now().strftime("%d-%m-%Y")
        print("Bot: Today's Date =", current_date)

    elif "day" in user:
        current_day = datetime.now().strftime("%A")
        print("Bot: Today is", current_day)

    # Location
    elif "location" in user or "where are you" in user:
        print("Bot: I am a virtual chatbot running on a Python program.")

    # Greetings by Time
    elif "good morning" in user:
        print("Bot: Good Morning! Have a wonderful day.")

    elif "good afternoon" in user:
        print("Bot: Good Afternoon! Hope your day is going well.")

    elif "good evening" in user:
        print("Bot: Good Evening! Hope you had a productive day.")

    # Thanks
    elif "thank you" in user or "thanks" in user:
        print("Bot: You're welcome!")

    # Fun Commands
    elif "joke" in user:
        print("Bot: Why do programmers prefer dark mode? Because light attracts bugs!")

    elif "motivate" in user:
        print("Bot: Success doesn't come from what you do occasionally, it comes from what you do consistently.")

    elif "favorite language" in user:
        print("Bot: Python is my favorite programming language!")

    # Help Menu
    elif "help" in user:
        print("\nAvailable Commands:")
        print("- hello / hi / hey")
        print("- how are you")
        print("- what is your name")
        print("- who created you")
        print("- what can you do")
        print("- date")
        print("- time")
        print("- day")
        print("- location")
        print("- where are you")
        print("- good morning")
        print("- good afternoon")
        print("- good evening")
        print("- thank you")
        print("- tell me a joke")
        print("- motivate me")
        print("- favorite language")
        print("- bye\n")

    # Exit
    elif user == "bye":
        print("Bot: Goodbye! Have a great day.")
        break

    # Default Response
    else:
        print("Bot: Sorry, I didn't understand that. Type 'help' to see available commands.")

