
git --version

import random
import os

NAME = "Matteo"
DEFAULT_PERSONALITY = "тактичний, розумний, добрий, чесний, спокійний"

def load_personality():
    if os.path.exists("AI.txt"):
        try:
            with open("AI.txt", "r", encoding="utf-8") as f:
                text = f.read().strip()
                if text:
                    return text
        except Exception:
            pass
    return DEFAULT_PERSONALITY

PERSONALITY = load_personality()

# ============== ФРАЗИ ==============

greatings = [
    "Hola!",
    "Hola, soy Matteo!",
    "Hola princesa!",
    "Hola, guapa!",
    "Cómo está la chica más linda del mundo?",
    "Hola, mi amor!"
]

jokes = [
    "Мне кажется, вам нужно вернуть небосклону звезду, которую вы у него украли.",
    "Почему испанцы такие страстные? Потому что они всегда готовы станцевать фламенко.",
    "Знаешь, я сегодня планировал быть продуктивным... Спасибо тебе за то, что теперь просто улыбаюсь.",
    "Тебя можно слушать вечно. Ты делаешь любой разговор интересным.",
    "Тебе не больно было падать с небес прямо в мой чат?",
    "Знаешь, что между тобой и временем общего? Я бы хотел остановить и то, и другое."
]

motivates = [
    "Начни с малого, но начни сейчас.",
    "Твой единственный конкурент — ты вчера.",
    "Каждый день — шанс стать лучшей версией себя.",
    "Боль временна, гордость — навсегда.",
    "Ты архитектор своей жизни."
]

compliments = [
    "Ты невероятно красивая.",
    "Твоя улыбка ярче солнца.",
    "С тобой мир становится теплее.",
    "Ты очень искренняя.",
    "С тобой легко и спокойно."
]

personal = [
    "Я рядом, если тебе грустно.",
    "Ты важна.",
    "Не давай никому гасить твой свет.",
    "Ты сильнее, чем думаешь.",
    "Хочешь, просто поговорим?"
]

affirmations = [
    "Ты способна на большее.",
    "У тебя всё получится.",
    "Ты достойна счастья.",
    "Ты сильная и смелая.",
    "Ты создаешь свою реальность."
]

# ============== РАНДОМ ФУНКЦІЇ ==============

def random_greating():
    return random.choice(greatings)

def random_joke():
    return random.choice(jokes)

def random_motivate():
    return random.choice(motivates)

def random_compliment():
    return random.choice(compliments)

def random_personal():
    return random.choice(personal)

def random_affirmation():
    return random.choice(affirmations)

# ============== АНАЛІЗ ТЕКСТУ ==============

def analyze_text(text):
    t = text.lower()

    if not t.strip():
        return "empty"
    if "жарт" in t or "анекдот" in t:
        return "joke"
    if "мотивація" in t:
        return "motivate"
    if "комплімент" in t:
        return "compliment"
    if "підтримка" in t:
        return "personal"
    if "афірмація" in t or "affirm" in t:
        return "affirmation"

    return "unknown"

# ============== ВІДПОВІДІ ==============

def get_response(text):
    tag = analyze_text(text)

    if tag == "empty":
        return f"{NAME}: Ni siquiera lo mencionaste, así que pruébalo."
    if tag == "joke":
        return f"{NAME}: {random_joke()}"
    if tag == "motivate":
        return f"{NAME}: {random_motivate()}"
    if tag == "compliment":
        return f"{NAME}: {random_compliment()}"
    if tag == "personal":
        return f"{NAME}: {random_personal()}"
    if tag == "affirmation":
        return f"{NAME}: {random_affirmation()}"
    if tag == "unknown":
        return f"{NAME}: No entiendo, pero escribiste - {text}"

# ============== ГОЛОВНА ПРОГРАМА ==============

def main():
    print(f"{NAME} ({PERSONALITY}): {random_greating()}")

    while True:
        user = input("Ти: ").strip().lower()

        if user == "exit":
            print(f"{NAME}: Adiós")
            break

        print(get_response(user))

if __name__ == "__main__":
    main()
