#Brooke Dotterweich 10/29 Lab #4
#This lab finds the minnimum and maximum number of a list from user input


def takeIntList():
    list = []
    while True: 
        val = input("Enter a number or select * to end: ")
        if val == "*":
            break
        if val != "*":
            list.append(int(val))
    return list 

def findMax(lst):
    max = lst[0]
    for val in lst:
        if val > max:
            max = val
    return max

def findMin(lst):
    min = lst[0]
    for val in lst:
        if val < min: 
            min = val
    return min

def main():
    lst = takeIntList()
    print(lst)
    minimum = findMin(lst)
    print("The minimum value is " , minimum)
    maximum = findMax(lst)
    print("The maximum value is ", maximum)

if __name__ == "__main__":
    main()