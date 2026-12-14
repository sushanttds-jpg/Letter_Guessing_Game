WORD = "github"  # you can add any word you like
CHANCES = 3  # wrong guesses allowed


def mask_word(secret, guessed):
    """Show the secret with unguessed letters as underscores, e.g. g_t___."""
    return "".join(letter if letter in guessed else "_" for letter in secret)


def is_valid_guess(text):
    """A guess must be exactly one letter."""
    return len(text) == 1 and text.isalpha()


def play(word=WORD, chances=CHANCES, ask=input, say=print):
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

    say("you lost")
    say("Youre word was :", word)
    return False


if __name__ == "__main__":
    print("\n======= Welcome To word guessing game =======")
    play()
