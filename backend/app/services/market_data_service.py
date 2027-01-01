import os
import requests

from dotenv import load_dotenv

load_dotenv()

API_KEY = os.getenv("ALPHA_VANTAGE_API_KEY")
BASE_URL = "https://www.alphavantage.co/query"


class MarketDataError(Exception):
    pass


class InstrumentNotFoundError(MarketDataError):
    pass


class MarketDataRateLimitError(MarketDataError):
    pass


def get_daily_closing_prices(symbol: str):

    if not API_KEY:
        raise RuntimeError("Alpha Vantage API key is missing.")

    params = {
        "function": "TIME_SERIES_DAILY",
        "symbol": symbol,
        "outputsize": "compact",
        "apikey": API_KEY
    }

    response = requests.get(
        BASE_URL,
        params=params,
        timeout=20
    )

    response.raise_for_status()

    data = response.json()

    if "Error Message" in data:
        raise InstrumentNotFoundError(
            f"Provider could not find instrument: {symbol}"
        )

    if "Note" in data:
        raise MarketDataRateLimitError(
            "Alpha Vantage request limit reached."
        )

    if "Information" in data:
        raise MarketDataError(data["Information"])

    time_series = data.get("Time Series (Daily)")

    if not isinstance(time_series, dict) or not time_series:
        raise MarketDataError("Daily time-series data was missing.")

    prices = []

    try:
        for date, values in sorted(time_series.items()):
            prices.append({
                "date": date,
                "close": float(values["4. close"])
            })
    except (KeyError, TypeError, ValueError):
        raise MarketDataError("The provider returned an invalid data format.")

    return prices