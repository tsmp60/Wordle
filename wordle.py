"""The rules and state for a five-letter word guessing game."""

from collections import Counter
import random

from words import ANSWER_WORDS, VALID_WORDS

WORD_LENGTH = 5
MAX_GUESSES = 6

CORRECT = "correct"
PRESENT = "present"
ABSENT = "absent"


class WordleGame:
    def __init__(self, answer=None):
        self.answer = answer.lower() if answer else random.choice(ANSWER_WORDS)
        self.guesses = []
        self.current_guess = ""
        self.finished = False
        self.won = False

    def add_letter(self, letter):
        if not self.finished and len(self.current_guess) < WORD_LENGTH:
            if letter.isalpha() and len(letter) == 1:
                self.current_guess += letter.lower()

    def remove_letter(self):
        if not self.finished:
            self.current_guess = self.current_guess[:-1]

    def submit_guess(self):
        if self.finished:
            return "finished"

        if len(self.current_guess) != WORD_LENGTH:
            return "short"

        if self.current_guess not in VALID_WORDS:
            return "invalid"

        guess = self.current_guess
        result = evaluate_guess(guess, self.answer)
        self.guesses.append((guess, result))
        self.current_guess = ""

        if guess == self.answer:
            self.won = True
            self.finished = True
            return "won"

        if len(self.guesses) == MAX_GUESSES:
            self.finished = True
            return "lost"

        return "submitted"

    def new_game(self):
        self.answer = random.choice(ANSWER_WORDS)
        self.guesses.clear()
        self.current_guess = ""
        self.finished = False
        self.won = False

    def keyboard_states(self):
        """Return the best-known colour for each letter on the keyboard."""
        states = {}
        priority = {ABSENT: 1, PRESENT: 2, CORRECT: 3}

        for guess, result in self.guesses:
            for letter, state in zip(guess, result):
                old_state = states.get(letter)
                if old_state is None or priority[state] > priority[old_state]:
                    states[letter] = state

        return states


def evaluate_guess(guess, answer):
    """Mark exact matches first, then letters found elsewhere in the word."""
    if len(guess) != WORD_LENGTH or len(answer) != WORD_LENGTH:
        raise ValueError("Both words must contain five letters.")

    result = [ABSENT] * WORD_LENGTH
    remaining = Counter(answer)

    for index, letter in enumerate(guess):
        if letter == answer[index]:
            result[index] = CORRECT
            remaining[letter] -= 1

    for index, letter in enumerate(guess):
        if result[index] == CORRECT:
            continue

        if remaining[letter] > 0:
            result[index] = PRESENT
            remaining[letter] -= 1

    return tuple(result)