import math 


principal = float(input("Enter the principal number: "))
yearlyInterestRate = float(input("Enter the yearly interest rate: "))
numberOfYears = int(input("Enter the number of years: "))

i = yearlyInterestRate/12
n = numberOfYears * 12


monthlyPaymentDue = principal * ((i*(i+1)**n)) /   ((i+1)**n - 1)
balance = principal

print(f"{'month':<6} {'monthlyPaymentDue':<20} {'interestDue' :<20} {'principalDue' :<20} {'balance':<20}")

monthly_rate = i
for month in range(1, n+1):
    interestDue = balance * monthly_rate
    principalDue = monthlyPaymentDue - interestDue 
    balance = balance - principalDue

    if balance < 0:
        balance = 0

    print(f"{month:<6} {monthlyPaymentDue:<20.2f} {interestDue :<20.2f} {principalDue :<20.2f} {balance:<20.2f}")



print()

#computedInterest = principalAmountRemaining * i 
    #principalDue = monthlyPaymentDue - Computed Interest 
    #PrincipalAmountRemainng = principalAMountRemaning - principalDue