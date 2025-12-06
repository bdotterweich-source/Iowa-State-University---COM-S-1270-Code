
#Definition : The area of a figure is the number of unit squares that cover the surface of a closed figure

#CITATION - URL: https://www.splashlearn.com/math-vocabulary/geometry/area
#CITATION - AUTHOR: SplashLearn 
#CITATION - Date writen/ posted: Not said 
#CITATION - Date Accessed: 9/11/2025


def areaOfrectangle(base,height):
    area = base * height
    return area 


def main(): 
    base = int(input("Enter a number for the base: "))
    height= int(input("Enter a number for the height: "))
    print(f"The result of the area is: {areaOfrectangle}")

if __name__=="__main__":
    main()

