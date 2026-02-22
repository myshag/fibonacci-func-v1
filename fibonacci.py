def fibonacci(n):
    """Возвращает список чисел Фибоначчи от 0 до n"""
    if n <= 0:
        return []
    elif n == 1:
        return [0]
    
    fib = [0, 1]
    for i in range(2, n):
        fib.append(fib[i-1] + fib[i-2])
    return fib

# Пример использования
if __name__ == "__main__":
    result = fibonacci(10)
    print("Числа Фибоначчи:", result)
    # Вывод: [0, 1, 1, 2, 3, 5, 8, 13, 21, 34]
