#BMI calculator

name = input("Enter your Name")

age = float(input("Enter your Age"))

gender = input("Enter your gender M or F")

height = float(input("Enter your Height"))

weight = float(input("Enter your weight"))

BMI= weight / (height**2)
print("Your BMI is " ,BMI)

if BMI<=18.5:
    print("You are underweight")

elif BMI>18.5 and BMI<=24.9:
    print("You are Normal")

elif BMI>25.0 and BMI<=29.9:
    print("You are Overweight")

elif BMI>30.0 and BMI<=34.9:
    print("You are Obese")

else :
    print("You are Extremely Obese")