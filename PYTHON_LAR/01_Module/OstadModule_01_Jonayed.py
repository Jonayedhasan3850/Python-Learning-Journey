#Assingment 1
#Project description: A delivery company wants to calculate a delivery partner's daily earnings.

#Part A | Collect information | 25 marks —
#@Ask for name (5), operating area (5), completed deliveries as an integer (7), and payment per delivery in BDT as a float (8).

name=input('What is your name sir?')
area=input('operating area?')
completed_deliveries=int(input('completed deliveries?'))
payment=float(input('payment per delivery'))
print(name)
print(area)
print(payment)
print(completed_deliveries)




#Part B | Calculate earnings | 30 marks — Calculate base earnings = deliveries x payment (10);
#  store a fixed allowance of 150 BDT (5); calculate total = base + allowance (10); use clear variable names (5).

Calculate_base_earnings=completed_deliveries*payment
print(Calculate_base_earnings)
store_a_fixed_allowance_of= 150 
print("calculate total",Calculate_base_earnings+store_a_fixed_allowance_of)