
import unittest

from models.player import Player
from models.question import Question
from services.quiz import Quiz


class TestQuiz(unittest.TestCase):
    def setUp(self):
        self.question = Question("2 + 2 = ?", ["3", "4"], "4")
        self.player = Player("Ali")
        self.quiz = Quiz([self.question], self.player)

    def test_sahi_jawab(self):
        self.quiz.check_answer(self.question, "4")
        self.assertEqual(self.player.score, 1)

    def test_ghalat_jawab(self):
        self.quiz.check_answer(self.question, "3")
        self.assertEqual(self.player.score, 0)


if __name__ == "__main__":
    unittest.main()