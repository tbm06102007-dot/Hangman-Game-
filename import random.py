import random

words = ["python", "java", "database", "network", "software"]

play_again = "y"

while play_again == "y":
    word = random.choice(words)
    guessed = []
    lives = 6

    print("\n=== HANGMAN ===")
    print("The word has", len(word), "letters.")

    while lives > 0:
        display = ""
        for letter in word:
            if letter in guessed:
                display += letter + " "
            else:
                display += "_ "

        print("\nWord:", display)
        print("Lives left:", lives)

        if "_" not in display:
            print("You won!")
            break

        guess = input("Guess a letter: ").lower()

        if len(guess) != 1 or not guess.isalpha():
            print("Enter one letter only.")
        elif guess in guessed:
            print("Already guessed.")
        elif guess in word:
            guessed.append(guess)
            print("Correct!")
        else:
            guessed.append(guess)
            lives -= 1
            print("Wrong!")

    if lives == 0:
        print("\nGame over! The word was:", word)

    play_again = input("\nTry again? (y/n): ").lower()

print("Thanks for playing!")