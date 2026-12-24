#!/usr/bin/env python3
# -*- coding: utf-8 -*-

import math
from concurrent.futures import ThreadPoolExecutor


def count_terms(epsilon: float) -> int:
    if not math.isfinite(epsilon) or epsilon <= 0:
        raise ValueError("Точность должна быть положительным конечным числом.")

    count = max(0, math.floor(1 / epsilon))

    while count > 0 and 1 / count < epsilon:
        count -= 1

    while 1 / (count + 1) >= epsilon:
        count += 1

    return count


def sum_range(start: int, stop: int) -> float:
    return math.fsum(
        (-1.0 if number % 2 else 1.0) / number
        for number in range(start, stop)
    )


def calculate_sum(epsilon: float, workers: int = 4) -> tuple[float, int]:
    if workers < 1:
        raise ValueError("Количество потоков должно быть положительным.")

    count = count_terms(epsilon)
    if count == 0:
        return 0.0, count

    chunk_size = (count + workers - 1) // workers
    ranges = [
        (start, min(start + chunk_size, count + 1))
        for start in range(1, count + 1, chunk_size)
    ]

    with ThreadPoolExecutor(max_workers=workers) as executor:
        futures = [
            executor.submit(sum_range, start, stop) for start, stop in ranges
        ]
        result = math.fsum(future.result() for future in futures)

    return result, count


def control_value() -> float:
    return -math.log(2)