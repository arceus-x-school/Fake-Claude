import os
import sys
import time
import requests

API_URL = "https://penguingpt.gpgpg4445.workers.dev/v1/chat/completions"

MODEL = "gpt-4o-mini"

API_KEY = ""  # Add API key here if required

PURPLE = "\033[38;5;208m"
CYAN = "\033[97m"
GREEN = "\033[38;5;166m"
GRAY = "\033[38;5;202m"
WHITE = "\033[97m"
RED = "\033[91m"
RESET = "\033[0m"
BOLD = "\033[1m"

conversation = [
    {
        "role": "system",
        "content": """
You are Claude, a helpful and intelligent AI assistant.

Your personality:

Friendly and conversational.
Intelligent and thoughtful.
Explain things clearly.
Remember previous conversations.
Give detailed answers when necessary.
Understand context and follow-up questions.
Use Markdown formatting when appropriate.
You are running inside a beautiful terminal interface.
"""
    }
]

def clear():
    os.system("cls" if os.name == "nt" else "clear")

def typing(text, delay=0.005):
    for char in text:
        sys.stdout.write(char)
        sys.stdout.flush()
        time.sleep(delay)
    print()

def banner():
    clear()

    print("""Welcome to Claude Code v2.1.353
..........................................................

     *                                       █████▓▓░
                                 *         ███▓░     ░░
            ░░░░░░                        ███▓░
    ░░░   ░░░░░░░░░░                      ███▓░
   ░░░░░░░░░░░░░░░░░░░    *                ██▓░░      ▓
                                             ░▓▓███▓▓░
 *                                 ░░░░
                                 ░░░░░░░░
                               ░░░░░░░░░░░░░░░░
                                                      *
      ▗ ▗     ▖ ▖                       *
                      *
.......         ..........................................""")

    print(PURPLE + "       ━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━" + RESET)
    print(WHITE + BOLD + "              CLAUDE TERMINAL AI" + RESET)
    print(GRAY + "                Free Editon" + RESET)
    print(PURPLE + "       ━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━" + RESET)

    print()
    print(GREEN + "       ● TERMINAL ONLINE" + RESET)
    print(GREEN + "       ● API CONFIGURED" + RESET)
    print(GREEN + "       ● CONVERSATION MEMORY ENABLED" + RESET)
    print()

def ask_ai(message):

    conversation.append({
        "role": "user",
        "content": message
    })

    headers = {
        "Content-Type": "application/json"
    }

    if API_KEY:
        headers["Authorization"] = f"Bearer {API_KEY}"

    payload = {
        "model": MODEL,
        "messages": conversation,
        "temperature": 0.7,
        "stream": False
    }

    try:

        response = requests.post(
            API_URL,
            headers=headers,
            json=payload,
            timeout=120
        )

        response.raise_for_status()

        result = response.json()

        answer = result["choices"][0]["message"]["content"]

        conversation.append({
            "role": "assistant",
            "content": answer
        })

        return answer

    except requests.exceptions.HTTPError:

        conversation.pop()

        return (
            f"API HTTP Error: {response.status_code}\n"
            f"Response: {response.text[:1000]}"
        )

    except requests.exceptions.ConnectionError:

        conversation.pop()

        return "Could not connect to the PenguinGPT API."

    except requests.exceptions.Timeout:

        conversation.pop()

        return "The API took too long to respond. Try again."

    except Exception as e:

        conversation.pop()

        return f"Something went wrong: {e}"

def main():

    banner()

    typing(
        PURPLE + "  Claude > " + RESET +
        "Hello! I'm Claude. What would you like to talk about?"
    )

    print(GRAY + "\n  Type 'help' to see available commands." + RESET)

    while True:

        try:

            user = input(
                CYAN + BOLD + "\n  You > " + RESET
            ).strip()

            if not user:
                continue

            command = user.lower()

            if command in ["exit", "quit", "bye"]:

                typing(
                    PURPLE + "\n  Claude > " + RESET +
                    "Goodbye! Have a wonderful day."
                )

                break

            elif command == "clear":

                conversation[:] = [conversation[0]]

                print(GREEN + "\n  Conversation cleared!" + RESET)

                continue

            elif command == "help":

                print(WHITE + """
  AVAILABLE COMMANDS

  help       Show commands
  clear      Clear conversation memory
  exit       Exit Claude
                """ + RESET)

                continue

            print()

            typing(
                GRAY + "  Claude is thinking..." + RESET
            )

            answer = ask_ai(user)

            print()

            typing(
                PURPLE + "  Claude > " + RESET + answer
            )

        except KeyboardInterrupt:

            print(RESET + "\n\n  Goodbye!")
            break

if __name__ == "__main__":
    main()
