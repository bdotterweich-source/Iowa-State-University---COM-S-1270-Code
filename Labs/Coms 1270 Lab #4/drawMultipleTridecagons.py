#Brooke Dotterweich 9/28/2025
#This number will repeat drawing the Tridecagon taking user inputs

import turtle 


def tridecagonTurtle(s,x,y,t):
    t.penup()
    t.goto(x,y)
    t.pendown()
    for i in range(13):
        t.forward(s)
        t.left(27.69)


def drawMultipleTridecagons(s,x,y,nr,sr,t):
    for i in range(nr):
        new_x = x + sr * i
        
        tridecagonTurtle(s,new_x, y,t)


def main():
    s = int(input("Enter side length: "))
    x = int(input("Enter the x coordinate: "))
    y = int(input("Enter the y coordinate: "))
    nr = int(input("Enter the amount of times it should be repeated: "))
    sr = int(input("Enter the amount of space the tridecagon should move: "))
    tess=turtle.Turtle()
    wn = turtle.Screen()       
    wn.bgcolor("lightblue")
    tess.color("hotpink")
    tess.pensize(2)

    drawMultipleTridecagons(s,x,y,nr, sr, tess)

    wn.exitonclick()
   

if __name__ == "__main__":
    main()


