def annualPercentageRate_calc(interestCharges,fees,loanAmount,numberOfDays):
    apr = (((interestCharges+fees)/loanAmount)/numberOfDays)*100
    return apr




def compoundAmt(principleAmount,interestRate,time,numberCompounds):
    accured_amount = principleAmount * (1 + (interestRate/100)/ numberCompounds)**(numberCompounds * time)
    return accured_amount