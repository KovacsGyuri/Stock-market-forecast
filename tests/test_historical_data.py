import pandas as pd

from main import serialize_history


def test_serialize_history_returns_all_rows_and_matching_dates():
    index = pd.to_datetime(
        ["2026-01-05", "2026-01-06", "2026-01-07", "2026-01-08"]
    )
    history = pd.Series([100.123, 101.456, 102.789, 103.111], index=index)

    prices, dates = serialize_history(history)

    assert prices == [100.12, 101.46, 102.79, 103.11]
    assert dates == ["2026-01-05", "2026-01-06", "2026-01-07", "2026-01-08"]
    assert len(prices) == len(dates) == len(history)


def test_serialize_history_does_not_truncate_long_history():
    index = pd.date_range("2025-01-01", periods=520, freq="B")
    history = pd.Series(range(1, 521), index=index)

    prices, dates = serialize_history(history)

    assert len(prices) == 520
    assert len(dates) == 520
    assert prices[0] == 1.0
    assert prices[-1] == 520.0
