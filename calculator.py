
def add(a, b):
    return a + b

def subtract(a, b):
    return a - b

def multiply(a, b):
    return a * b

def divide(a, b):
    if b == 0:
        raise ZeroDivisionError("Division by zero is not allowed.")
    return a / b

def get_number(prompt):
    while True:
        s = input(prompt).strip()
        if s.lower() in ("q", "quit", "exit"):
            raise KeyboardInterrupt  
        try:
            return float(s)
        except ValueError:
            print("Invalid number. Please enter a numeric value (or 'q' to quit).")

def main():
    menu = """
Simple Calculator
1) Add
2) Subtract
3) Multiply
4) Divide
5) Exit
"""
    ops = {
        "1": ("Add", add),
        "2": ("Subtract", subtract),
        "3": ("Multiply", multiply),
        "4": ("Divide", divide)
    }

    while True:
        print(menu)
        choice = input("Choose an option (1-5): ").strip()
        if choice == "5" or choice.lower() in ("q", "exit"):
            print("Goodbye!")
            break

        if choice not in ops:
            print("Invalid choice. Choose 1-5.")
            continue

        name, func = ops[choice]
        try:
            a = get_number("Enter first number: ")
            b = get_number("Enter second number: ")
        except KeyboardInterrupt:
            print("\nReturning to menu.")
            continue

        try:
            result = func(a, b)
        except ZeroDivisionError as e:
            print("Error:", e)
            continue
        except Exception as e:
            print("Unexpected error:", e)
            continue

        if result == int(result):
            print(f"{name} result: {int(result)}")
        else:
            print(f"{name} result: {result}")

if __name__ == "__main__":
    main()
