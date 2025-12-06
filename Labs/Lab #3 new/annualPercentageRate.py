#Definition : calculates the actual yearly cost of borrowing or earnings from an investment, presented as a percentage.
#CITATION - URL: https://www.investopedia.com/terms/a/apr.asp
#CITATION - AUthor: PeopleInc.
#CITATION - Date writen/ posted: doesn't say
#CITATION - Date Accessed: 9/11/2025



def annualPercentageRate_calc(interestCharges,fees,loanAmount,numberOfDays):
    apr = (((interestCharges+fees)/loanAmount)/numberOfDays)*100
    return apr
def main():
    interestCharges=int(input("Please input the number for interest charges: "))
    fees=int(input("Please input a number for the fees: "))
    loanAmount=int(input("Please input the loan amount: "))
    numberOfDays=int(input("Please input number of days: "))
    apr_value = annualPercentageRate_calc(interestCharges,fees,loanAmount,numberOfDays)
    print(apr_value)

if __name__=="__main__":
    main()