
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


def main():
    print("===== NOVA AI ASSISTANT =====")
    print("Type 'exit' to quit.\n")

    conversation_history = [
        {
            "role": "system",
            "content": SYSTEM_PROMPT
        }
    ]

    while True:
        user_input = input("You: ")

        if user_input.lower() in ["exit", "quit"]:
            print("NOVA: Goodbye!")
            break

        conversation_history.append({
            "role": "user",
            "content": user_input
        })

        response = get_response(conversation_history)

        conversation_history.append({
            "role": "assistant",
            "content": response
        })

        print(f"\nNOVA: {response}\n")


if __name__ == "__main__":
    main()
