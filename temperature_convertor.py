

unit = input("Enter the unit you want to convert from Celcius (C) to Fahrenheit(F) (Choose C or F): ")
temperature = float(input("Enter the temperature: "))

if unit == "C":
    converted_temperature = round((9 * temperature) / 5 + 32, 1)
    print(f"{temperature}°C is equal to {converted_temperature}°F.")
elif unit == "F":
    converted_temperature = round((temperature - 32) * 5 / 9, 1)
    print(f"{temperature}°F is equal to {converted_temperature}°C.")
else:
    print(f"{unit} is not a valid input. Please use (C or F).")