def convert_hexadecimal_to_octal(hexadecimal_str: str) -> str:
    if len(hexadecimal_str) == 0:
        raise ValueError("Hexadecimal string cannot be empty")

    hexadecimal_digits = "0123456789ABCDEF"
    decimal_val = 0

    # Step 1: Hexadecimal to Decimal
    for char in hexadecimal_str.upper():
        if char not in hexadecimal_digits:
            raise ValueError("Invalid hexadecimal character")

        decimal_val = decimal_val * 16 + hexadecimal_digits.index(char)

    # Step 2: Decimal to Octal
    octal_str = ""

    if decimal_val == 0:
        return "0"

    while decimal_val > 0:
        remainder = decimal_val % 8
        octal_str = str(remainder) + octal_str
        decimal_val = decimal_val // 8

    return octal_str


if __name__ == "__main__":
    try:
        hexadecimal_str = input("Enter a hexadecimal number: ")
        octal_val = convert_hexadecimal_to_octal(hexadecimal_str)
        print(octal_val)

    except ValueError as e:
        print(type(e).__name__)
        print(str(e))
