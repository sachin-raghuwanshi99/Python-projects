print("Welcome to my quiz game")

playing = input("Do u want to play? ")

if playing.lower() != "yes":
    quit()

print ("Okay! Let's play :)")
score = 0 

answer = input("What does CPU Stand for? ")
if answer.lower() == "central processing unit":
    print('correct!')
    score += 1
else:
    print('Incorrect answer!!')


answer = input("What does GPU Stand for? ")
if answer.lower() == "graphics processing unit":
    print('correct!')
    score += 1
else:
    print('Incorrect answer!!')


answer = input("What does RAM Stand for? ")
if answer.lower() == "random access memory":
    print('correct!')
    score += 1
else:
    print('Incorrect answer!!')


answer = input("What does PSU Stand for? ")
if answer.lower() == "power supply":
    print('correct!')
    score += 1
else:
    print('Incorrect answer!!')


print("you got " + str((score/4)*100) + "%")