# 🌡️ Temperature Conversion Tool

A professional, user-friendly command-line program for converting temperatures between Celsius, Fahrenheit, and Kelvin.

## ✨ Features

- **Accurate Conversions**: Precise temperature conversions with 2 decimal place accuracy
- **Input Validation**: Robust error handling for invalid inputs and edge cases
- **Clean Interface**: Professional CLI output with clear formatting
- **Continuous Mode**: Convert multiple temperatures without restarting
- **Cross-Platform**: Works on Windows, macOS, and Linux

## 🚀 Quick Start

### Prerequisites
- Python 3.6 or higher

### Installation
1. Clone or download this repository
2. Navigate to the project directory
3. Run the program:

```bash
python temperature_converter.py
```

### Usage Example
```
----------------------------
 Temperature Converter
----------------------------
Enter value: 25
Enter unit (C/F/K): C

Converted Values:
-------------------------
Fahrenheit: 77.00 °F
Kelvin: 298.15 K
-------------------------

Convert another temperature? (Y/N): N
```

## 📋 Supported Conversions

| From | To | Formula |
|------|----|---------|
| Celsius | Fahrenheit | (C × 9/5) + 32 |
| Celsius | Kelvin | C + 273.15 |
| Fahrenheit | Celsius | (F − 32) × 5/9 |
| Fahrenheit | Kelvin | (F − 32) × 5/9 + 273.15 |
| Kelvin | Celsius | K − 273.15 |
| Kelvin | Fahrenheit | (K − 273.15) × 9/5 + 32 |

## 🛡️ Error Handling

The program handles various edge cases:

- **Invalid Numeric Input**: Non-numeric values are rejected
- **Invalid Units**: Only C, F, or K are accepted (case-insensitive)
- **Negative Kelvin**: Temperatures below 0K are not allowed
- **Absolute Zero**: Validates against temperatures below absolute zero

## 🧪 Testing

Run the comprehensive test suite:

```bash
python test_temperature_converter.py
```

### Test Coverage
- ✅ All conversion formulas
- ✅ Input validation
- ✅ Edge cases (absolute zero, extreme temperatures)
- ✅ Decimal precision
- ✅ Error conditions

## 📁 Project Structure

```
temperature-converter/
├── temperature_converter.py    # Main program
├── test_temperature_converter.py  # Test suite
└── README.md                   # Documentation
```

## 🔧 Technical Details

### Architecture
The program follows a modular design with clear separation of concerns:

- `get_input()`: User input collection
- `validate_input()`: Input validation
- `convert_temperature()`: Core conversion logic
- `display_output()`: Result formatting
- `main()`: Application flow control

### Key Features
- **Fast Execution**: < 1 second response time
- **High Accuracy**: Results accurate to 2 decimal places
- **Memory Efficient**: Minimal resource usage
- **Extensible**: Easy to add new temperature scales

## 🎯 Success Criteria

✅ **Completed Features:**
- [x] Works for all 3 units correctly
- [x] Handles invalid inputs gracefully
- [x] Clean and readable output
- [x] Modular and well-structured code
- [x] Comprehensive test coverage
- [x] No crashes or bugs during testing

## 🚀 Future Enhancements

Potential features for future versions:

- 🔁 **Batch Mode**: Convert multiple temperatures at once
- 🌐 **Web Interface**: HTML/CSS/JS or React frontend
- 📱 **Mobile App**: iOS and Android versions
- 🎛️ **GUI Interface**: Desktop application with dropdown menus
- 📊 **Graph Visualization**: Visual representation of temperature scales
- 🔊 **Voice Input**: Speech-to-text temperature entry
- 🌍 **Weather API**: Integration with real-time weather data
- 📐 **Additional Scales**: Rankine, Réaumur, Newton scales

## 📊 Test Cases

| Input | Unit | Expected Output |
|-------|------|-----------------|
| 0 | C | 32°F, 273.15K |
| 32 | F | 0°C, 273.15K |
| 273.15 | K | 0°C, 32°F |
| -10 | K | Error (Kelvin cannot be negative) |
| abc | C | Error (Invalid numeric input) |

## 🤝 Contributing

1. Fork the repository
2. Create a feature branch
3. Make your changes
4. Add tests for new functionality
5. Run the test suite
6. Submit a pull request

## 📝 License

This project is open source and available under the MIT License.

## 👥 Authors

- Temperature Converter Team
- Version: 1.0.0

## 📞 Support

For issues, questions, or feature requests, please open an issue on the project repository.

---

**Made with ❤️ for temperature conversion needs**
