from groq import Groq
from dotenv import load_dotenv
import os

load_dotenv()

client = Groq(api_key=os.getenv("GROQ_API_KEY"))
messages = []

print("Type 'exit', 'quit', or 'bye' to end the session.\n")
while True:
    user_input = input("You: ").strip()
    
    if not user_input:
        continue
        
    if user_input.lower() in ["exit", "quit", "bye"]:
        print("AI: Goodbye! Have a great day.")
        break

    messages.append({"role": "user", "content": user_input})

    try:
        response = client.chat.completions.create(
            model="llama-3.3-70b-versatile",
            messages=messages
        )

        reply = response.choices[0].message.content
        messages.append({"role": "assistant", "content": reply})
        print(f"\nAI: {reply}\n")
    except Exception as e:
        print(f"\nError: {e}\n")