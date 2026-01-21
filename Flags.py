import turtle
import random
scn = turtle.Screen()
scn.bgcolor("white")
t = turtle.Turtle()
turtle.title("shapes")
points = 0
lives = 3

def Italy():
    t.goto(0,0)
    t.pd()
    t.fillcolor("green")
    t.begin_fill()
    for i in range(2):
        t.forward(75)
        t.right(90)
        t.forward(150)
        t.right(90)
    t.end_fill()
    t.pu()
    t.goto(75,0)
    t.pd()
    t.fillcolor("white")
    t.begin_fill()
    for i in range(2):
        t.forward(75)
        t.right(90)
        t.forward(150)
        t.right(90)
    t.end_fill()
    t.pu()
    t.goto(150,0)
    t.pd()
    t.fillcolor("red")
    t.begin_fill()
    for i in range(2):
        t.forward(75)
        t.right(90)
        t.forward(150)
        t.right(90)
    t.end_fill()
    t.pu()

def France():
    t.goto(0, 0)
    t.pd()
    t.fillcolor("blue")
    t.begin_fill()
    for i in range(2):
        t.forward(75)
        t.right(90)
        t.forward(150)
        t.right(90)
    t.end_fill()
    t.pu()
    t.goto(75, 0)
    t.pd()
    t.fillcolor("white")
    t.begin_fill()
    for i in range(2):
        t.forward(75)
        t.right(90)
        t.forward(150)
        t.right(90)
    t.end_fill()
    t.pu()
    t.goto(150, 0)
    t.pd()
    t.fillcolor("red")
    t.begin_fill()
    for i in range(2):
        t.forward(75)
        t.right(90)
        t.forward(150)
        t.right(90)
    t.end_fill()
    t.pu()

def Germany():
    t.goto(0, 0)
    t.pd()
    t.fillcolor("black")
    t.begin_fill()
    for i in range(2):
        t.forward(200)
        t.right(90)
        t.forward(50)
        t.right(90)
    t.end_fill()
    t.goto(0, -50)
    t.pd()
    t.fillcolor("red")
    t.begin_fill()
    for i in range(2):
        t.forward(200)
        t.right(90)
        t.forward(50)
        t.right(90)
    t.end_fill()
    t.goto(0, -100)
    t.pd()
    t.fillcolor("yellow")
    t.begin_fill()
    for i in range(2):
        t.forward(200)
        t.right(90)
        t.forward(50)
        t.right(90)
    t.end_fill()

def Lithuania():
    t.goto(0, 0)
    t.pd()
    t.fillcolor("yellow")
    t.begin_fill()
    for i in range(2):
        t.forward(200)
        t.right(90)
        t.forward(50)
        t.right(90)
    t.end_fill()
    t.goto(0, -50)
    t.pd()
    t.fillcolor("green")
    t.begin_fill()
    for i in range(2):
        t.forward(200)
        t.right(90)
        t.forward(50)
        t.right(90)
    t.end_fill()
    t.goto(0, -100)
    t.pd()
    t.fillcolor("red")
    t.begin_fill()
    for i in range(2):
        t.forward(200)
        t.right(90)
        t.forward(50)
        t.right(90)
    t.end_fill()

def Austria():
    t.goto(0, 0)
    t.pd()
    t.fillcolor("red")
    t.begin_fill()
    for i in range(2):
        t.forward(200)
        t.right(90)
        t.forward(50)
        t.right(90)
    t.end_fill()
    t.goto(0, -50)
    t.pd()
    t.fillcolor("white")
    t.begin_fill()
    for i in range(2):
        t.forward(200)
        t.right(90)
        t.forward(50)
        t.right(90)
    t.end_fill()
    t.goto(0, -100)
    t.pd()
    t.fillcolor("red")
    t.begin_fill()
    for i in range(2):
        t.forward(200)
        t.right(90)
        t.forward(50)
        t.right(90)
    t.end_fill()

def Russia():
    t.goto(0, 0)
    t.pd()
    t.fillcolor("white")
    t.begin_fill()
    for i in range(2):
        t.forward(200)
        t.right(90)
        t.forward(50)
        t.right(90)
    t.end_fill()
    t.goto(0, -50)
    t.pd()
    t.fillcolor("blue")
    t.begin_fill()
    for i in range(2):
        t.forward(200)
        t.right(90)
        t.forward(50)
        t.right(90)
    t.end_fill()
    t.goto(0, -100)
    t.pd()
    t.fillcolor("red")
    t.begin_fill()
    for i in range(2):
        t.forward(200)
        t.right(90)
        t.forward(50)
        t.right(90)
    t.end_fill()

countries = [Italy,France, Germany ,Lithuania,  Austria, Russia]

while lives > 0 and len(countries) > 0:
    t.reset()
    flag = random.choice(countries)
    flag()
    answer = input("Guess the flag: ")
    if answer == flag.__name__:
        print("Correct")
        points = points + 1
        # points += 1
        countries.remove(flag)
    else:
        print("Wrong")
        lives = lives - 1
          #lives -= 1
    print("Points: ", points)
    print("Lives: ", lives)

    if lives == 0:
        print("You lose")

    if points == 6:
        print("Perfect score")
    else:
        print("Good try")













turtle.done()
