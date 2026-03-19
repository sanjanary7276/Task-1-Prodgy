#!/usr/bin/env python3
"""
Test Suite for Temperature Conversion Tool
Comprehensive test cases to ensure accuracy and reliability.

Author: Temperature Converter Team
Version: 1.0.0
"""

import unittest
from temperature_converter import convert_temperature, validate_input


class TestTemperatureConverter(unittest.TestCase):
    """Test cases for the temperature conversion functions."""
    
    def test_celsius_conversions(self):
        """Test Celsius to Fahrenheit and Kelvin conversions."""
        # Test case: 0°C
        results = convert_temperature(0, 'C')
        self.assertAlmostEqual(results['fahrenheit'], 32.00, places=2)
        self.assertAlmostEqual(results['kelvin'], 273.15, places=2)
        
        # Test case: 100°C
        results = convert_temperature(100, 'C')
        self.assertAlmostEqual(results['fahrenheit'], 212.00, places=2)
        self.assertAlmostEqual(results['kelvin'], 373.15, places=2)
        
        # Test case: -40°C
        results = convert_temperature(-40, 'C')
        self.assertAlmostEqual(results['fahrenheit'], -40.00, places=2)
        self.assertAlmostEqual(results['kelvin'], 233.15, places=2)
    
    def test_fahrenheit_conversions(self):
        """Test Fahrenheit to Celsius and Kelvin conversions."""
        # Test case: 32°F
        results = convert_temperature(32, 'F')
        self.assertAlmostEqual(results['celsius'], 0.00, places=2)
        self.assertAlmostEqual(results['kelvin'], 273.15, places=2)
        
        # Test case: 212°F
        results = convert_temperature(212, 'F')
        self.assertAlmostEqual(results['celsius'], 100.00, places=2)
        self.assertAlmostEqual(results['kelvin'], 373.15, places=2)
        
        # Test case: -40°F
        results = convert_temperature(-40, 'F')
        self.assertAlmostEqual(results['celsius'], -40.00, places=2)
        self.assertAlmostEqual(results['kelvin'], 233.15, places=2)
    
    def test_kelvin_conversions(self):
        """Test Kelvin to Celsius and Fahrenheit conversions."""
        # Test case: 273.15K
        results = convert_temperature(273.15, 'K')
        self.assertAlmostEqual(results['celsius'], 0.00, places=2)
        self.assertAlmostEqual(results['fahrenheit'], 32.00, places=2)
        
        # Test case: 0K
        results = convert_temperature(0, 'K')
        self.assertAlmostEqual(results['celsius'], -273.15, places=2)
        self.assertAlmostEqual(results['fahrenheit'], -459.67, places=2)
        
        # Test case: 373.15K
        results = convert_temperature(373.15, 'K')
        self.assertAlmostEqual(results['celsius'], 100.00, places=2)
        self.assertAlmostEqual(results['fahrenheit'], 212.00, places=2)
    
    def test_validate_input_valid(self):
        """Test valid input validation."""
        # Valid inputs
        self.assertTrue(validate_input(25, 'C')[0])
        self.assertTrue(validate_input(32, 'F')[0])
        self.assertTrue(validate_input(273.15, 'K')[0])
        self.assertTrue(validate_input(0, 'K')[0])
    
    def test_validate_input_invalid_kelvin(self):
        """Test invalid negative Kelvin validation."""
        is_valid, message = validate_input(-10, 'K')
        self.assertFalse(is_valid)
        self.assertEqual(message, "Invalid: Kelvin cannot be negative")
        
        is_valid, message = validate_input(-1, 'K')
        self.assertFalse(is_valid)
        self.assertEqual(message, "Invalid: Kelvin cannot be negative")
    
    def test_validate_input_absolute_zero_celsius(self):
        """Test absolute zero validation for Celsius."""
        # At absolute zero
        is_valid, message = validate_input(-273.15, 'C')
        self.assertTrue(is_valid)
        
        # Below absolute zero
        is_valid, message = validate_input(-273.16, 'C')
        self.assertFalse(is_valid)
        self.assertEqual(message, "Invalid: Temperature below absolute zero (-273.15°C)")
    
    def test_validate_input_absolute_zero_fahrenheit(self):
        """Test absolute zero validation for Fahrenheit."""
        # At absolute zero
        is_valid, message = validate_input(-459.67, 'F')
        self.assertTrue(is_valid)
        
        # Below absolute zero
        is_valid, message = validate_input(-459.68, 'F')
        self.assertFalse(is_valid)
        self.assertEqual(message, "Invalid: Temperature below absolute zero (-459.67°F)")
    
    def test_decimal_precision(self):
        """Test decimal precision in conversions."""
        # Test with decimal values
        results = convert_temperature(36.6, 'C')
        self.assertAlmostEqual(results['fahrenheit'], 97.88, places=2)
        self.assertAlmostEqual(results['kelvin'], 309.75, places=2)
        
        results = convert_temperature(98.6, 'F')
        self.assertAlmostEqual(results['celsius'], 37.00, places=2)
        self.assertAlmostEqual(results['kelvin'], 310.15, places=2)


class TestEdgeCases(unittest.TestCase):
    """Test edge cases and boundary conditions."""
    
    def test_extreme_temperatures(self):
        """Test extreme temperature values."""
        # Very hot
        results = convert_temperature(1000, 'C')
        self.assertAlmostEqual(results['fahrenheit'], 1832.00, places=2)
        self.assertAlmostEqual(results['kelvin'], 1273.15, places=2)
        
        # Very cold (but valid)
        results = convert_temperature(-200, 'C')
        self.assertAlmostEqual(results['fahrenheit'], -328.00, places=2)
        self.assertAlmostEqual(results['kelvin'], 73.15, places=2)
    
    def test_zero_values(self):
        """Test zero temperature values."""
        results = convert_temperature(0, 'C')
        self.assertEqual(results['fahrenheit'], 32.0)
        self.assertEqual(results['kelvin'], 273.15)
        
        results = convert_temperature(0, 'F')
        self.assertAlmostEqual(results['celsius'], -17.78, places=2)
        self.assertAlmostEqual(results['kelvin'], 255.37, places=2)
    
    def test_negative_values(self):
        """Test negative temperature values."""
        results = convert_temperature(-100, 'C')
        self.assertAlmostEqual(results['fahrenheit'], -148.00, places=2)
        self.assertAlmostEqual(results['kelvin'], 173.15, places=2)
        
        results = convert_temperature(-100, 'F')
        self.assertAlmostEqual(results['celsius'], -73.33, places=2)
        self.assertAlmostEqual(results['kelvin'], 199.82, places=2)


def run_manual_tests():
    """Run manual test cases from the PRD."""
    print("\n" + "="*50)
    print("MANUAL TEST CASES FROM PRD")
    print("="*50)
    
    test_cases = [
        (0, 'C'),
        (32, 'F'),
        (273.15, 'K'),
        (-10, 'K'),  # Should fail
    ]
    
    for value, unit in test_cases:
        print(f"\nTest: {value} {unit}")
        print("-" * 30)
        
        # Validate input
        is_valid, error_message = validate_input(value, unit)
        if not is_valid:
            print(f"❌ {error_message}")
            continue
        
        # Convert and display
        results = convert_temperature(value, unit)
        if 'fahrenheit' in results:
            print(f"Fahrenheit: {results['fahrenheit']:.2f} °F")
        if 'celsius' in results:
            print(f"Celsius: {results['celsius']:.2f} °C")
        if 'kelvin' in results:
            print(f"Kelvin: {results['kelvin']:.2f} K")


if __name__ == "__main__":
    print("🧪 Running Temperature Converter Test Suite")
    print("="*50)
    
    # Run unit tests
    unittest.main(argv=[''], exit=False, verbosity=2)
    
    # Run manual tests
    run_manual_tests()
