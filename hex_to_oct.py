import sys

HEX_TO_BIN: {} = {
    '0': '0000', '1': '0001', '2': '0010', '3': '0011',
    '4': '0100', '5': '0101', '6': '0110', '7': '0111',
    '8': '1000', '9': '1001', 'A': '1010', 'B': '1011',
    'C': '1100', 'D': '1101', 'E': '1110', 'F': '1111'
}

def hex_to_bin(hex_num: str) -> str:
    binary: str = ""
    # Retrieve binary value for character
    for char in hex_num:
        binary += HEX_TO_BIN[char]
    return binary

def bin_to_oct(bin_num: str) -> str:
    # Pad binary string to a multiple of 3
    while len(bin_num) % 3 != 0:
        bin_num = '0' + bin_num

    octal: str = ""
    # chunk binary into chunks of 3 chars and evaluate each char.
    for i in range(0, len(bin_num), 3):
        bin_chunk = bin_num[i:i+3]
        char1, char2, char3 = bin_chunk[0], bin_chunk[1], bin_chunk[2]
        value: int = int(char1) * 4 + int(char2) * 2 + int(char3) * 1
        octal += str(value)
    return octal


def hex_to_oct(hex_num: str) -> str:
    # Per instructions from 'Algorithms for numeric conversions.pdf', we can 'go through binary'.
    # Convert hex to binary
    binary: str = hex_to_bin(hex_num)
    # Print binary value
    print(f"Binary value: {binary}")
    # Convert binary to octal
    octal: str = bin_to_oct(binary)
    return octal

def validate_hex(hex_str: str) -> (bool, str):
    # remove any whitespace and capitalize every chars
    hex_str = hex_str.strip().upper()

    # If input is empty, then return False
    if not hex_str:
        return False, hex_str

    # If character is not valid, then return False
    for char in hex_str:
        if char not in HEX_TO_BIN:
            return False, hex_str

    return True, hex_str


if __name__ == "__main__":
    # Validate and 'clean' input as hex.
    valid, hex_num = validate_hex(input("Please enter a hexadecimal number: "))
    if not valid:
        print(f"{hex_num} is not a valid hexadecimal number.  Please try again")
        sys.exit(1)
    # Begin hex to oct conversion
    octal_num: str = hex_to_oct(hex_num)
    # Print octal value
    print(f"Octal value: {octal_num}")


"""
Plan:
- Request input from user
- Validate user input (should ensure that the entered string is valid hexadecimal)
- Convert hex to bin
- Convert bin to oct
- Print octal
"""