# Letter Guessing Game

A small terminal word game in Python: guess the hidden word one letter at a time before you run out of chances.

## How to play

```bash
python game.py
```

- The hidden word is shown as blanks, for example `______`.
- Type one letter and press Enter. Correct letters appear in the word.
- A wrong letter costs a chance. You have 3. The game lists the wrong letters you've tried.
- Uppercase is fine; repeated guesses and anything that isn't a single letter are ignored without costing a chance.
- Reveal the whole word to win.

## Example rounds

A win with the word `github` (note the uppercase `G` is accepted and `it` is rejected without costing a chance):

```text
======= Welcome To word guessing game =======
Word: ______
Enter what you've guessed :G
Word: g_____
Enter what you've guessed :x
Sorry you've guessed wrong
chances left : 2
wrong letters : x
Word: g_____
Enter what you've guessed :it
Please enter a single letter
Word: g_____
Enter what you've guessed :t
Word: g_t___
Enter what you've guessed :h
Word: g_th__
Enter what you've guessed :u
Word: g_thu_
Enter what you've guessed :b
Word: g_thub
Enter what you've guessed :i
Word: github
You won yaay 👏
```

A loss:

```text
Word: ______
Enter what you've guessed :z
Sorry you've guessed wrong
chances left : 2
wrong letters : z
Word: ______
Enter what you've guessed :q
Sorry you've guessed wrong
chances left : 1
wrong letters : z q
Word: ______
Enter what you've guessed :w
Sorry you've guessed wrong
chances left : 0
wrong letters : z q w
you lost
Your word was : github
```

## Change the words

Words live in `words.txt`, one per line. Add or remove lines to change what the game can pick. Change `CHANCES = 3` at the top of `game.py` to make it easier or harder. After each round the game asks if you want to play again and keeps a win count.

## Tests

```bash
python3 -m unittest discover tests
```

The game logic is split into small functions (`mask_word`, `is_valid_guess`, `pick_word`, `play`), and `play` takes its input and output as arguments. That lets the tests run whole rounds with scripted guesses and no keyboard.

## What I practised

`while` loops, string building, `input()` validation, splitting a script into testable functions, and unit tests with fake input.
