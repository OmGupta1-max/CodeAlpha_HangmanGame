"""
CodeAlpha Hangman Game
A console-based word guessing game with categories, difficulty levels, and hints.
"""

import random


# ---------------------------------------------------------------------------
# WORD DATA - Organized by category for random selection
# ---------------------------------------------------------------------------
WORD_CATEGORIES = {
    "Technology": [
        "python", "keyboard", "internet", "software", "database",
        "algorithm", "computer", "network", "program", "server",
    ],
    "Animals": [
        "elephant", "dolphin", "penguin", "giraffe", "tiger",
        "rabbit", "kangaroo", "leopard", "monkey", "turtle",
    ],
    "Countries": [
        "india", "canada", "brazil", "france", "japan",
        "mexico", "germany", "italy", "spain", "egypt",
    ],
}

# Hints for each word (shown when the player requests a hint)
WORD_HINTS = {
    # Technology
    "python": "A popular programming language named after a snake.",
    "keyboard": "You use this to type letters and numbers.",
    "internet": "A global network that connects computers worldwide.",
    "software": "Programs and applications that run on a computer.",
    "database": "An organized collection of stored information.",
    "algorithm": "A step-by-step set of rules to solve a problem.",
    "computer": "An electronic device used for processing data.",
    "network": "A group of connected computers or devices.",
    "program": "A set of instructions written for a computer.",
    "server": "A computer that provides data or services to others.",
    # Animals
    "elephant": "The largest land animal with a long trunk.",
    "dolphin": "An intelligent marine mammal that loves to jump.",
    "penguin": "A black and white bird that cannot fly.",
    "giraffe": "The tallest animal with a very long neck.",
    "tiger": "A large striped cat and a fierce predator.",
    "rabbit": "A small furry animal with long ears.",
    "kangaroo": "An Australian animal that hops and carries a pouch.",
    "leopard": "A spotted big cat known for climbing trees.",
    "monkey": "A playful primate that loves to swing on trees.",
    "turtle": "A reptile with a hard shell on its back.",
    # Countries
    "india": "A large country in South Asia known for its diversity.",
    "canada": "The second-largest country by area, north of the USA.",
    "brazil": "The largest country in South America.",
    "france": "A European country famous for the Eiffel Tower.",
    "japan": "An island nation in East Asia known for technology.",
    "mexico": "A North American country south of the United States.",
    "germany": "A European country known for cars and engineering.",
    "italy": "A European country shaped like a boot.",
    "spain": "A European country known for flamenco and paella.",
    "egypt": "An African country famous for ancient pyramids.",
}

# Lives allowed for each difficulty level
DIFFICULTY_LIVES = {
    "Easy": 8,
    "Medium": 6,
    "Hard": 4,
}


# ---------------------------------------------------------------------------
# ASCII HANGMAN STAGES - Drawing updates after every wrong guess
# ---------------------------------------------------------------------------
def build_hangman_art(wrong_count, max_lives):
    """
    Return the ASCII hangman drawing for the current number of wrong guesses.
    Uses a fixed set of 8 stages that scale to any max_lives value.
    """
    # Standard 8-stage hangman (0 wrong through 7 wrong / game over)
    stages = [
        """
  +---+
  |   |
      |
      |
      |
      |
=========""",
        """
  +---+
  |   |
  O   |
      |
      |
      |
=========""",
        """
  +---+
  |   |
  O   |
  |   |
      |
      |
=========""",
        """
  +---+
  |   |
  O   |
 /|   |
      |
      |
=========""",
        """
  +---+
  |   |
  O   |
 /|\\  |
      |
      |
=========""",
        """
  +---+
  |   |
  O   |
 /|\\  |
 /    |
      |
=========""",
        """
  +---+
  |   |
  O   |
 /|\\  |
 / \\  |
      |
=========""",
        """
  +---+
  |   |
  O   |
 /|\\  |
 / \\  |
      |
=========""",
    ]

    # Map wrong guesses to a stage index based on max lives
    if wrong_count == 0:
        return stages[0]

    # Spread wrong guesses evenly across available stages
    stage_index = min(
        len(stages) - 1,
        round((wrong_count / max_lives) * (len(stages) - 1)),
    )
    # Ensure at least stage 1 when there is one wrong guess
    stage_index = max(1, stage_index) if wrong_count > 0 else 0
    return stages[stage_index]


# ---------------------------------------------------------------------------
# DISPLAY AND MENU FUNCTIONS
# ---------------------------------------------------------------------------
def print_welcome():
    """Display the game title and a short introduction."""
    print("\n" + "=" * 50)
    print("       WELCOME TO THE HANGMAN GAME!")
    print("=" * 50)
    print("Guess the hidden word one letter at a time.")
    print("Choose a difficulty and category to begin.\n")


def print_session_score(wins, losses):
    """Show the player's win/loss record for this session."""
    total = wins + losses
    print(f"\n--- Session Score: {wins} Win(s) | {losses} Loss(es) | {total} Game(s) ---")


def choose_difficulty():
    """
    Ask the player to pick a difficulty level.
    Returns the chosen level name and number of lives.
    """
    print("\n--- Choose Difficulty ---")
    options = list(DIFFICULTY_LIVES.keys())
    for index, level in enumerate(options, start=1):
        lives = DIFFICULTY_LIVES[level]
        print(f"  {index}. {level} ({lives} lives)")

    while True:
        choice = input("\nEnter your choice (1-3): ").strip()
        if choice in ("1", "2", "3"):
            level = options[int(choice) - 1]
            return level, DIFFICULTY_LIVES[level]
        print("Invalid choice. Please enter 1, 2, or 3.")


def choose_category():
    """
    Ask the player to pick a word category.
    Returns the chosen category name.
    """
    print("\n--- Select Category ---")
    categories = list(WORD_CATEGORIES.keys())
    for index, category in enumerate(categories, start=1):
        print(f"  {index}. {category}")

    while True:
        choice = input("\nEnter your choice (1-3): ").strip()
        if choice in ("1", "2", "3"):
            return categories[int(choice) - 1]
        print("Invalid choice. Please enter 1, 2, or 3.")


def select_random_word(category):
    """
    Pick a random word from the chosen category.
    Returns the word in lowercase.
    """
    return random.choice(WORD_CATEGORIES[category])


def build_display_word(word, guessed_letters):
    """
    Build the hidden word display (e.g. 'p _ _ h _ n' for 'python').
    Reveals letters the player has guessed correctly.
    """
    display = []
    for letter in word:
        if letter in guessed_letters:
            display.append(letter)
        else:
            display.append("_")
    return " ".join(display)


def clear_screen_section():
    """Print blank lines to separate each turn for cleaner output."""
    print("\n" + "-" * 50)


def display_game_state(category, display_word, lives, wrong_guesses, guessed_letters, max_lives):
    """
    Show all current game information on the screen:
    category, hangman art, word progress, lives, and guessed letters.
    """
    clear_screen_section()
    print(f"Category: {category}")
    print(build_hangman_art(wrong_guesses, max_lives))
    print(f"\nWord:  {display_word}")
    print(f"Lives remaining: {lives}")
    if guessed_letters:
        sorted_guesses = sorted(guessed_letters)
        print(f"Guessed letters: {', '.join(sorted_guesses)}")


# ---------------------------------------------------------------------------
# INPUT VALIDATION AND GAME LOGIC
# ---------------------------------------------------------------------------
def get_valid_guess(guessed_letters):
    """
    Ask for a single letter guess.
    Validates input and detects duplicate guesses.
    Returns the lowercase letter when valid.
    """
    while True:
        guess = input("\nGuess a letter (or type 'hint' for a hint): ").strip().lower()

        # Allow hint request to be handled by the main loop
        if guess == "hint":
            return "hint"

        # Must be exactly one alphabetic character
        if len(guess) != 1:
            print("Please enter only ONE letter at a time.")
            continue

        if not guess.isalpha():
            print("Please enter a valid alphabet letter (a-z).")
            continue

        if guess in guessed_letters:
            print(f"You already guessed '{guess}'. Try a different letter.")
            continue

        return guess


def use_hint(word, guessed_letters, hint_used):
    """
    Reveal one unguessed letter as a hint.
    Each game allows only one hint.
    Returns True if a hint was given, False if already used.
    """
    if hint_used:
        print("\nYou have already used your hint for this game!")
        return False, hint_used

    # Find letters in the word that have not been guessed yet
    unguessed = [letter for letter in set(word) if letter not in guessed_letters]
    if not unguessed:
        print("\nNo letters left to hint — you have guessed them all!")
        return False, hint_used

    hint_letter = random.choice(unguessed)
    guessed_letters.add(hint_letter)
    hint_text = WORD_HINTS.get(word, "No hint available for this word.")
    print(f"\n*** HINT ***")
    print(f"Clue: {hint_text}")
    print(f"Revealed letter: '{hint_letter}'")
    return True, True


def process_guess(guess, word, guessed_letters, lives):
    """
    Check if the guessed letter is in the word.
    Updates guessed letters and lives accordingly.
    Returns updated lives count and whether the guess was correct.
    """
    guessed_letters.add(guess)

    if guess in word:
        print(f"\nCorrect! The letter '{guess}' is in the word.")
        return lives, True
    else:
        lives -= 1
        print(f"\nWrong! The letter '{guess}' is not in the word.")
        return lives, False


def is_word_complete(word, guessed_letters):
    """Return True if every letter in the word has been guessed."""
    return all(letter in guessed_letters for letter in word)


def ask_play_again():
    """Ask if the player wants to start another round. Returns True or False."""
    while True:
        answer = input("\nWould you like to play again? (yes/no): ").strip().lower()
        if answer in ("yes", "y"):
            return True
        if answer in ("no", "n"):
            return False
        print("Please enter 'yes' or 'no'.")


# ---------------------------------------------------------------------------
# MAIN GAME LOOP
# ---------------------------------------------------------------------------
def play_round(wins, losses):
    """
    Run one full hangman round:
    difficulty → category → word → guess loop → win/lose.
    Returns updated win and loss counts.
    """
    # Step 1: Choose difficulty
    difficulty, max_lives = choose_difficulty()
    lives = max_lives

    # Step 2: Select category
    category = choose_category()

    # Step 3: Select random word
    word = select_random_word(category)
    guessed_letters = set()
    wrong_guesses = 0
    hint_used = False

    print(f"\nA {difficulty} word from '{category}' has been chosen. Good luck!")

    # Step 4 & 5: Main guess loop
    while True:
        display_word = build_display_word(word, guessed_letters)
        display_game_state(category, display_word, lives, wrong_guesses, guessed_letters, max_lives)

        # Check win condition before asking for another guess
        if is_word_complete(word, guessed_letters):
            print("\n" + "=" * 50)
            print(f"  YOU WIN! The word was: {word.upper()}")
            print("=" * 50)
            wins += 1
            break

        # Check lose condition
        if lives == 0:
            print("\n" + "=" * 50)
            print("  GAME OVER! You ran out of lives.")
            print(f"  The word was: {word.upper()}")
            print("=" * 50)
            losses += 1
            break

        # Get and process the player's guess
        guess = get_valid_guess(guessed_letters)

        if guess == "hint":
            _, hint_used = use_hint(word, guessed_letters, hint_used)
            continue

        lives, was_correct = process_guess(guess, word, guessed_letters, lives)
        if not was_correct:
            wrong_guesses += 1

    print_session_score(wins, losses)
    return wins, losses


def main():
    """Entry point: welcome the player and run games until they quit."""
    print_welcome()

    wins = 0
    losses = 0

    while True:
        wins, losses = play_round(wins, losses)

        if not ask_play_again():
            print("\nThanks for playing Hangman! See you next time.")
            print_session_score(wins, losses)
            break


# Run the game when this file is executed directly
if __name__ == "__main__":
    main()
