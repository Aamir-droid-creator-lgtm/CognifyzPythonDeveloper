"""
Task:Temperature Conversion
Create a python program that converts temperatures between Celcius and Fahrenheit. 
Prompt the user to enter a temperature value and unit of measurement, and then display the converted temperature
"""
def convert_temperature(value, unit):
    if unit.lower() == 'c':
        #Celcius to fahrenheit
        return (value * (9/5) + 32), 'fahrenheit'
    elif unit.lower() == 'f':
        #fahrenheit to celcius
        return ((value - 32) * 5/9), 'celcius'
    else:
        return None, None
    
#Taking input from user:-
try:
    temp = float(input("Enter the temperature value:"))
    unit = input("Is this in celcius or fahrenheit? (C/F):")

    converted, converted_unit = convert_temperature(temp, unit)

    if converted_unit:
        print(f"Converted temperature: {converted:.2f} {converted_unit}")
    else:
        print("Invalid unit entered. please use 'C' for celcius and 'F' for fahrenheit.")
except ValueError:
    print("Please enter a valid numeric temperature.")