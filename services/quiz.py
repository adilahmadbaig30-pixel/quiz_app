class Quiz:
    def __init__(self, questions, player):
        self.questions = questions
        self.player = player

    def check_answer(self, question, choice):
        if question.is_correct(choice):
            self.player.add_point()
            return True
        return False

    def run(self):
        for question in self.questions:
            print("\n" + question.question)
            for number, option in enumerate(question.options, start=1):
                print(f"{number}. {option}")

            valid = [str(n) for n in range(1, len(question.options) + 1)]
            entry = input("Jawab ka number: ").strip()
            while entry not in valid:
                entry = input("Sahi number likhein: ").strip()

            if self.check_answer(question, question.options[int(entry) - 1]):
                print("Sahi!")
            else:
                print("Ghalat. Sahi jawab:", question.answer)