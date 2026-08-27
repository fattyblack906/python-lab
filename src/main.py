"""Main module for Python Lab project."""

from utils import square, is_even, celsius_to_fahrenheit, greet


def main():
    """Main program that processes user input and displays results."""
    # Get user name for greeting
    name = input("What's your name? ")
    print(greet(name))
    print()
    print("-" * 50)
    
    try:
        # Get user input
        user_input = input("Enter a number: ")
        number = float(user_input)
        
        # Convert to int if it's a whole number for is_even check
        int_number = int(number) if number == int(number) else number
        
        # Calculate results
        squared = square(number)
        even_odd = "even" if is_even(int_number) else "odd"
        fahrenheit = celsius_to_fahrenheit(number)
        
        # Display results
        print("\n" + "=" * 50)
        print(f"Number: {number}")
        print(f"Square: {squared}")
        print(f"Even or Odd: {even_odd}")
        print(f"{number}°C = {fahrenheit:.2f}°F")
        print("=" * 50)
        
    except ValueError:
        print("Error: Please enter a valid number.")
        return 1
    
    return 0


if __name__ == "__main__":
    exit(main())
