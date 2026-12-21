import unittest

from wordle import ABSENT, CORRECT, PRESENT, WordleGame, evaluate_guess


class GuessTests(unittest.TestCase):
    def test_marks_letters_in_the_right_places(self):
        result = evaluate_guess("crane", "crane")
        self.assertEqual(result, (CORRECT,) * 5)

    def test_marks_letters_in_other_places(self):
        result = evaluate_guess("stone", "notes")
        self.assertEqual(result, (PRESENT,) * 5)

    def test_duplicate_letters_are_not_counted_twice(self):
        result = evaluate_guess("allee", "apple")
        self.assertEqual(result, (CORRECT, PRESENT, ABSENT, ABSENT, CORRECT))

    def test_rejects_words_that_are_not_five_letters(self):
        with self.assertRaises(ValueError):
            evaluate_guess("four", "crane")

    def test_wrong_length_does_not_use_a_guess(self):
        game = WordleGame(answer="crane")
        game.add_letter("c")
        self.assertEqual(game.submit_guess(), "short")
        self.assertEqual(len(game.guesses), 0)

    def test_invalid_word_does_not_use_a_guess(self):
        game = WordleGame(answer="crane")
        for letter in "zzzzz":
            game.add_letter(letter)
        self.assertEqual(game.submit_guess(), "invalid")
        self.assertEqual(len(game.guesses), 0)

    def test_winning_guess_finishes_the_game(self):
        game = WordleGame(answer="crane")
        for letter in "crane":
            game.add_letter(letter)
        self.assertEqual(game.submit_guess(), "won")
        self.assertTrue(game.finished)
        self.assertTrue(game.won)


if __name__ == "__main__":
    unittest.main()