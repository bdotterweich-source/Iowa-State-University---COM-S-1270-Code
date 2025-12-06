#Brooke Dotterweich 10/5/2025
#Make a diamond using numbers


def numberdiamond(num):
    for i in range(1,num+1):
        print(" " * (num - i), end = "")
        for j in range(1,i+1):
            print(j, end = " ")
        print(" ")
    for k in range(num-1,0,-1):
        print(" " * (num-k), end = "")
        for l in range(1,k+1):
            print(l,end=" ")
        print("")

def main():
    num = int(input("Please input a number: "))
    numberdiamond(num)


if __name__ == "__main__":
    main()