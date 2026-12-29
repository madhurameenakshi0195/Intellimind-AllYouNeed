
from app.gemini_client import create_chat_session


def main():
    print("Welcome to IntelliMind!")
    print("Type 'exit' to quit.\n")

    try:
        chat = create_chat_session()

    except Exception as error:
        print(f"Could not start Gemini chat: {error}")
        return

    while True:
        question = input("You: ").strip()

        if question.lower() == "exit":
            print("Goodbye!")
            break

        if not question:
            continue

        try:
            response = chat.send_message(question)

            print(f"\nIntelliMind: {response.text}\n")

        except Exception as error:
            print(f"Gemini request failed: {error}")
            print("Please try again.\n")


if __name__ == "__main__":
    main()
