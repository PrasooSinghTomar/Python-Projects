import random

def guess(X):
    random_number = random.randint(1,X)
    guess = 0
    while guess != random_number:
        guess = int(input(f"Guess a number between 1 and {X}: "))
        if guess < random_number:
            print("Too low! Try again.")
        elif guess > random_number:
            print("Too high! Try again.")       
    print(f"Congratulations! You've guessed the number {random_number} Correctly!")

def Guess_computer(x):
    low = 1
    high = x
    feedback = " "
    while feedback != "C":
        if low != high:
            guess = random.randint(low, high)
        else:
            guess = low # or high, since low and high are the same
        feedback = input(f"Is {guess} too high (H), too low (L), or correct (C)? ").upper()
        if feedback == "H":
            high = guess - 1
        elif feedback == "L":
            low = guess + 1
    print(f"The computer guessed your number {guess} correctly!") 

# guess(10)
Guess_computer(10)