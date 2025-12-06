#Brooke Dotterweich 10/5/2025
#Takes input from user and creates a pyramid of numbers up until the users number

num = int(input("Enter a number: "))

def numberPyramid():
    for i in range(1,num+1):
        print(" " * (num - i), end = "")
        for j in range(1,i+1):
            print(j, end = " ")
        print("")

        


def main():
    numberPyramid()

if __name__ == "__main__":
    main()