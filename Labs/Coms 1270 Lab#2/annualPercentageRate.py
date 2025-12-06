#Definition : calculates the actual yearly cost of borrowing or earnings from an investment, presented as a percentage.
#CITATION - URL: https://www.investopedia.com/terms/a/apr.asp
#CITATION - AUthor: PeopleInc.
#CITATION - Date writen/ posted: doesn't say
#CITATION - Date Accessed: 9/11/2025

interest_charges = int(input("enter intrest charge: "))
fees = int(input("Enter fee: "))
loan_amount = int(input("Enter loan amount: "))
days_in_term = int(input("Enter days in term: "))




apr = (((interest_charges + fees) / loan_amount) / days_in_term) * 100

print(f"The annual percentage rate: {apr}")