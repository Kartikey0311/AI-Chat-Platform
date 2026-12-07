
from app.llm_client import get_response

SYSTEM_PROMPT = """
You are NOVA, a helpful and intelligent AI assistant.

Your responsibilities:
1. Give accurate and relevant answers.
2. Explain complex topics in simple language.
3. Be concise unless the user asks for detail.
4. Ask clarifying questions when a request is ambiguous.
5. Never invent facts when you are uncertain.
6. Maintain context throughout the conversation.

Communication style:
- Professional but conversational.
- Use examples when they improve understanding.
- Structure longer answers using headings and bullet points.
"""


def create_conversation():
    return [
        {
            "role": "system",
            "content": SYSTEM_PROMPT
        }
    ]


def main():
    print("===== NOVA AI ASSISTANT =====")
    print("Commands: /reset | /exit\n")

    conversation_history = create_conversation()

    while True:
        user_input = input("You: ").strip()

        if user_input.lower() in ["/exit", "exit", "quit"]:
            print("\nNOVA: Goodbye!")
            break

        if not user_input:
            continue

        if user_input.lower() == "/reset":
            conversation_history = create_conversation()
            print("\nNOVA: Conversation has been reset.\n")
            continue

        conversation_history.append({
            "role": "user",
            "content": user_input
        })

        try:
            response = get_response(conversation_history)

        except Exception as error:
            # Remove the failed user request from history
            conversation_history.pop()

            print("\nNOVA: I'm having trouble connecting right now.")
            print("Please try again in a moment.")

            # Useful diagnostic information during development
            print(f"\nTechnical error: {type(error).__name__}: {error}\n")
            continue

        conversation_history.append({
            "role": "assistant",
            "content": response
        })

        print(f"\nNOVA: {response}\n")


if __name__ == "__main__":
    main()
