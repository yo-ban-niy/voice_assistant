"""Простой CLI-калькулятор с базовыми операциями."""


def add(a: float, b: float) -> float:
    return a + b


def subtract(a: float, b: float) -> float:
    return a - b


def multiply(a: float, b: float) -> float:
    return a * b


def divide(a: float, b: float) -> float:
    if b == 0:
        raise ValueError("Деление на ноль запрещено")
    return a / b


def calculate(a: float, b: float, operation: str) -> float:
    operations = {
        "+": add,
        "-": subtract,
        "*": multiply,
        "/": divide,
    }

    if operation not in operations:
        raise ValueError(f"Неизвестная операция: {operation}")

    return operations[operation](a, b)


def main() -> None:
    print("Простой калькулятор")
    print("Доступные операции: +, -, *, /")

    try:
        a = float(input("Введите первое число: "))
        operation = input("Введите операцию: ").strip()
        b = float(input("Введите второе число: "))

        result = calculate(a, b, operation)
        print(f"Результат: {result}")
    except ValueError as error:
        print(f"Ошибка: {error}")


if __name__ == "__main__":
    main()
