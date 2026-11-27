"""Minimal disposable calculator module for DEMO-VALUE-LOOP-001."""


def add(a: int, b: int) -> int:
    return a + b


def clamp(value: float, low: float, high: float) -> float:
    if low > high:
        raise ValueError("low must be <= high")
    return max(low, min(high, value))


def safe_divide(a: float, b: float) -> float:
    if b == 0:
        raise ZeroDivisionError("division by zero")
    return a / b
