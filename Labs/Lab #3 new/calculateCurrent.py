#Definition :  he amount of charge passing a point over a period of time.
#CITATION - URL: https://physics.stackexchange.com/questions/669082/electric-current-definition
#CITATION - AUTHOR: doesn't say 
#CITATION - Date writen/ posted: doesn't say 
#CITATION - Date Accessed: 9/11/2025




def current_calc(voltage,resistance):
    current = voltage/resistance 
    return current

def main():
    voltage = int(input("Enter voltage number: "))
    resistance=int(input("Enter number for resistance: "))
    current_val = current_calc(voltage,resistance)
    print(current_val)

if __name__ == "__main__":
    main()