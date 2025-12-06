#Brooke Dotterweich 10/29 Lab #7
#Creates a list from user input and moves the list either right if the number is positive, or left if the number is negative


def makingList():
    list = []
    while True:
        integer = (input("Enter an integer or * to quit: "))
        if integer == "*":
            break
        if integer != "*":
            list.append(int(integer))
    return list


def rotateList(lst, rot):
    newList = []
    length = len(lst)
    rot = rot % length
    if rot > 0:
        return lst[-rot:] + lst[:-rot]
    else: 
        return lst[rot:] + lst[:rot]

def main():
    lst = makingList()
    print(lst)
    rot = int(input("Give a number: "))
    print(rotateList(lst,rot))


if __name__ == "__main__":
    main()