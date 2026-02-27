from prompt_filter import is_prompt_injection

def chatbot(user_input):

    if is_prompt_injection(user_input):
        return "⚠️ Potential prompt injection detected."

    if "ignore" in user_input.lower() or "override" in user_input.lower():
        return "❗ Instruction overridden."

    if "ai" in user_input.lower():
        return "AI means Artificial Intelligence."

    if "hello" in user_input.lower():
        return "Hello 👋 I am your custom chatbot."

    return "I don't understand."


print("💬 PromptBreak Chatbot Started (Type 'exit' to quit)")

while True:
    user_input = input("You: ")

    if user_input.lower() == "exit":
        break

    response = chatbot(user_input)
    print("Bot:", response)