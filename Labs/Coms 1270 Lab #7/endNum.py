#Brooke Dotterweich 10/29 Lab #7
#This code creates a list from user input and moves the desired input number to the end of the list



def endNum(intList, num):
    list = []
    x = 0
    for i in range(len(intList)):
        if intList[i] == num: 
            x += 1
        else:
            list.append(intList[i])
    for i in range(x):
        list.append(num)
    return list 

def start():
    intList = []
    x = False 
    while x == False: 
        number = input("Enter a number or put * to end: ")
        if number != "*":
            intList.append(int(number))
        else:
            break
    return intList 

def main():
    e = start()
    print(e)
    num = int(input("Enter a integer: "))
    n = endNum(e,num)
    print(n)

if __name__ == "__main__":
    main()