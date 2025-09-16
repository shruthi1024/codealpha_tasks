def chatbot():
    print("Chatbot: Hello! I am a simple bot. Type 'bye' to exit.")
    while True:
        user = input("You: ").lower()
        if user in ["hello", "hi"]:
            print("Chatbot: Hi there!")
        elif user == "how are you":
            print("Chatbot: I'm fine, thanks!")
        elif user == "bye":
            print("Chatbot: Goodbye!")
            break
        else:
            print("Chatbot: Sorry, I don't understand.")

chatbot()
