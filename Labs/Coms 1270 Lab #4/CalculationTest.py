#Brooke Dotterweich 9/30/2025
#Asks users what function to use and outputs calculation as asked 


import myShapes
import myPhysics 
import myOhmsLaw 
import myFinances 

def main(): 
    i = True 
    while i: 
        function = input("What function do you want to use: ")
        if function == "myShapes":
            decision1 = input("Which formula would you like, [a]rea_calc, [c]alc_perimeter, ar[e]a_calculator, or circum[f]erence: ")
            if decision1 == "a":
                base = int(input("Enter base: "))
                height = int(input("Enter Height: "))
                print(myShapes.area_calc(base,height))
            elif decision1 == "c":
                length = int(input("Enter length: "))
                width = int(input("Enter width: "))
                print(myShapes.calc_perimeter(length,width))
            elif decision1 == "e":
                radius1 = int(input("Enter radius: "))
                print(myShapes.area_calculator(radius1))
            elif decision1 == "f":
                radius2 = int(input("Enter radius: "))
                print(myShapes.circumference(radius2))
            else: 
                print("That is not an option, try again.")
        elif function == "myPhysics":
            decision2 = input("What would you like to do : [d]istance_calc or [c]alc_finalVelocity? ")
            if decision2 == "d":
                speed = int(input("Enter speed: "))
                time1 = int(input("Enter time: "))
                print(myPhysics.distance_calc(speed, time1))
            elif decision2 == "c":
                initialVelocity = int(input("Enter initial Velocity: "))
                acceleration = int(input("Enter acceleration: "))
                time2 = int(input("Enter time: "))
                print(myPhysics.calc_finalVelocity(initialVelocity, acceleration,time2))
            else: 
                print("That is not an option, try again.")
        elif function == "myOhmsLaw":
            decision3 = input("What would you like to do: [v]oltage_calc, [r]esistance_calc,[c]urrent_calc?")
            if decision3 =="v":
                current1 = int(input("Enter the current: "))
                resistance1 = int(input("Enter the resistance: "))
                print(myOhmsLaw.voltage_calc(current1,resistance1))
            elif decision3 == "r": 
                voltage1 = int(input("Enter the voltage: "))
                current2 = int(input("Enter the current: "))
                print(myOhmsLaw.resistance_calc(voltage1,current2))
            elif decision3 == "c":
                voltage2 = int(input("Enter the voltage: "))
                resistance2 = int(input("Enter the resistance: "))
                print(myOhmsLaw.current_calc(voltage2,resistance2))
            else: 
                print("That is not an option, try again.")
        elif function == "myFinances" :
            decision4 = input("What would you like to do: [a]nnualPercentageRate_calc or [c]ompoundAmt? ")
            if decision4 == "a":
                interestCharges = int(input("Enter interest Charge: "))
                fees = int(input("Enter Fee amount: "))
                loanAmount = int(input("Enter loan amount: "))
                numberOfDays = int(input("Enter amount of days: "))
                print(myFinances.annualPercentageRate_calc(interestCharges,fees,loanAmount,numberOfDays))
            if decision4 == "c":
                principleAmount = int(input("Enter pricnicple amount: "))
                interestRate = int(input("Enter interestRate: "))
                time = int(input("Enter time: "))
                numberCompounds = int(input("Enter number compounds: "))
                print(myFinances.compoundAmt(principleAmount,interestRate,time,numberCompounds))
            else: 
                print("That is not an option, try again.")
        elif function == "quit":
            i = False 
        else: 
            print("ERROR: That is not an option.")

     

if __name__ == "__main__":
    main()