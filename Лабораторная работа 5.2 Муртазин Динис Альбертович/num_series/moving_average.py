"""Скользящие средние: SMA, CMA, EMA, Скользящая медиана."""
import time
from collections import deque
from typing import List, Sequence


def _check_window(window: int, n: int) -> None:
    """Проверяем окно."""
    # Добавили isinstance(window, bool), чтобы True не считалось как 1
    if not isinstance(window, int) or isinstance(window, bool) or window < 1:
        raise ValueError(f"window должно быть целым >= 1 (получено: {window!r})")
    if window > n:
        raise ValueError(f"window ({window}) не может быть больше длины ряда ({n})")


def simple_moving_average(data: Sequence[float], window: int) -> List[float]:
    """SMA через бегущую сумму — O(n)."""
    if not data:
        raise ValueError("Ряд пуст")
    _check_window(window, len(data))

    running = sum(data[:window])
    result = [running / window]

    for i in range(window, len(data)):
        running += data[i] - data[i - window]
        result.append(running / window)

    return result


def centered_moving_average(data: Sequence[float], window: int) -> List[float]:
    """Центрированное MA — окно должно быть нечётным."""
    if not data:
        raise ValueError("Ряд пуст")
    if window % 2 == 0:
        raise ValueError(f"Для центрированного MA window должно быть нечётным (получено: {window})")
    _check_window(window, len(data))

    sma = simple_moving_average(data, window)
    return [sma[i] for i in range(len(sma))]


def exponential_moving_average(data: Sequence[float], alpha: float) -> List[float]:
    """EMA: EMA[0] = data[0]; EMA[i] = alpha*data[i] + (1-alpha)*EMA[i-1]."""
    if not data:
        raise ValueError("Ряд пуст")
    if not (0 < alpha <= 1):
        raise ValueError(f"alpha должно быть в (0, 1] (получено: {alpha})")

    ema = [float(data[0])]
    for i in range(1, len(data)):
        ema.append(alpha * data[i] + (1 - alpha) * ema[i - 1])
    return ema


def simple_moving_average_deque(data: Sequence[float], window: int) -> List[float]:
    """SMA с использованием deque (двусторонней очереди)."""
    _check_window(window, len(data))
    result = []
    d = deque()
    running_sum = 0.0
    for x in data:
        d.append(x)
        running_sum += x
        if len(d) > window:
            running_sum -= d.popleft()
        if len(d) == window:
            result.append(running_sum / window)
    return result


def benchmark_moving_average(data: Sequence[float], window: int, repeats: int = 1000) -> dict:
    """Замеряет среднее время выполнения SMA для реализаций на list и deque."""
    _check_window(window, len(data))
    
    t0 = time.perf_counter()
    for _ in range(repeats):
        simple_moving_average(data, window)
    t_list = (time.perf_counter() - t0) / repeats
    
    t0 = time.perf_counter()
    for _ in range(repeats):
        simple_moving_average_deque(data, window)
    t_deque = (time.perf_counter() - t0) / repeats
    
    return {"list": t_list, "deque": t_deque}


# ФУНКЦИЯ ДЛЯ ВАРИАНТА 4 

def moving_median(data: Sequence[float], window: int) -> List[float]:
    """Скользящая медиана (окно k, чётное и нечётное)."""
    if not data:
        raise ValueError("Ряд пуст")
    _check_window(window, len(data))
    
    result = []
    d = deque()
    
    for x in data:
        d.append(x)
        if len(d) > window:
            d.popleft()
        if len(d) == window:
            sorted_d = sorted(d)  # Сортируем окно для поиска медианы
            mid = window // 2
            if window % 2 == 1:   # Нечётное окно — берём центральный элемент
                result.append(float(sorted_d[mid]))
            else:                 # Чётное окно — среднее двух центральных
                result.append((sorted_d[mid - 1] + sorted_d[mid]) / 2.0)
    return result