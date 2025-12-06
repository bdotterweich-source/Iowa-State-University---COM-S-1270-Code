# fix version2 for the cases when input2 is not a substring of input1


def main():
    input1 = input("Enter a word: ")
    input2 = input("Enter word in the other word: ")
    returnVal = findSubStringV1(input1,input2)
    print(returnVal)
    input3 = input("Enter a word: ")
    input4 = input("Enter a the substring word: ")
    returnVal2 = findSubStringV2(input3,input4)
    print(returnVal2)
    input5 = input("Enter a word: ")
    input6 = input("Enter another word: ")
    returnVal3 = findSubStringV3(input5,input6)
    print(returnVal3)




def findSubStringV1(input1,input2):
    find = input1.find(input2)
    if find != -1: 
        return find
    else: 
        return -1
    
def findSubStringV2(input3, input4):
    if input4 in input3:
        find = input3.index(input4)
        return find
    else: 
        return -1
    
def findSubStringV3(input5, input6):
    l = len(input5)
    s = len(input6)
    for i in range((l-s) + 1):
        x = True
        for k in range(s):
            if input5[i+k] != input6[k]:
                x = False
                break
        if x: 
            return i
    return -1
    
if __name__ == "__main__":
    main()