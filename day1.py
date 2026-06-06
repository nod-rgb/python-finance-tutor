print("Hello, finance world.")

principal = float(input("Enter Loan principal: "))
interest_rate = float(input("Enter Interest rate (as a decimal): "))
loan_term = float(input("Enter Loan term in years: "))
is_approved = True
borrower_name = input("Enter borrower name: ")

simple_interest = principal * interest_rate * loan_term

print(f"Borrower: {borrower_name}")
print(f"Principal: ${principal:,.2f}")
print(f"Interest Rate: {interest_rate * 100}%")
print(f"Loan Term: {loan_term} years")
print(f"Simple Interest Owed: ${simple_interest:,.2f}")