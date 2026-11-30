from typing import Union

def calculate(num_1: float, num_2: float, operation: str) -> Union[float, str]:
    if operation == "+":
        return num_1 + num_2
    elif operation == "-":
        return num_1 - num_2
    elif operation == "*":
        return num_1 * num_2
    elif operation == "/":
        if num_2 == 0:
            return "Ошибка: деление на ноль невозможно"
        return num_1 / num_2
    else:
        return "Ошибка: недопустимая операция"

def main():
    print("Добро пожаловать в калькулятор!")
    valid_operations: tuple[str, ...] = ("+", "-", "*", "/")

    while True:
        try:
            num_1_input: str = input("Введите первое число: ").strip()
            num_1: float = float(num_1_input)

            operation: str = input("Введите операцию (+, -, *, /): ").strip()
            if operation not in valid_operations:
                print("Некорректный ввод: недопустимая операция.")
                continue

            num_2_input: str = input("Введите второе число: ").strip()
            num_2: float = float(num_2_input)


            result: Union[float, str] = calculate(num_1, num_2, operation)

            if isinstance(result, str):
                print(result)
                continue

            print(f"Результат: {result}")
            break

        except ValueError:
            print("Некорректный ввод: вводите только числа.")

if __name__ == "__main__":
    main()
