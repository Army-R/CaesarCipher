# Caesar Cipher

while True:
    print("\nWrite 'quit' to exit the program.")
    text = input("\nEnter your message: ")
    
    if text.lower() == 'quit': # Exit condition
        break
    
    try:
        shift_value = int(input("\nEnter shift value 1-25: "))
    
        if not (1 <= shift_value <= 25):
            print("\nShift value must be a number between 1 and 25.")
            continue
    
    except ValueError:
        print("\nInvalid input. Please enter a number between 1 and 25.")
        continue

    cipher = '' # Initialize empty cipher string

    for char in text:
        if not char.isalpha():
            cipher += char # Add non-alphabetic characters unchanged
            continue
        
        code = ord(char) + shift_value # Look for the ASCII code and add shift value

        if char.islower():
            if code > ord("z"):
                code -= 26
        else:
            if code > ord("Z"):
                code -= 26

        cipher += chr(code) # Convert back to character and add to cipher string

    print(f"\nYour cipher message is: {cipher}")