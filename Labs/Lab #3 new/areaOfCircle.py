#Definition :  the region occupied by the circle in a two-dimensional plane
#CITATION - URL: https://www.chilimath.com/lessons/geometry-lessons/area-of-a-circle/
#CITATION - AUTHOR: Chili Math 
#CITATION - Date writen: Doesn't say
#CITATION - Date Accessed: 9/11/2025


import math

def area_calculator(radius):
    area = math.pi*(radius**2)
    return area

def main():
    radius = int(input("Please enter a number for your radius: "))
    area_value = area_calculator(radius)
    print(area_value)

if __name__=="__main__":
    main()
                 