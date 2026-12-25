import random

WORDS = ["python", "coding", "laptop", "internet", "program"]
MAX_WRONG = 6


def play():
    word = random.choice(WORDS)
    guessed = []
    wrong = 0

    print("=== HANGMAN ===")
    while wrong < MAX_WRONG:
        display = " ".join(c if c in guessed else "_" for c in word)
        print(f"\nWord: {display}")
        print(f"Wrong guesses left: {MAX_WRONG - wrong}")

        if "_" not in display:
            print("You won! The word was", word)
            return

        guess = input("Guess a letter: ").lower().strip()
        if len(guess) != 1 or not guess.isalpha():
            print("Enter a single letter.")
        elif guess in guessed:
            print("Already guessed that letter.")
        else:
            guessed.append(guess)
            if guess in word:
                print("Correct!")
            else:
                wrong += 1
                print("Wrong!")

    print("\nGame over! The word was:", word)


if __name__ == "__main__":
    play()
