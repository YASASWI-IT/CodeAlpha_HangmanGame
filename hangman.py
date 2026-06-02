import random

def hangman():
    words = ["apple", "banana", "tiger", "python", "orange"]
    word = random.choice(words)

    guessed_letters = []
    attempts = 6

    print("🎮 Hangman Game Started!")
    print("You have 6 attempts\n")

    while attempts > 0:

        # display word
        display = ""
        for letter in word:
            if letter in guessed_letters:
                display += letter + " "
            else:
                display += "_ "

        print("Word:", display)

        # win condition
        if "_" not in display:
            print("\n🎉 You Win!")
            break

        guess = input("Enter a letter: ").lower()

        if guess in guessed_letters:
            print("⚠️ Already guessed!\n")
            continue

        guessed_letters.append(guess)

        if guess in word:
            print("✅ Correct!\n")
        else:
            attempts -= 1
            print(f"❌ Wrong! Attempts left: {attempts}\n")

    if attempts == 0:
        print(f"💀 Game Over! Word was: {word}")

hangman()
