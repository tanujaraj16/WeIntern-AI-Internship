
import re

print("================================")
print("    MY RULE-BASED CHATBOT")
print("================================")

print("Hello! Welcome to my chatbot.")
print("Ask me about Python, AI, or yourself.")
print("Type 'bye' to exit.")

while True:

    user_input = input("\nYou: ").lower().strip()

    # Greeting detection using Regex
    if re.search(r"\b(hello|hi|hey)\b", user_input):
        print("Chatbot: Hello! How are you?")

    # Check how are you
    elif re.search(r"\bhow are you\b", user_input):
        print("Chatbot: I am doing great! Thank you.")

    # Keyword matching for Python
    elif "python" in user_input:
        print("Chatbot: Python is a popular programming language.")

    # Keyword matching for AI
    elif re.search(r"\b(ai|artificial intelligence)\b", user_input):
        print("Chatbot: AI stands for Artificial Intelligence.")

    # Ask chatbot name
    elif "your name" in user_input:
        print("Chatbot: I am your Python chatbot.")

    
    # Machine Learning
    elif "machine learning" in user_input:
        print("Chatbot: Machine Learning is a branch of AI that helps computers learn from data.")

    # Thank you
    elif re.search(r"\b(thanks|thank you)\b", user_input):
        print("Chatbot: You're welcome! Happy to help.")

    # Help
    elif "help" in user_input:
        print("Chatbot: You can ask me about Python, AI, or Machine Learning.")

    # About chatbot
    elif "who created you" in user_input:
        print("Chatbot: I was created using Python programming.")

    # Exit chatbot
    elif re.search(r"\b(bye|exit|quit)\b", user_input):
        print("Chatbot: Goodbye! Have a nice day.")
        break

    # Default response
    else:
        print("Chatbot: Sorry, I don't understand that. Can you ask something else?")

