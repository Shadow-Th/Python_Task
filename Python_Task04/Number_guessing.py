import random
def guess(n):
    number = random.randint(1,n)
    while True:
        num = int(input("Enter a number"))
        if num < number:
            print("Your guess is too low")
        elif num > number:
            print("Your guess is too high")
        else:
            print("Congratulations! You guessed the number.")
            break
guess(100)