#Brooke Dotterweich      9/21/2025
#Create turtle and make a tridecagon using functions and for loops


import turtle 


def tridecagonTurtle(s,x,y,t):
    t.penup()
    t.goto(x,y)
    t.pendown()
    for i in range(13):
        t.forward(s)
        t.left(27.69)





def main():
    s = int(input("Enter side length: "))
    x = int(input("Enter the x coordinate: "))
    y = int(input("Enter the y coordinate: "))
    tess=turtle.Turtle()
    wn = turtle.Screen()       
    wn.bgcolor("lightblue")
    tess.color("hotpink")
    tess.pensize(2)
    tridecagonTurtle(s,x,y,tess)
    wn.exitonclick()
   

if __name__ == "__main__":
    main()


