#Brooke Dotterweich 10/9/2025
#reverses a string 



def reverseStringV1(string):
    return string[::-1]

def reverseStringV2(string2):
    rev = "".join(reversed(string2))
    return rev

def reverseStringV3(string3):
    rev = ""
    length = len(string3)
    for i in range(length-1,-1,-1):
        rev += string3[i]
    return rev

def reverseStringV4(string4):
    res = ""
    for char in string4:
        res = char + res
    return res


def reverseStringV5(string5):
    res = ""
    i = len(string5) -1
    while i >=0:
        res += string5[i]
        i -= 1 
    return res






def main():
    string = input("Enter a word: ")
    reverseStringV1(string)
    print(reverseStringV1(string))
    string2 = input("Enter a word: ")
    reverseStringV2(string2)
    print(reverseStringV2(string2))
    string3 = input("Enter a word: ")
    reverseStringV3(string3)
    print(reverseStringV3(string3))
    string4 = input("Enter a word: ")
    reverseStringV4(string4)
    print(reverseStringV4(string4))
    string5 = input("Enter a word: ")
    reverseStringV5(string5)
    print(reverseStringV5(string5))

if __name__ == "__main__":
    main()
