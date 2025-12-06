
#Definition : Compound interest is interest that is added to the initial principal of an investment or loan, thereby increasing the balance and, in turn, increasing the amount of interest earned or paid in the next period.
#CITATION - URL: https://www.investopedia.com/terms/c/compoundinterest.asp
#CITATION - AUthor:  Jason Fernando
#CITATION - Date writen/ posted: September 10, 2025
#CITATION - Date Accessed: 9/11/2025

# principal amount, interest rate (as a percentage -
#excluding the , the number of times the interest compounds in a year, and a time in

principal = int(input("Enter the principal: "))
rate = int(input("Enter the intrest rate: "))
time = int(input("Enter time: "))
number_compounds= int(input("Enter number coumpound: "))



accrued_amount = principal * (1 + (rate/100) / number_compounds)**(number_compounds
* time)

print(f"This is the compound amount: {accrued_amount}")