import random

hiddenNumber = random.randint(0, 100)
print("Welcome to the Hidden Number Game!")

yourNumber = int(input("Give your guess! Your number should be between 0 and 100: "))

while yourNumber < 0 or yourNumber > 100:
    yourNumber = int(input("Re-enter a number between 0 and 100 "))

guess = 0
availGuesses = 5

while True:
    guess += 1
    availGuesses -= 1
    if availGuesses == 0:
        print("Game over!")
        print("The hidden number was", hiddenNumber)
        break

    if hiddenNumber == yourNumber:
        print("Congrantulations! The hidden number was " + str(yourNumber) + ". You won! You guessed the number with " + str(guess) + " guesses")
        break
    elif hiddenNumber > yourNumber:
        print("The hidden number is greater. Give a bigger number")
    else:
        print("The hidden number is smaller. Give a smaller number")
    yourNumber = int(input("Give your guess! Your number should be between 0 and 100: "))
