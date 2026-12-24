#!/usr/bin/env python3
# -*- coding: utf-8 -*-

import math

import pytest

from tasks.task_1.series import (
    calculate_sum,
    control_value,
    count_terms,
    sum_range,
)


def test_count_terms() -> None:
    assert count_terms(0.1) == 10


def test_count_terms_without_included_terms() -> None:
    assert count_terms(2.0) == 0


@pytest.mark.parametrize("epsilon", [0.0, -0.1, math.inf, math.nan])
def test_invalid_epsilon(epsilon: float) -> None:
    with pytest.raises(ValueError):
        count_terms(epsilon)


def test_sum_range() -> None:
    assert sum_range(1, 4) == pytest.approx(-1 + 1 / 2 - 1 / 3)


def test_calculate_sum() -> None:
    result, count = calculate_sum(0.1, workers=3)

    assert count == 10
    assert result == pytest.approx(sum_range(1, 11))


def test_invalid_workers() -> None:
    with pytest.raises(ValueError):
        calculate_sum(0.1, workers=0)


def test_control_value() -> None:
    assert control_value() == pytest.approx(-math.log(2))