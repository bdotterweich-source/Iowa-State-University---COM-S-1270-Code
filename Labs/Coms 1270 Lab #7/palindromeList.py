def creatingList():
    list = []
    while True:
        characters = input("Enter a word or press * to stop: ")
        if characters == "*":
            break
        if characters != "*":
            list.append(characters)
    return list 
    
def palindromeList(lst):
    for i in range(len(lst) // 2):
        if lst[i] != lst[len(lst)-1-i]:
            return False
    return True 

def main():
    lst = creatingList()
    print(lst)
    val = palindromeList(lst)
    print(val)


if __name__ == "__main__":
    main()