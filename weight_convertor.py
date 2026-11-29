

weight = float(input("Enter your weight: "))
units = input("Enter the units (kg or lbs): ")

if units == "kg":
    weight = weight * 2.205
    units = "lbs"
    print(f"Your weight is {weight:.1f} {units}.")
elif units == "lbs":
    weight = weight / 2.205
    units = "kg"
    print(f"Your weight is {weight:.1f} {units}.")
else:
    print(f"{units} is not a valid unit. Please use (kg or lbs).")
