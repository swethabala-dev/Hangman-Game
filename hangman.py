import random

words = ["python", "purdue", "programming", "challenge", "computer"]

# Function to choose a random word from the list
chosen_word = random.choice(words)
word_display = ['_' for _ in chosen_word]  # Creates a list of underscores for each letter in the chosen word
attempts = 8 # Number of attempts the player has

print("Hello! Welcome to Hangman!")

while attempts > 0 and '_' in word_display:
    print ("\n" + ' '.join(word_display)) 
    guess = input("Guess a letter: ").lower()
    if guess in chosen_word:
            for index, letter in enumerate(chosen_word):
                if letter == guess:
                    word_display[index] = guess # Reveals the letter 
    else:
            print ("Incorrect guess.")
            attempts -= 1

#Game Results
if '_' not in word_display:
    print("\nCongratulations! You've guessed the word: " + chosen_word)
else:
    print("\nSorry, you've run out of attempts. The word was: " + chosen_word)