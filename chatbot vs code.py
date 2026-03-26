
import re
import random
import datetime
from typing import Optional, Tuple

# RULES
RULES = [
    {
        "tag": "greeting",
        "patterns": [r"\b(hello|hi|hey|howdy)\b"],
        "responses": ["Hello! 😊", "Hey there! 👋"],
    },
    {
        "tag": "farewell",
        "patterns": [r"\b(bye|exit|quit)\b"],
        "responses": ["Goodbye! 👋", "See you later!"],
    },
    {
        "tag": "time",
        "patterns": [r"\btime\b"],
        "responses": ["__TIME__"],
    },
    {
        "tag": "math",
        "patterns": [r"([\d]+\s*[\+\-\*\/]\s*[\d]+)"],
        "responses": ["__MATH__"],
    },
]

FALLBACKS = [
    "I didn't understand that 🤔",
    "Try asking something else!",
]


# DYNAMIC HANDLER
def handle_dynamic(tag: str, user_input: str) -> Optional[str]:
    if tag == "time":
        now = datetime.datetime.now().strftime("%I:%M %p")
        return f"Current time is {now}"

    if tag == "math":
        expr = re.sub(r"[^\d\+\-\*\/\(\)\.\s]", "", user_input)
        try:
            result = eval(expr, {"__builtins__": {}})
            return f"{expr} = {result}"
        except:
            return "Can't calculate that"

    return None


# RESPONSE ENGINE
def get_response(user_input: str) -> Tuple[str, str]:
    text = user_input.lower()

    for rule in RULES:
        for pattern in rule["patterns"]:
            if re.search(pattern, text):
                tag = rule["tag"]
                response = random.choice(rule["responses"])

                if response.startswith("__"):
                    dynamic = handle_dynamic(tag, text)
                    if dynamic:
                        return dynamic, tag

                return response, tag

    return random.choice(FALLBACKS), "unknown"


# CHAT LOOP
def chat():
    print("\n🤖 RuleBot Started! Type 'quit' to exit.\n")

    while True:
        user_input = input("You: ")

        response, tag = get_response(user_input)
        print("Bot:", response)

        if tag == "farewell":
            break


# ENTRY POINT
if __name__ == "__main__":
    chat()