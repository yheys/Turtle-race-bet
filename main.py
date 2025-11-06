from turtle import Turtle,Screen
import random

screen=Screen()
screen.setup(500,400)

user_bet=screen.textinput(title=" Make your bet", prompt="which wiil win? ")
print(user_bet)
colors = ["red", "blue", "green", "yellow", "purple", "orange", "brown"]

y_pos=[-150,-100,-50,0,50,100,150]

all_turtle=[ ]
for i in range(0,7):
    yhe=Turtle(shape="turtle")
    yhe.color(colors[i])
    yhe.penup()
    yhe.goto(x=-230,y=y_pos[i])
    all_turtle.append(yhe)

is_race_on=True

while is_race_on:
    for turtle in all_turtle:
        if turtle.xcor()>230:
            is_race_on = False
            winner=turtle.pencolor()
            if winner== user_bet:
                print("Congra! you win.")
            else:
                print(f"Sorry the winner is {winner}.")
        speed = random.randint(10, 25)
        turtle.fd(speed)

screen.exitonclick()
