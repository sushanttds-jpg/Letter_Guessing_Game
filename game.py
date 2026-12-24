import random
from pathlib import Path

WORDS_FILE = Path(__file__).resolve().parent / "words.txt"  # one word per line, add your own
CHANCES = 3  # wrong guesses allowed


def pick_word(path=WORDS_FILE):
    """Choose a random lowercase word from the words file."""
    words = [line.strip().lower() for line in path.read_text().splitlines() if line.strip().isalpha()]
    if not words:
        raise ValueError(f"No usable words in {path}: put one plain-letter word per line")
    return random.choice(words)


def mask_word(secret, guessed):
    """Show the secret with unguessed letters as underscores, e.g. g_t___."""
    return "".join(letter if letter in guessed else "_" for letter in secret)


def is_valid_guess(text):
    """A guess must be exactly one letter."""
    return len(text) == 1 and text.isalpha()


def play(word, chances=CHANCES, ask=input, say=print):
    """Play one round. Returns True if the player won.

    `ask` and `say` default to input() and print(); tests pass fakes instead.
    """
    guessed = ""
    while chances > 0:
        show = mask_word(word, guessed)
        say("Word:", show)
        if show == word:
            say("You won yaay 👏")
            return True

        guess = ask("Enter what you've guessed :").strip().lower()
        if not is_valid_guess(guess):
            say("Please enter a single letter")
            continue
        if guess in guessed:  # don't punish or reward the same guess twice
            say("You already guessed that letter")
            continue
        guessed += guess

        if guess not in word:
            chances -= 1
            say("Sorry you've guessed wrong")
            say("chances left :", chances)
            say("wrong letters :", " ".join(letter for letter in guessed if letter not in word))

    say("you lost")
    say("Your word was :", word)
    return False


def main():
    print("\n======= Welcome To word guessing game =======")
    wins = games = 0
    try:
        while True:
            wins += play(pick_word())
            games += 1  # after play(), so a round you quit halfway isn't counted
            if input("Play again? (y/n) ").strip().lower() != "y":
                break
    except (EOFError, KeyboardInterrupt):  # Ctrl-D / Ctrl-C: leave quietly, no traceback
        print()
    print(f"You won {wins} of {games} round(s). Bye!")


if __name__ == "__main__":
    main()
