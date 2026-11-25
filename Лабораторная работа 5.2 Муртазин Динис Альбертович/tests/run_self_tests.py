"""Автономный запуск проверок без pytest."""
import sys
from pathlib import Path

ROOT = Path(__file__).parent
sys.path.insert(0, str(ROOT))

from num_series import (
    mean, median, spread,
    simple_moving_average, exponential_moving_average,
    random_series, trend_series,
    simple_moving_average_deque,
)


def check(name, actual, expected):
    status = "OK  " if actual == expected else "FAIL"
    print(f"[{status}] {name}: {actual} (ожидалось {expected})")
    return actual == expected


def main() -> int:
    passed = 0
    total = 0

    total += 1; passed += check("mean([1,2,3])", mean([1, 2, 3]), 2.0)
    total += 1; passed += check("median([3,1,2])", median([3, 1, 2]), 2.0)
    total += 1; passed += check("spread([5,1,10])", spread([5, 1, 10]), 9.0)
    total += 1; passed += check("SMA([1..5], 3)", simple_moving_average([1, 2, 3, 4, 5], 3), [2.0, 3.0, 4.0])
    total += 1; passed += check("deque SMA([1..5], 3)", simple_moving_average_deque([1, 2, 3, 4, 5], 3), [2.0, 3.0, 4.0])
    total += 1; passed += check("EMA([1,1,1], 0.5)", exponential_moving_average([1, 1, 1], 0.5), [1.0, 1.0, 1.0])
    total += 1; passed += check("len(random(10))", len(random_series(10, seed=1)), 10)
    total += 1; passed += check("trend(5)", trend_series(5, start=0, step=1, noise=0), [0, 1, 2, 3, 4])

    print(f"\nИтог: {passed}/{total} пройдено")
    return 0 if passed == total else 1


if __name__ == "__main__":
    raise SystemExit(main())