#Brooke Dotteweich      9/23/2025
# Outputting a random number that was used from the input 

import random 

def randomProduct(a,b,c):
    answer = 1
    for i in range(a):
        e = random.randrange(b,c)
        answer *=e
    return answer

def main():
    a = int(input("Enter a value: "))
    b= int(input("Enter another value: "))
    d = int(input("Please enter your final value: "))
    c= d + 1
    answer_value = randomProduct(a,b,c)
    print(answer_value)

if __name__ == "__main__":
    main()