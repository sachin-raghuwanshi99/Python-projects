name = input("Type your name: ")
print("welcome", name, "to the adventure!")

answer = input("You are in a dirt road, it has come to an end and you can go left or right. Which way would you like to go? ").lower()

if answer == "left":
    answer = input("You come to a river, you can walk around it or swim accross it? Type walk to around and swim to swim acrocss: ")

    if answer == "swim":
        print("you swim across & eaten by an aligator")
    elif answer == "walk":
        print("you walked for a kilometer, ran out of water and lost the game")
    else:
        print('Not a valid option. You lose.')

elif answer == "right":
    answer = input("You come to a bridge, it looks wobbly, do you want to cross it or head back (cross/back)? ")

    if answer == "back":
        print("you go back and lose")
    elif answer == "cross":
        answer = input("You cross the bridge and meet a stranger. Do you talk to them (yes/no)? ")

        if answer == "yes":
            print("you talk to the stranger and they give you gold. You win!")
        elif answer == "no":
            print("you ignore the stranger and they are offended. You lose!")
        else:
            print('Not a valid option. You lose.')

else:
    print('Not a valid option. You lose.')

print("thank you for trying", name)