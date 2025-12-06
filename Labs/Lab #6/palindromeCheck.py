import reverseString 


def palindromeCheckV1(input1):
    find = reverseString.reverseStringV1(input1)
    if find==input1:
        return True
    else: 
        return False
    
def palindromeCheckV2(input2):
    rev = ""
    for i in range(len(input2)-1,-1,-1):
        rev += input2[i]
    if rev == input2: 
        return True 
    else: 
        return False 






def main():
    input1 = input("Enter a word: ")
    palindromeCheckV1(input1)
    print( palindromeCheckV1(input1))
    input2 = input("Enter a word: ")
    palindromeCheckV2(input2)
    print(palindromeCheckV2(input2))

if __name__ == "__main__":
    main()