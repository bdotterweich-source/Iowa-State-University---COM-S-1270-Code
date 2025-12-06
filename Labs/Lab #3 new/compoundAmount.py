
#Definition : Compound interest is interest that is added to the initial principal of an investment or loan, thereby increasing the balance and, in turn, increasing the amount of interest earned or paid in the next period.
#CITATION - URL: https://www.investopedia.com/terms/c/compoundinterest.asp
#CITATION - AUthor:  Jason Fernando
#CITATION - Date writen/ posted: September 10, 2025
#CITATION - Date Accessed: 9/11/2025



def compoundAmt(principleAmount,interestRate,time,numberCompounds):
    accured_amount = principleAmount * (1 + (interestRate/100)/ numberCompounds)**(numberCompounds * time)
    return accured_amount

def main():
    principleAmount = int(input("Please enter amount: "))
    interestRate = int(input("Enter interest rate: "))
    time = int(input("Enter time: "))
    numberCompounds = int(input("Enter number of compounds: "))
    val = compoundAmt(principleAmount,interestRate,time,numberCompounds)
    print(val)

if __name__ == "__main__":
    main()