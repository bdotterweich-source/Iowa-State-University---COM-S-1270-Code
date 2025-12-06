
#Definition : the perimeter of the circle
#CITATION - AUTHOR: CUEMATH
#CITATION - Date writen/ posted: doesn't say 
#CITATION - Date Accessed: 9/11/2025




import math 

def circumference(radius):
    circumference = 2 * math.pi * radius
    return circumference 

def main():
    radius=int(input("Please enter radius: "))
    circum_val= circumference(radius)
    print(circum_val) 

if __name__ == "__main__":
    main()