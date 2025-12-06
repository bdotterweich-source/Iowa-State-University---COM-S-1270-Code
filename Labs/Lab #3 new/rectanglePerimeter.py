#Definition : The total distance of its outer boundary
#CITATION - URL: https://www.cuemath.com/measurement/perimeter-of-a-rectangle/
#CITATION - AUTHOR: CUEMATH
#CITATION - Date writen/ posted: not said 
#CITATION - Date Accessed: 9/11/2025





def calc_perimeter(length,width):
    perimeter=2*(length,width)
    return perimeter

def main():
    length = int(input("Please enter length number: "))
    width=int(input("Please enter width number: "))
    perimeter_val=calc_perimeter(length,width)
    print(perimeter_val)

if __name__ == "__main__":
    main()