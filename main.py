from agent import ask_agent

if __name__ == "__main__":
    print("MultiTool AI Agent started. Type 'exit' to quit.")
    while True:
        user_input = input("You: ")
        if user_input.lower() in ["exit", "quit"]:
            break
        response = ask_agent(user_input)
        print("Agent:", response)