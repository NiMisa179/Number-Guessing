# 1. Description
# Number-Guessing
This is a number guessing application. A random numner between 0 and 100 is picked when the program starts. The user must guess the number and they have 5 guesses.

# 2. Features
* A random number is stored in the variable hiddenNumber
* Uses randint and imports random
* Provided messages lead the user to guess the hidden number

# 3. Technologies
* Python3
* import library "random"
* randint
* Loops

# 4. Execute the program
1. Save the script as:
   NumberGe.py
2. Run the program:
   python NumberGe.py

# 5. Structure
``` text
NumberGuessing/    

├── numberGe.py         # Main program
└── README.md           # Project Documentation
``` 

# 6. Example Output

``` plaintext

Welcome to the Hidden Number Game!
Give your guess! Your number should be between 0 and 100: 50
The hidden number is smaller. Give a smaller number
Give your guess! Your number should be between 0 and 100: 25
Congrantulations! The hidden number was 25. You won! You guessed the number with 2 guesses

Process finished with exit code 0


```
Failure
``` plaintext
Welcome to the Hidden Number Game!
Give your guess! Your number should be between 0 and 100: 50
The hidden number is greater. Give a bigger number
Give your guess! Your number should be between 0 and 100: 75
The hidden number is greater. Give a bigger number
Give your guess! Your number should be between 0 and 100: 87
The hidden number is smaller. Give a smaller number
Give your guess! Your number should be between 0 and 100: 81
The hidden number is smaller. Give a smaller number
Give your guess! Your number should be between 0 and 100: 78
Game over!
The hidden number was 79

Process finished with exit code 0
```

# 7. Future Improvements
* GUI

# 8. Author
Nikos Misailidis
Github: https://github.com/NiMisa179
