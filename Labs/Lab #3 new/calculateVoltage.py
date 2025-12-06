#Definition :  the difference in the electric potential between two points 
#CITATION - URL: https://byjus.com/physics/unit-of-voltage/
#CITATION - AUTHOR: Doesn't say 
#CITATION - Date writen/ posted: not said 
#CITATION - Date Accessed: 9/11/2025





def voltage_calc(current,resistance):
    voltage=current*resistance
    return voltage

def main():
    current = int(input("Enter current: "))
    resistance=int(input("Enter resistance: "))
    volt_calc = voltage_calc(current,resistance)
    print(volt_calc)

if __name__ == "__main__":
    main()
