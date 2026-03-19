#!/usr/bin/env python3
"""
Temperature Conversion Tool
A professional, user-friendly program for converting temperatures between Celsius, Fahrenheit, and Kelvin.

Author: Temperature Converter Team
Version: 1.0.0
"""

def get_input():
    """
    Get user input for temperature value and unit.
    
    Returns:
        tuple: (value, unit) where value is a float and unit is a string
    """
    print("\n----------------------------")
    print(" Temperature Converter")
    print("----------------------------")
    
    while True:
        try:
            value_input = input("Enter value: ").strip()
            value = float(value_input)
            break
        except ValueError:
            print("❌ Error: Please enter a valid numeric value")
        except EOFError:
            print("\n👋 Goodbye!")
            exit(0)
    
    while True:
        try:
            unit_input = input("Enter unit (C/F/K): ").strip().upper()
            if unit_input in ['C', 'F', 'K']:
                unit = unit_input
                break
            else:
                print("❌ Error: Please enter a valid unit (C, F, or K)")
        except EOFError:
            print("\n👋 Goodbye!")
            exit(0)
    
    return value, unit


def validate_input(value, unit):
    """
    Validate the input parameters.
    
    Args:
        value (float): Temperature value
        unit (str): Temperature unit (C, F, K)
    
    Returns:
        tuple: (is_valid, error_message)
    """
    if unit == 'K' and value < 0:
        return False, "Invalid: Kelvin cannot be negative"
    
    # Additional validation for extreme temperatures
    if unit == 'C' and value < -273.15:
        return False, "Invalid: Temperature below absolute zero (-273.15°C)"
    
    if unit == 'F' and value < -459.67:
        return False, "Invalid: Temperature below absolute zero (-459.67°F)"
    
    return True, ""


def convert_temperature(value, unit):
    """
    Convert temperature to the other two units.
    
    Args:
        value (float): Temperature value
        unit (str): Current unit (C, F, K)
    
    Returns:
        dict: Dictionary containing converted values
    """
    results = {}
    
    if unit == 'C':
        # Celsius to Fahrenheit: (C × 9/5) + 32
        fahrenheit = (value * 9/5) + 32
        # Celsius to Kelvin: C + 273.15
        kelvin = value + 273.15
        results['fahrenheit'] = fahrenheit
        results['kelvin'] = kelvin
        results['original_celsius'] = value
    
    elif unit == 'F':
        # Fahrenheit to Celsius: (F − 32) × 5/9
        celsius = (value - 32) * 5/9
        # Fahrenheit to Kelvin: (F − 32) × 5/9 + 273.15
        kelvin = (value - 32) * 5/9 + 273.15
        results['celsius'] = celsius
        results['kelvin'] = kelvin
        results['original_fahrenheit'] = value
    
    elif unit == 'K':
        # Kelvin to Celsius: K − 273.15
        celsius = value - 273.15
        # Kelvin to Fahrenheit: (K − 273.15) × 9/5 + 32
        fahrenheit = (value - 273.15) * 9/5 + 32
        results['celsius'] = celsius
        results['fahrenheit'] = fahrenheit
        results['original_kelvin'] = value
    
    return results


def display_output(results, original_value, original_unit):
    """
    Display the conversion results in a clean, formatted way.
    
    Args:
        results (dict): Dictionary containing converted values
        original_value (float): Original temperature value
        original_unit (str): Original temperature unit
    """
    print(f"\nConverted Values:")
    print("-" * 25)
    
    if 'fahrenheit' in results:
        print(f"Fahrenheit: {results['fahrenheit']:.2f} °F")
    if 'celsius' in results:
        print(f"Celsius: {results['celsius']:.2f} °C")
    if 'kelvin' in results:
        print(f"Kelvin: {results['kelvin']:.2f} K")
    
    print("-" * 25)


def main():
    """
    Main function to run the temperature conversion program.
    """
    print("🌡️  Welcome to the Temperature Conversion Tool!")
    print("Convert temperatures between Celsius, Fahrenheit, and Kelvin.\n")
    
    while True:
        try:
            # Get user input
            value, unit = get_input()
            
            # Validate input
            is_valid, error_message = validate_input(value, unit)
            if not is_valid:
                print(f"❌ {error_message}")
                continue
            
            # Convert temperature
            results = convert_temperature(value, unit)
            
            # Display results
            display_output(results, value, unit)
            
            # Ask if user wants to continue
            while True:
                try:
                    choice = input("\nConvert another temperature? (Y/N): ").strip().upper()
                    if choice in ['Y', 'N']:
                        break
                    else:
                        print("❌ Please enter Y or N")
                except EOFError:
                    print("\n👋 Goodbye!")
                    exit(0)
            
            if choice == 'N':
                print("\n👋 Thank you for using the Temperature Converter!")
                break
                
        except KeyboardInterrupt:
            print("\n\n👋 Goodbye!")
            break
        except EOFError:
            print("\n👋 Goodbye!")
            break
        except Exception as e:
            print(f"❌ An unexpected error occurred: {e}")
            print("Please try again.")


if __name__ == "__main__":
    main()
