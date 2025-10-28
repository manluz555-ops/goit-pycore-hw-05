def caching_fibonacci():
    # Створюємо порожній словник для кешування результатів
    cache = {}

    def fibonacci(n):
        # Базові випадки
        if n <= 0:
            return 0
        elif n == 1:
            return 1

        # Перевірка, чи вже є значення в кеші
        if n in cache:
            return cache[n]

        # Рекурсивне обчислення з кешуванням
        cache[n] = fibonacci(n - 1) + fibonacci(n - 2)
        return cache[n]

    # Повертаємо внутрішню функцію
    return fibonacci

# 🔮 Приклад використання:
fib = caching_fibonacci()

print(fib(10))
print(fib(15))
print(fib(30))