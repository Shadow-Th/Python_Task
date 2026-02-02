def calc(n):
    for char in n:
        if char.isdigit():
            continue
        elif char in ['+', '-', '*', '/','(',')',' ']:
            continue
        else:
            print("Invalid character")
            break
    else:
        try:
            result = eval(n)
            print(f"Result: {result}")
        except Exception as e:
            print(f"Error evaluating expression: {e}")

n = input("Enter the expression (or 'quit' to exit): ")
if n.lower() == 'quit':
    exit()
calc(n)               