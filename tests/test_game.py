import sys
import unittest
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent.parent))

import game


class TestMaskWord(unittest.TestCase):
    def test_nothing_guessed(self):
        self.assertEqual(game.mask_word("github", ""), "______")

    def test_some_letters(self):
        self.assertEqual(game.mask_word("github", "gt"), "g_t___")

    def test_repeated_letter_is_shown_everywhere(self):
        self.assertEqual(game.mask_word("noon", "o"), "_oo_")

    def test_all_letters(self):
        self.assertEqual(game.mask_word("git", "tig"), "git")


class TestIsValidGuess(unittest.TestCase):
    def test_single_letter(self):
        self.assertTrue(game.is_valid_guess("a"))

    def test_rejects_empty_and_long(self):
        self.assertFalse(game.is_valid_guess(""))
        self.assertFalse(game.is_valid_guess("it"))

    def test_rejects_digits_and_symbols(self):
        self.assertFalse(game.is_valid_guess("7"))
        self.assertFalse(game.is_valid_guess("!"))


if __name__ == "__main__":
    unittest.main()
