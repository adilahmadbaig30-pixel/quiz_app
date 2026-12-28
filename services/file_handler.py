import json

from models.question import Question


def load_questions():
    try:
        with open("data/questions.json", "r", encoding="utf-8") as file:
            data = json.load(file)
    except (FileNotFoundError, json.JSONDecodeError):
        print("questions.json nahi mili ya kharab hai")
        return []

    questions = []
    for item in data:
        q = Question(item["question"], item["options"], item["answer"])
        questions.append(q)
    return questions


def save_score(name, score):
    try:
        with open("data/scores.json", "r", encoding="utf-8") as file:
            scores = json.load(file)
    except FileNotFoundError:
        scores = []
    except json.JSONDecodeError:
        print("scores.json kharab hai, score save nahi hua")
        return

    scores.append({"name": name, "score": score})

    with open("data/scores.json", "w", encoding="utf-8") as file:
        json.dump(scores, file, indent=2)