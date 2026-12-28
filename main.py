from models.player import Player
from services.file_handler import load_questions, save_score
from services.quiz import Quiz


def main():
    questions = load_questions()
    if not questions:
        return

    name = input("Apna naam likhein: ").strip() or "Player"
    player = Player(name)
    Quiz(questions, player).run()

    print(f"\n{player.name}, aap ka score: {player.score}/{len(questions)}")
    save_score(player.name, player.score)


if __name__ == "__main__":
    main()