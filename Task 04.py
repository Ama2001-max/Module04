import random
secret_number = random.randint(1, 10)
print("Guess the number between 1 and 10!")
while True :
    try :
        guess = int(input("Your Guess: "))
    except ValueError:
        print("Oops!  That was not a valid number. Try again.")
        continue
    if guess < secret_number :
        print("Your guess is too low.")
    elif guess > secret_number :
        print("Your guess is too high.")
    else :
        print("Congratulations! You guessed my number!")
        break