h=float(input("Enter your height in meter: "))
w=float(input("Enter your weight in kg: "))
BMI= w/h**2
print(BMI)
if BMI<18.4:
    print("You are underweight")
elif BMI<24.9:
    print("healthy")
elif BMI<29.9:
    print("over weight")
elif BMI<34.9:
    print("severly over weight")
elif BMI<39.9:
    print("obese")
else:
    print("severly obese")
