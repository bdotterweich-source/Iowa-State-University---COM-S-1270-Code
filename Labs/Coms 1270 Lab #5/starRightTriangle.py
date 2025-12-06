#Brooke Dotterweich 10/5/2025
#Creates a triangle of starts using input for the amount of rows




def starRightTriangle(num):
    for i in range(1,num + 1):
        for j in range(1,i+1):
            print("*", end = " ")
        print('')


def main(): 
    num = int(input("Enter amount of rows: "))
    starRightTriangle(num)


if __name__ == "__main__":
    main()