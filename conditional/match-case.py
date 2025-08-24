def calculator(x, y, operator):
    match operator:
        case "+":
            return x + y
        case "-":
            return x - y
        case "*":
            return x * y
        case "/":
            return x / y
        case _:
            return "Invalid operator"
print(calculator(4, 5, "*"))