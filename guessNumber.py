import random

top_range = input("type your number: ")

if top_range.isdigit():
    top_range = int(top_range)

    if top_range <=0:
        print("type number greater than zero")
        quit()
else:
    print("plase type a number next time.")
    quit()


random_number = random.randint(0, top_range)
guesses = 0

while True:
    guesses += 1
    user_guess = input("make a guess: ")
    if user_guess.isdigit():
        user_guess = int(user_guess)
    else:
        print("plase type a number next time.")
        continue

    if user_guess == random_number:
        print("u won")
        break
    else:
        if user_guess > random_number:
            print("u were above the number")
        else:
            print("u were below it")

print("you got it in", guesses, "tries")