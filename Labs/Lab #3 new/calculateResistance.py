#Definition :  refers to how much an object or material hinders or opposes the flow of electric current passing through it 
#CITATION - URL: https://fiveable.me/key-terms/ap-physics-1/resistance
#CITATION - AUTHOR: Fiveable
#CITATION - Date writen/ posted: not said 
#CITATION - Date Accessed: 9/11/2025




def resistance_calc(voltage,current):
    resistance=voltage/current
    return resistance

def main():
    voltage=int(input("Enter voltage: "))
    current = int(input("Enter current: "))
    res_val = resistance_calc(voltage,current)
    print(res_val)

if __name__ == "__main__":
    main()