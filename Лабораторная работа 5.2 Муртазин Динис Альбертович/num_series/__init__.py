"""Пакет алгоритмической обработки числовых рядов."""

from .generator import random_series, sine_series, trend_series, gauss_int_series
from .stats import mean, median, spread, summarize, unique_count, shannon_entropy
from .moving_average import (
    simple_moving_average,
    simple_moving_average_deque,
    centered_moving_average,
    exponential_moving_average,
    benchmark_moving_average,
    moving_median,
)
from .deque_average import (
    simple_moving_average_deque as deque_sma,
    centered_moving_average_deque,
    exponential_moving_average_deque,
)
from .io_json import save_series_json, load_series_json
from .io_file import load_series_txt, load_series_csv, load_series_auto

__all__ = [
    "random_series", "sine_series", "trend_series", "gauss_int_series",
    "mean", "median", "spread", "summarize", "unique_count", "shannon_entropy",
    "simple_moving_average", "simple_moving_average_deque", 
    "centered_moving_average", "exponential_moving_average",
    "benchmark_moving_average", "moving_median",
    "deque_sma", "centered_moving_average_deque", "exponential_moving_average_deque",
    "save_series_json", "load_series_json",
    "load_series_txt", "load_series_csv", "load_series_auto",
]

__version__ = "1.3.0"