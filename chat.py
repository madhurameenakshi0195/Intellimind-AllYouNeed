
from app.gemini_client import generate_response

def main():
    print("Welcome to IntelliMind!")
    print("Type 'exit' to quit.\n")

    while True:
        question = input("You: ")

        if question.lower() == "exit":
            print("Goodbye!")
            break

        try:
            answer = generate_response(question)
            print(f"\nIntelliMind: {answer}\n")

        except Exception as error:
            print(f"Something went wrong: {error}")

if __name__ == "__main__":
    main()