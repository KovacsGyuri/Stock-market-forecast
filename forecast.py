"""Egyszerű árfolyam-előrejelző modell (TR_04).

Módszer:
- az utolsó WINDOW kereskedési nap záróárának logaritmusára egyenest illesztünk
  (lineáris trend), ennek meredeksége a napi átlagos változás;
- a becslés az utolsó valós záróárból indul, és ezzel a napi trenddel halad tovább;
- a 95%-os sáv a napi loghozamok szórásából jön: ±1,96 · szórás · √k
  (k = hány kereskedési nappal vagyunk az utolsó valós adat után).

Ez szándékosan egyszerű, magyarázható modell egyetemi projekthez,
nem befektetési tanács.
"""

from __future__ import annotations

import numpy as np
import pandas as pd

try:
    import exchange_calendars as xcals
except ImportError:  # A fallback is kept for lightweight/test environments.
    xcals = None

WINDOW = 60       # ennyi utolsó kereskedési napból számolunk trendet
MIN_POINTS = 30   # ennél kevesebb adatból nem készítünk becslést
Z_95 = 1.96       # 95%-os sávhoz tartozó szorzó


class NotEnoughData(ValueError):
    """Túl kevés érvényes adatpont az előrejelzéshez."""


# Yahoo Finance exchange codes -> exchange_calendars calendar names.
# Unsupported exchanges use the weekday fallback; supported calendars also
# account for exchange holidays and special closures.
YAHOO_EXCHANGE_CALENDARS = {
    "NMS": "XNAS", "NGM": "XNAS", "NCM": "XNAS", "NAS": "XNAS",
    "NYQ": "XNYS", "ASE": "XNYS", "PCX": "XNYS",
    "BUD": "XBUD", "LSE": "XLON", "LON": "XLON",
    "GER": "XFRA", "FRA": "XFRA", "PAR": "XPAR",
    "HKG": "XHKG", "TOR": "XTSE", "VAN": "XTSX",
    "JPX": "XTKS", "SHH": "XSHG",
    "NASDAQ": "XNAS", "NYSE": "XNYS", "BUDAPEST": "XBUD",
}


def _future_trading_dates(last_date: pd.Timestamp, horizon: int, calendar_name: str | None,
                          is_crypto: bool) -> pd.DatetimeIndex:
    """Return forecast dates using 24/7 crypto or the instrument's exchange calendar."""
    start = last_date.normalize() + pd.Timedelta(days=1)
    if is_crypto:
        return pd.date_range(start=start, periods=horizon, freq="D")

    if calendar_name and xcals is not None:
        try:
            calendar = xcals.get_calendar(calendar_name)
            # Include enough calendar days to cover weekends and exchange holidays.
            end = start + pd.Timedelta(days=max(horizon * 3, 14))
            sessions = calendar.sessions_in_range(start, end)
            sessions = sessions[sessions >= start]
            if len(sessions) >= horizon:
                return sessions[:horizon].tz_localize(None)
        except Exception:
            # Unknown/unavailable exchange calendar: retain weekday behavior.
            pass

    return pd.bdate_range(start=start, periods=horizon)


def make_forecast(closes: pd.Series, horizon: int, window: int = WINDOW,
                  calendar_name: str | None = None, is_crypto: bool = False) -> dict:
    """Előrejelzés `horizon` kereskedési napra.

    `closes`: dátum szerint rendezett záróárak (index: dátum).
    Visszaad: {"points": [{date, value, lower, upper}, ...], "model": {...}}
    """
    s = closes.dropna()
    s = s[s > 0]
    if len(s) < MIN_POINTS:
        raise NotEnoughData(
            f"Legalább {MIN_POINTS} kereskedési nap adata kell, most csak {len(s)} van."
        )

    recent = s.iloc[-window:]
    log_prices = np.log(recent.to_numpy(dtype=float))
    x = np.arange(len(log_prices))
    slope, _intercept = np.polyfit(x, log_prices, 1)

    log_returns = np.diff(log_prices)
    sigma = float(np.std(log_returns, ddof=1))

    last_price = float(s.iloc[-1])
    last_date = pd.Timestamp(s.index[-1]).normalize()
    future_dates = _future_trading_dates(last_date, horizon, calendar_name, is_crypto)

    points = []
    for k, day in enumerate(future_dates, start=1):
        center = last_price * np.exp(slope * k)
        spread = Z_95 * sigma * np.sqrt(k)
        points.append(
            {
                "date": day.strftime("%Y-%m-%d"),
                "value": round(float(center), 4),
                "lower": round(float(center * np.exp(-spread)), 4),
                "upper": round(float(center * np.exp(spread)), 4),
            }
        )

    return {
        "points": points,
        "model": {
            "name": "Lineáris trend (log ár) + 95%-os sáv",
            "window_days": int(len(recent)),
            "daily_trend_pct": round(float(np.expm1(slope) * 100), 4),
            "daily_volatility_pct": round(sigma * 100, 4),
        },
    }
