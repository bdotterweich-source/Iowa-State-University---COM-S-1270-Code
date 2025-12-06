
#Definition : The area of a figure is the number of unit squares that cover the surface of a closed figure

#CITATION - URL: https://www.splashlearn.com/math-vocabulary/geometry/area
#CITATION - AUTHOR: SplashLearn 
#CITATION - Date writen/ posted: Not said 
#CITATION - Date Accessed: 9/11/2025




def area_calc(base,height):
    area=base*height
    return area

def main():
    base = int(input("Enter base number: "))
    height = int(input("Enter height number: "))
    areaOfRect = area_calc(base,height) 
    print(areaOfRect)

if __name__ == "__main__":
    main()