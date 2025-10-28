import re
from typing import Callable, Generator

def generator_numbers(text: str) -> Generator[float, None, None]:
    """
    Генерує дійсні числа з тексту, які чітко відокремлені пробілами.
    """
    # Регулярний вираз для пошуку дійсних чисел з пробілами з обох боків
    pattern = r'\s\d+\.\d+\s'
    matches = re.findall(pattern, text)
    for match in matches:
        yield float(match.strip())  # Видаляємо пробіли і перетворюємо на число

def sum_profit(text: str, func: Callable[[str], Generator[float, None, None]]) -> float:
    """
    Підсумовує всі числа, які повертає генератор.
    """
    return sum(func(text))
#приклад використання
text = (
    "Загальний дохід працівника складається з декількох частин: "
    "1000.01 як основний дохід, доповнений додатковими надходженнями "
    "27.45 і 324.00 доларів."
)

total_income = sum_profit(text, generator_numbers)
print(f"Загальний дохід: {total_income}")