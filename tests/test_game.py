import contextlib
import io
import sys
import tempfile
import unittest
from pathlib import Path
from unittest import mock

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


class TestPickWord(unittest.TestCase):
    def test_picks_from_the_file_and_skips_blank_lines(self):
        with tempfile.TemporaryDirectory() as tmp:
            path = Path(tmp) / "w.txt"
            path.write_text("Alpha\n\n  beta \n")
            picks = {game.pick_word(path) for _ in range(50)}
        self.assertEqual(picks, {"alpha", "beta"})

    def test_empty_or_unusable_file_gives_a_clear_error(self):
        with tempfile.TemporaryDirectory() as tmp:
            path = Path(tmp) / "w.txt"
            for text in ("", "\n\n", "123\nbad word\n"):
                path.write_text(text)
                with self.assertRaises(ValueError):
                    game.pick_word(path)

    def test_shipped_word_list_is_usable(self):
        word = game.pick_word()
        self.assertTrue(word.isalpha() and word.islower())


def run_round(word, guesses, chances=3):
    """Play a round with scripted guesses; return (won, everything said)."""
    answers = iter(guesses)
    said = []
    won = game.play(word, chances, ask=lambda prompt: next(answers),
                    say=lambda *args: said.append(" ".join(str(a) for a in args)))
    return won, said


class TestPlay(unittest.TestCase):
    def test_win(self):
        won, said = run_round("git", ["g", "i", "t"])
        self.assertTrue(won)
        self.assertIn("You won yaay 👏", said)

    def test_win_is_case_insensitive(self):
        won, _ = run_round("git", ["G", "I", "T"])
        self.assertTrue(won)

    def test_loss_after_three_wrong_guesses(self):
        won, said = run_round("git", ["x", "y", "z"])
        self.assertFalse(won)
        self.assertIn("you lost", said)
        self.assertIn("Your word was : git", said)

    def test_invalid_input_costs_no_chance(self):
        won, said = run_round("git", ["it", "7", "", "g", "i", "t"], chances=1)
        self.assertTrue(won)
        self.assertEqual(said.count("Please enter a single letter"), 3)

    def test_wrong_letters_are_listed_without_the_right_ones(self):
        _, said = run_round("git", ["x", "g", "y", "z"])
        self.assertEqual([s for s in said if s.startswith("wrong letters")],
                         ["wrong letters : x", "wrong letters : x y", "wrong letters : x y z"])

    def test_repeated_wrong_letter_costs_one_chance_only(self):
        won, said = run_round("git", ["x", "x", "x", "g", "i", "t"], chances=2)
        self.assertTrue(won)
        self.assertEqual(said.count("You already guessed that letter"), 2)


class TestMainExit(unittest.TestCase):
    def run_main(self, error):
        out = io.StringIO()
        with (
            mock.patch("game.pick_word", return_value="git"),
            mock.patch("game.play", side_effect=error),
            contextlib.redirect_stdout(out),
        ):
            game.main()
        return out.getvalue()

    def test_ctrl_d_exits_cleanly(self):
        self.assertIn("Bye!", self.run_main(EOFError()))

    def test_ctrl_c_exits_cleanly(self):
        self.assertIn("Bye!", self.run_main(KeyboardInterrupt()))

    def test_a_round_you_quit_halfway_is_not_counted(self):
        self.assertIn("You won 0 of 0 round(s)", self.run_main(EOFError()))

    def test_quitting_after_a_win_keeps_the_win(self):
        with mock.patch("builtins.input", side_effect=EOFError):
            self.assertIn("You won 1 of 1 round(s)", self.run_main([True]))


if __name__ == "__main__":
    unittest.main()
