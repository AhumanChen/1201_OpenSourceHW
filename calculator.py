def add(x: float, y: float) -> float:
    return x + y


def subtract(x: float, y: float) -> float:
    return x - y


def multiply(x: float, y: float) -> float:
    return x * y


def divide(x: float, y: float) -> float:

  ''' if y == 0:
       raise ValueError("Cannot divide by zero.") '''
 
    return x / y 

def main():
    operations = {
        "+": add,
        "-": subtract,
        "*": multiply,
        "/": divide,
    }

    print("Simple CLI Calculator")
    print("Operations: +, -, *, / (or type 'q' to quit)\n")

    while True:
        op = input("Choose operation (+, -, *, /) or 'q': ").strip()
        if op.lower() == "q":
            print("Goodbye!")
            break

        if op not in operations:
            print("Invalid operation. Please try again.\n")
            continue

        try:
            num1 = float(input("Enter first number: "))
            num2 = float(input("Enter second number: "))
            result = operations[op](num1, num2)
            # Format cleanly if result is a whole number
            formatted_result = int(result) if result.is_integer() else result
            print(f"Result: {num1} {op} {num2} = {formatted_result}\n")
        except ValueError as e:
            print(f"Error: {e}\n")


if __name__ == "__main__":
    main()
