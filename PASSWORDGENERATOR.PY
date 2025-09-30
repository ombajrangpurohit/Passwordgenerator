import random
import string
import pyperclip  # For copying password to clipboard

class PasswordGenerator:
    def __init__(self):
        self.lowercase = string.ascii_lowercase
        self.uppercase = string.ascii_uppercase
        self.numbers = string.digits
        self.symbols = string.punctuation

    def generate_password(self, length=12, use_upper=True, use_lower=True, 
                         use_numbers=True, use_symbols=True):
        # Create character pool based on selected options
        char_pool = ''
        if use_lower:
            char_pool += self.lowercase
        if use_upper:
            char_pool += self.uppercase
        if use_numbers:
            char_pool += self.numbers
        if use_symbols:
            char_pool += self.symbols

        if not char_pool:
            return "Error: No character types selected!"

        # Ensure at least one character from each selected type
        password = []
        if use_lower:
            password.append(random.choice(self.lowercase))
        if use_upper:
            password.append(random.choice(self.uppercase))
        if use_numbers:
            password.append(random.choice(self.numbers))
        if use_symbols:
            password.append(random.choice(self.symbols))

        # Fill the rest of the password
        remaining_length = length - len(password)
        password.extend(random.choice(char_pool) for _ in range(remaining_length))

        # Shuffle the password
        random.shuffle(password)
        return ''.join(password)

def main():
    generator = PasswordGenerator()
    
    print("Password Generator")
    print("-----------------")
    
    while True:
        try:
            length = int(input("Enter password length (8-50): "))
            if not 8 <= length <= 50:
                print("Please enter a length between 8 and 50")
                continue
                
            use_upper = input("Include uppercase letters? (y/n): ").lower() == 'y'
            use_lower = input("Include lowercase letters? (y/n): ").lower() == 'y'
            use_numbers = input("Include numbers? (y/n): ").lower() == 'y'
            use_symbols = input("Include symbols? (y/n): ").lower() == 'y'
            
            if not any([use_upper, use_lower, use_numbers, use_symbols]):
                print("Error: At least one character type must be selected!")
                continue
                
            password = generator.generate_password(
                length, use_upper, use_lower, use_numbers, use_symbols
            )
            
            print("\nGenerated Password:", password)
            pyperclip.copy(password)
            print("Password has been copied to clipboard!")
            
            if input("\nGenerate another password? (y/n): ").lower() != 'y':
                break
                
        except ValueError:
            print("Please enter a valid number for length")
        except Exception as e:
            print(f"An error occurred: {str(e)}")

if __name__ == "__main__":
    main()