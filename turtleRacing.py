import turtle
import time
import random

WIDTH, HEIGHT = 500, 500
COLORS = ['BROWN','RED','PURPLE','BLACK', 'GREEN', 'PINK','ORANGE','BLUE','YELLOW','CYAN']

def get_Number_of_racers():
    while True:
        number_Of_Turtles = input("select the number of racers between 2 - 10: ")
        if number_Of_Turtles.isdigit():
            number_Of_Turtles = int(number_Of_Turtles)
        else:
            print("invalid input....... Try again!!")
            continue

        if 2 <= number_Of_Turtles <= 10:
            return number_Of_Turtles
        else:
            print("the entered number is not in the range of 2-10")

def race(colors):
    turtles = create_turtles(colors)

    while True:
        for racer in turtles:
            distance = random.randrange(1,20)
            racer.forward(distance)

            x,y = racer.pos()
            if y >= HEIGHT // 2 - 10:
                return colors[turtles.index(racer)]

def create_turtles(colors):
    turtles = []
    spacingx = WIDTH // (len(colors) + 1)

    for i, color in enumerate(colors):
        racer = turtle.Turtle()
        racer.color(color)
        racer.shape('turtle')
        racer.left(90)
        racer.penup()
        racer.setpos(-WIDTH // 2 + (i+1) * spacingx, -HEIGHT//2 + 20)
        racer.pendown()
        turtles.append(racer)

    return turtles

def turtle_init():
    screen = turtle.Screen()
    screen.setup(WIDTH,HEIGHT)
    screen.title('trutleRaching(@_@)')

racers = get_Number_of_racers()
turtle_init()


random.shuffle(COLORS)
colors = COLORS[:racers]

winner = race(colors)
print(f"The winner is the {winner.lower()} turtle!")
turtle.done()  # keeps the window open until you close it