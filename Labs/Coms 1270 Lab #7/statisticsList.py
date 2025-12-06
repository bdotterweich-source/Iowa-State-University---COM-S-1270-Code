#Brooke Dotterweich 10/29 Lab #7
#Finds mean and median from a list of random numbers between 200 and 500 
import random 

def generateInput():
    num = random.randint(200,501)
    list = []
    for i in range(num):
        list.append(random.randint(1,2001))
    return list 
    
def findMean(x):
    count = 0
    for i in range (len(x)):
        count += x[i]
    mean = count //len(x)
    return mean 

def findMedian(x):
    x.sort()
    median = len(x)
    if median % 2 != 0:
        median_index = median // 2
        middle = x[median_index]
    else: 
        mid1 = x[median // 2 -1]
        mid2 = x[median // 2]
        middle = (mid1+mid2)/2
    return middle
    




def main():
    x = generateInput()
    print(x)
    y = findMean(x)
    print("The mean is: " , y)
    z = findMedian(x)
    print("The median is " , z)
    
if __name__ == "__main__":
    main()

