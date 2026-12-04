import requests
from fastapi import FastAPI, HTTPException
from fastapi.templating import Jinja2Templates
from fastapi.requests import Request
import yfinance as yf
from functools import lru_cache

from forecast import NotEnoughData, make_forecast, YAHOO_EXCHANGE_CALENDARS
import pandas as pd

app = FastAPI()
templates = Jinja2Templates(directory="templates")

periods = {
    "3mo": ("3mo", 45),
    "6mo": ("6mo", 60),
    "1y": ("1y", 120),
    "2y": ("2y", 250),
}


def serialize_history(history):
    """A tisztított teljes historikus adatsort dátumokkal együtt adja vissza."""
    prices = [round(float(price), 2) for price in history.tolist()]
    history_dates = [
        pd.Timestamp(date).strftime("%Y-%m-%d")
        for date in history.index
    ]
    return prices, history_dates


@lru_cache(maxsize=32)
def get_cached_stock_data(symbol: str, days: int = 7, period: str = "6mo"):
    try:
        # Egyedi session létrehozása User-Agenttel, hogy a Yahoo ne blokkolja a kéréseket.
        session = requests.Session()
        session.headers["User-Agent"] = "Mozilla/5.0 (Windows NT 10.0; Win64; x64)"

        yf_period, window_days = periods[period]
        stock = yf.Ticker(symbol)
        hist = stock.history(period=yf_period)

        if hist.empty:
            raise HTTPException(
                status_code=404,
                detail=f"Nem található adat a következő szimbólumhoz: {symbol}",
            )

        # A Yahoo Finance indexe tartalmazza a tényleges kereskedési dátumokat.
        history = hist["Close"].dropna()
        history = history[history > 0]

        if history.empty:
            raise HTTPException(
                status_code=404,
                detail=f"Nem található érvényes záróár a következő szimbólumhoz: {symbol}",
            )

        # A teljes kiválasztott időszakot küldjük a grafikonra, nem csak az utolsó 10 pontot.
        prices, history_dates = serialize_history(history)

        # Instrumentumtípus és tőzsde meghatározása Yahoo metaadatokból.
        metadata = getattr(stock, "history_metadata", {}) or {}
        instrument_type = str(metadata.get("instrumentType", "")).upper()
        exchange_code = str(metadata.get("exchangeName", "")).upper()
        is_crypto = (
            instrument_type in {"CRYPTOCURRENCY", "CRYPTO"}
            or symbol.upper().endswith(("-USD", "-USDT", "-BTC", "-ETH"))
        )
        calendar_name = None if is_crypto else YAHOO_EXCHANGE_CALENDARS.get(exchange_code)

        try:
            result = make_forecast(
                history,
                days,
                window=window_days,
                calendar_name=calendar_name,
                is_crypto=is_crypto,
            )
        except NotEnoughData as e:
            raise HTTPException(
                status_code=422,
                detail=f"Nem sikerült előrejelzést készíteni: {e}",
            )

        points = result["points"]
        prediction = [round(p["value"], 2) for p in points]

        return {
            "symbol": symbol.upper(),
            "period": period,
            "prices": prices,
            "prediction": prediction,
            "prediction_lower": [round(p["lower"], 2) for p in points],
            "prediction_upper": [round(p["upper"], 2) for p in points],
            "prediction_dates": [p["date"] for p in points],
            "model": result["model"],
            "history_dates": history_dates,
            "prediction_labels": [p["date"] for p in points],
            "calendar_type": "24/7" if is_crypto else (calendar_name or "weekday_fallback"),
        }
    except HTTPException:
        raise
    except Exception as e:
        raise HTTPException(
            status_code=500,
            detail=f"Hiba történt az adatok lekérésekor: {str(e)}",
        )


@app.get("/")
def read_root(request: Request):
    return templates.TemplateResponse(request, "index.html")


@app.get("/api/stock/{symbol}")
def get_stock(symbol: str, days: int = 7, period: str = "6mo"):
    if days not in [7, 30]:
        raise HTTPException(
            status_code=400,
            detail="Csak 7 vagy 30 napos időtáv engedélyezett.",
        )
    if period not in periods:
        raise HTTPException(status_code=400, detail="Érvénytelen múltbeli időszak.")
    return get_cached_stock_data(symbol, days, period)
