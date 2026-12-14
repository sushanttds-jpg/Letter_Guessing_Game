word = "github"  # you can add any word you like
guess_word = ""  # every letter guessed so far
chances = 3  # wrong guesses allowed


def mask_word(secret, guessed):
    """Show the secret with unguessed letters as underscores, e.g. g_t___."""
    return "".join(letter if letter in guessed else "_" for letter in secret)


def is_valid_guess(text):
    """A guess must be exactly one letter."""
    return len(text) == 1 and text.isalpha()


print("\n======= Welcome To word guessing game =======")
while chances > 0:
    show = mask_word(word, guess_word)
    print("Word:", show)

    if show == word:
        print("You won yaay 👏")
        break

    inputt = input("Enter what you've guessed :").strip().lower()
    if not is_valid_guess(inputt):
        print("Please enter a single letter")
        continue
    if inputt in guess_word:  # don't punish or reward the same guess twice
        print("You already guessed that letter")
        continue
    guess_word = guess_word + inputt

    if inputt not in word:
        chances = chances - 1
        print("Sorry you've guessed wrong")
        print("chances left :", chances)

    if chances == 0:
        print("you lost")
        print("Youre word was :", word)
        break
