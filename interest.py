#simple and compount interest calculator

i = int(input("Enter '1' for Simple Interest and '2' for Compound Interest: "))
if i==1:
    print("Simple Interest Calculator")

    principal = float(input("Enter the principal amount: "))
    rate = float(input("Enter the rate in %: "))
    time = float(input("Enter the time in years: "))

    SI = (principal * rate * time) / 100
    print(f"The simple interest is: {SI}")

elif i==2:
    print("Compound Interest Calculator")

    principal = float(input("Enter the principal amount: "))
    rate = float(input("Enter the rate in %: "))
    time = float(input("Enter the time in years: "))

    CI = principal * ((1 + rate/100) ** time) - principal
    print(f"The compound interest is: {CI}")


