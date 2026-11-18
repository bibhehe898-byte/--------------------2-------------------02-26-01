"""Базовые статистические показатели."""
import math
from collections import Counter
from typing import Dict, Sequence


def _ensure_not_empty(data: Sequence[float]) -> None:
    """Ряд не должен быть пустым."""
    if not data:
        raise ValueError("Ряд пуст: расчёт статистики невозможен")


def mean(data: Sequence[float]) -> float:
    """Среднее арифметическое."""
    _ensure_not_empty(data)
    return sum(data) / len(data)


def median(data: Sequence[float]) -> float:
    """Медиана (устойчива к выбросам)."""
    _ensure_not_empty(data)
    s = sorted(data)
    k = len(s) // 2
    if len(s) % 2:          # нечётная длина
        return float(s[k])
    return (s[k - 1] + s[k]) / 2.0


def spread(data: Sequence[float]) -> float:
    """Размах: max - min."""
    _ensure_not_empty(data)
    return float(max(data) - min(data))


def summarize(data: Sequence[float]) -> Dict[str, float]:
    """Сводный отчёт."""
    _ensure_not_empty(data)
    return {
        "count": len(data),
        "mean": mean(data),
        "median": median(data),
        "spread": spread(data),
        "min": float(min(data)),
        "max": float(max(data)),
    }


# ФУНКЦИИ ДЛЯ ВАРИАНТА 4

def unique_count(data: Sequence[float]) -> int:
    """Количество уникальных значений в ряду."""
    _ensure_not_empty(data)
    return len(set(data))


def shannon_entropy(data: Sequence[float]) -> float:
    """Энтропия Шеннона по частотам (в битах).
    Формула: H = - sum(p_i * log2(p_i)), где p_i — доля i-го значения.
    """
    _ensure_not_empty(data)
    counts = Counter(data)  # Считаем частоту каждого числа
    total = len(data)
    entropy = 0.0
    for count in counts.values():
        p = count / total
        entropy -= p * math.log2(p)
    return entropy