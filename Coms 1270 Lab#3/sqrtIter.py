#Brooke Dotterweich          9/22/2025


x = int(input("Enter a number for x: "))
iterations = int(input("Enter a number for the for loop: "))

def sqrtIter(x,iterations):
    y = 1
    for i in range(iterations):
        y = ((x/y)+y)/2
    return y

def main():
    x = int(input("Enter a number for x: "))
    iterations = int(input("Enter a number for the for loop: "))
    sqrt_val = sqrtIter(x,iterations)
    print("The answer is: ",sqrt_val(x,iterations))

print(sqrtIter(x,iterations))

if __name__=="__main__":
    main()