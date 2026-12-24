#!/usr/bin/env python3
# -*- coding: utf-8 -*-

# С использованием многопоточности для x = π найти сумму ряда
# S = Σ cos(nx) / n при n от 1 до бесконечности с точностью члена ряда
# по абсолютному значению ε = 10⁻⁷ и сравнить полученную сумму
# с контрольным значением функции y = −ln(2 sin(x / 2)).

from tasks.task_1.series import calculate_sum, control_value


def main() -> None:
    epsilon = 1e-7
    result, count = calculate_sum(epsilon)
    expected = control_value()

    print("Вариант 12")
    print("x = π")
    print(f"Точность члена ряда: {epsilon}")
    print(f"Количество просуммированных членов: {count}")
    print(f"Сумма ряда: {result:.10f}")
    print(f"Контрольное значение: {expected:.10f}")
    print(f"Абсолютная разность: {abs(result - expected):.10f}")


if __name__ == "__main__":
    main()