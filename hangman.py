import random

def hangman():
    words = ["python", "code", "alpha", "intern", "project"]
    word = random.choice(words)
    guessed = ["_"] * len(word)
    attempts = 6
    guessed_letters = []

    print("Welcome to Hangman Game!")
    while attempts > 0 and "_" in guessed:
        print("\nWord: ", " ".join(guessed))
        print(f"Attempts left: {attempts}")
        guess = input("Guess a letter: ").lower()

        if guess in guessed_letters:
            print("You already guessed that letter.")
            continue
        guessed_letters.append(guess)

        if guess in word:
            for i, letter in enumerate(word):
                if letter == guess:
                    guessed[i] = guess
            print("Correct guess!")
        else:
            attempts -= 1
            print("Wrong guess!")

    if "_" not in guessed:
        print(f"\nCongratulations! You guessed the word: {word}")
    else:
        print(f"\nGame Over! The word was: {word}")

hangman()
