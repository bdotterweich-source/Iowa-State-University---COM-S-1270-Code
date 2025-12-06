#Brooke Dotterweich 10/5/2025
#creates a triangle of numbers where each line only has the same number

def sameNumberTriangle(num):
    for i in range(1, num + 1):
        for j in range(1, i + 1):
            print(i,end = " ")
        print()


def main():
    num = int(input("Enter a number: "))
    sameNumberTriangle(num)


if __name__ == "__main__":
    main()