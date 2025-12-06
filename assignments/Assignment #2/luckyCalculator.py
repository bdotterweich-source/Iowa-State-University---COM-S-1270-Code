#Brooke Dotterweich       9/24/2025
#Assignment 2, Lucky calculator
#This asignments creates a calculator with 7 different options including a lucky number
import random 



def calculator():
    character = input("Please select a calculation [+],[-],[*],[/],[//],[%],[**]: ")
    if character == "+":
        integer = int(input("Enter an Integer: "))
        integer2 = int(input("Enter an Integer: "))
        answer = integer + integer2
        print("The result of your calcualtion was: ",answer)
    elif character == "-":
        integer = int(input("Enter an Integer: "))
        integer2 = int(input("Enter an Integer: "))
        answer1 = integer - integer2
        print("The result of your calcualtion was: ",answer1)
    elif character == "*":
        integer = int(input("Enter an Integer: "))
        integer2 = int(input("Enter an Integer: "))
        answer3 = integer * integer2
        print("The result of your calcualtion was: ",answer3)
    elif character == "/":
        integer = int(input("Enter an Integer: "))
        integer2 = int(input("Enter an Integer: "))
        answer4 = integer / integer2
        print("The result of your calcualtion was: ",answer4)
    elif character == "//":
        integer = int(input("Enter an Integer: "))
        integer2 = int(input("Enter an Integer: "))
        answer5 = integer // integer2
        print("The result of your calcualtion was: ",answer5)
    elif character == "%":
        integer = int(input("Enter an Integer: "))
        integer2 = int(input("Enter an Integer: "))
        answer6 = integer % integer2
        print("The result of your calcualtion was: ",answer6)
    elif character == "**":
        integer = int(input("Enter an Integer: "))
        integer2 = int(input("Enter an Integer: "))
        answer7 = integer ** integer2
        print("The result of your calcualtion was: ",answer7)
    else: 
        print("Error: You must enter either [+],[-],[*],[/],[//],[%], or [**] ")

def luckyCalculator():
    x = int(input("Enter a number: "))
    y =int(input("Enter another number: "))
    lucky = random.randrange(x,y)
    print("Your lucky number is: " ,{lucky} )
    
def quit():
    print("Goodbye")
    

def main():
    print("The Lucky Calculator!")
    print("By: Brooke Dotterweich")
    print("[COM S 127]")
    print()

    print("What would you like to do?")
    options = input("[c]alculator, [l]ucky number, [q]uit: ")
    if options == "c":
        calculator() 
    elif options == "l":
        luckyCalculator()
    elif options == "q":
        quit()
    else:
        print("Error: input is not right, Please try again.")
        main()
       
    





if __name__ == "__main__":
    main()