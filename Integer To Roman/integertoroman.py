class IntegerToRoman:
    def __init__(self):
        self.roman_map = [
            (1000, "M"), (900, "CM"), (500, "D"), (400, "CD"),
            (100, "C"), (90, "XC"), (50, "L"), (40, "XL"),
            (10, "X"), (9, "IX"), (5, "V"), (4, "IV"),
            (1, "I")
        ]
    def convert(self, num: int) -> str:
        if not 1 <= num <= 3999:
            raise ValueError("Number must be between 1 and 3999")
        result = []
        for value, roman_symbol in self.roman_map:
            while num >= value:
                result.append(roman_symbol)
                num -= value
        return "".join(result)
converter = IntegerToRoman()
try:
    num1 = 1994
    roman1 = converter.convert(num1)
    print(f"The integer {num1} is converted to Roman numeral: {roman1}")
    num2 = 58
    roman2 = converter.convert(num2)
    print(f"The integer {num2} is converted to Roman numeral: {roman2}")
    num3 = 3
    roman3 = converter.convert(num3)
    print(f"The integer {num3} is converted to Roman numeral: {roman3}")
except ValueError as e:
    print(f"Error: {e}")