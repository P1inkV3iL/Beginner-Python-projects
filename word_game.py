secret_word = "fish"

guess = input("Guess the secret word: ")

if guess == secret_word:
    print("Correct! You guessed the word.")
else:
    print("Incorrect. The word was:", secret_word)

