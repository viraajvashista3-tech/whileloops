import random
print("You will have to guess my number from 1 to 10: ")
number = random.randint(1,10)
guess = 0
while number != guess:
    guess = int(input("Guess my number: "))
    if guess < 1 or guess > 10:
        print("Invalid input")
    elif guess < number:
        print("Too low")
    elif guess > number:
        print("Too high")
    else:
        print("Correct guess")