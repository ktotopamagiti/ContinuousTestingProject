
def add(a, b):
    """Возвращает сумму двух чисел."""
    return a + b


def subtract(a, b):
    """Возвращает разность двух чисел."""
    return a - b


def multiply(a, b):
    """Возвращает произведение двух чисел."""
    return a * b


def divide(a, b):
    """Возвращает результат деления."""
    if b == 0:
        raise ValueError("Деление на ноль невозможно")
    return a / b


def is_even(number):
    """Проверяет, является ли число четным."""
    return number % 2 == 0


def calculate_average(numbers):
    """Вычисляет среднее арифметическое списка."""
    if not numbers:
        raise ValueError("Список не должен быть пустым")
    return sum(numbers) / len(numbers)


if __name__ == "__main__":
    print("Continuous Testing Project")
    print("Сложение:", add(10, 5))
    print("Вычитание:", subtract(10, 5))
    print("Умножение:", multiply(10, 5))
    print("Деление:", divide(10, 5))
    print("Проверка четности:", is_even(10))
    print("Среднее значение:", calculate_average([10, 20, 30]))
