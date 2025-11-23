# pythonCalculator.py
import os


def clear_screen():
    """Clears the terminal screen."""
    os.system('cls' if os.name == 'nt' else 'clear')


def calculate(num1, operator, num2):
    """Performs calculation and returns result."""
    if operator == '+':
        return num1 + num2
    elif operator == '-':
        return num1 - num2
    elif operator == '*':
        return num1 * num2
    elif operator == '/':
        if num2 == 0:
            return "Error: Cannot divide by zero!"
        return num1 / num2
    else:
        return "Invalid operator"


def get_number(prompt):
    """Validates number input."""
    while True:
        value = input(prompt)
        try:
            return float(value)
        except ValueError:
            print("Invalid number! Please enter a numeric value.")


def main():
    while True:
        clear_screen()
        print("===== COMMAND-LINE CALCULATOR =====")
        print("Operations: +  -  *  /")
        print("Type 'clear' to reset or 'exit' to quit")
        print("------------------------------------")

        operator = input("Enter operator: ").strip()

        if operator.lower() == "exit":
            print("Exiting calculator... Goodbye!")
            break

        if operator.lower() == "clear":
            clear_screen()
            continue

        num1 = get_number("Enter first number: ")
        num2 = get_number("Enter second number: ")

        result = calculate(num1, operator, num2)
        print("------------------------------------")
        print(f"Result: {num1} {operator} {num2} = {result}")
        print("------------------------------------")

        again = input("Do you want to calculate again? (y/n): ").lower()
        if again != "y":
            print("Thank you for using the calculator!")
            break


if __name__ == "__main__":
    main()
