

#decide on a loan application first check age,then check monthly  income
age=int(input("Enter your age"))
monthly_income=int(input("Enter your salary"))
if age>=30:
    if monthly_income>30000:
        print("your loan has been approved")
    else:
        print("Your loan has been rejected")
else  :
    print("Your age is not appropriate for loan application")    
