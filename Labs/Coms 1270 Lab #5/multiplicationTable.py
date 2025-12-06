
#Brooke Dotterweich 10/5/2025
#Creates a multiplication table using the numbers given from input




def multiplicationTable(lowNum,highNum):
    for i in range(lowNum,highNum+1):
        for j in range(lowNum,highNum+1):
            print(i*j, end = " ")
        print()


def main():
    lowNum = int(input("Enter a lower number: "))
    highNum = int(input("Enter a higher number: "))
    multiplicationTable(lowNum,highNum)


if __name__ == "__main__":
    main()