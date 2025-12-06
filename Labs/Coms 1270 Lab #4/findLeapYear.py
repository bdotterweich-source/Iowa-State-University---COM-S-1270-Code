#Brooke Dotterweich 9/29/2025
#Indentify if the year the user inputs is a leap year or not 

def calcYear(year):
    if (year % 4 == 0 and year % 100 != 0) or (year % 400 == 0):
        return True
    else: 
        return False 
    
def main(): 
    year = int(input(f"Please input a year: "))
    y = calcYear(year)
    if y == True: 
        print("Yes this is a lep year!")
    else: 
        print("No this is not a leap year!")

if __name__=="__main__":
    main()


    