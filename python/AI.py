import random
import os
import json
import requests

NAME = "Matteo"
DEFAULT_PERSONALITY = "тактичний, розумний, добрий, чесний, спокійний"

messages = []  # ПАМʼЯТЬ ДІАЛОГУ


# ================== ЗАВАНТАЖЕННЯ ОСОБИСТОСТІ ==================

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


# ================== ЗАВАНТАЖЕННЯ КОРИСТУВАЧА ==================

def load_user():
    if os.path.exists("user.json"):
        try:
            with open("user.json", "r", encoding="utf-8") as f:
                data = json.load(f)
                return data.get("name")
        except Exception:
            return None
    return None


def get_user():
    user = load_user()
    if user:
        return user

    while True:
        print(f"{NAME}: Как тебя зовут?)")
        ask_user = input("Ти: ").strip()
        if not ask_user:
            print(f"{NAME}: Назови свое имя)")
        else:
            with open("user.json", "w", encoding="utf-8") as f:
                json.dump({"name": ask_user}, f, ensure_ascii=False, indent=4)
            return ask_user


# ================== НОТАТКИ ==================

def add_note(text):
    with open("notes.txt", "a", encoding="utf-8") as f:
        f.write(text + "\n")
    return f"{NAME}: Заметку сохранено."


def read_notes():
    if not os.path.exists("notes.txt"):
        return f"{NAME}: Нету зометок."

    with open("notes.txt", "r", encoding="utf-8") as f:
        notes = [n.strip() for n in f.readlines() if n.strip()]

    if not notes:
        return f"{NAME}: Заметки пусты."

    result = f"{NAME}: Твои заметки:\n"
    for i, note in enumerate(notes, 1):
        result += f"{i}) {note}\n"

    return result


def delete_notes():
    open("notes.txt", "w", encoding="utf-8").close()
    return f"{NAME}: Все нотатки удалено."


# ================== ФАКТИ ==================

def add_fact():
    print(f"{NAME}: Хорошо, расскажи факт об себе.")
    fact = input("Ти: ").strip()

    if not fact:
        return f"{NAME}: Факта нету."

    if os.path.exists("user.json"):
        with open("user.json", "r", encoding="utf-8") as f:
            data = json.load(f)
    else:
        data = {}

    if "facts" not in data:
        data["facts"] = []

    data["facts"].append(fact)

    with open("user.json", "w", encoding="utf-8") as f:
        json.dump(data, f, ensure_ascii=False, indent=4)

    return f"{NAME}: Я додав цей факт у твій профіль!"


# ================== ФРАЗИ ==================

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


# ================== API ==================

def ask_api(prompt):
    """
    ТУТ ТИ ВСТАВЛЯЄШ СВІЙ API-ЗАПИТ
    """
    try:
        response = requests.post(
            "https://example.com/api",  # <-- заміни на свій URL
            json={"prompt": prompt},
            timeout=10
        )
        data = response.json()
        return data.get("answer", "API не повернув результат.")
    except Exception as e:
        return f"Помилка API: {e}"


# ================== АНАЛІЗ КОМАНД ==================

def analyze_text(text):
    t = text.lower()

    if not t.strip():
        return "empty"
    if "жарт" in t:
        return "joke"
    if "мотивація" in t:
        return "motivate"
    if "комплімент" in t:
        return "compliment"
    if "підтримка" in t:
        return "personal"
    if "афірмація" in t or "affirm" in t:
        return "affirmation"
    if "прочитай нотатки" in t:
        return "read_notes"
    if "запиши нотатку" in t:
        return "add_note"
    if "видали нотатки" in t:
        return "delete_notes"
    if "профіль" in t:
        return "profile"
    if "додай факт" in t:
        return "add_fact"
    if "очисти історію" in t:
        return "clear_history"
    if "запитай апі" in t or "api" in t:
        return "api"

    return "unknown"


# ================== ВІДПОВІДІ ==================

def get_response(text):
    tag = analyze_text(text)

    if tag == "empty":
        return f"{NAME}: Ты ничего не написала)"

    if tag == "joke":
        return f"{NAME}: {random.choice(jokes)}"

    if tag == "motivate":
        return f"{NAME}: {random.choice(motivates)}"

    if tag == "compliment":
        return f"{NAME}: {random.choice(compliments)}"

    if tag == "personal":
        return f"{NAME}: {random.choice(personal)}"

    if tag == "affirmation":
        return f"{NAME}: {random.choice(affirmations)}"

    if tag == "read_notes":
        return read_notes()

    if tag == "add_note":
        print(f"{NAME}: Хорошо, скажи свою заметку.")
        note = input("Ти: ")
        return add_note(note)

    if tag == "delete_notes":
        return delete_notes()

    if tag == "profile":
        if not os.path.exists("user.json"):
            return f"{NAME}: создай профиль."

        with open("user.json", "r", encoding="utf-8") as f:
            data = json.load(f)

        name = data.get("name", "невідомо")
        facts = data.get("facts", [])

        profile = f"{NAME}: Твой профиль:\n"
        profile += f"Ім'я: {name}\n Факты:\n"

        if facts:
            for i, fct in enumerate(facts, 1):
                profile += f"  {i}) {fct}\n"
        else:
            profile += "  Нету фактов.\n"

        return profile

    if tag == "add_fact":
        return add_fact()

    if tag == "clear_history":
        messages.clear()
        return f"{NAME}: Історію очищено!"

    if tag == "api":
        api_answer = ask_api(text)
        return f"{NAME}: Відповідь API → {api_answer}"

    return f"{NAME}: Я не понимаю — {text}"


# ================== ГОЛОВНА ПРОГРАМА ==================

def main():
    user = get_user()
    print(f"{NAME} ({PERSONALITY}): {user}, {random.choice(greatings)}")

    while True:
        user_input = input("Ти: ").strip()

        if user_input.lower() == "exit":
            print(f"{NAME}: Adiós")
            break

        messages.append({"role": "user", "text": user_input})

        response = get_response(user_input)
        print(response)

        messages.append({"role": "matteo", "text": response})


if __name__ == "__main__":
    main()
