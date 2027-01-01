import requests

from unittest.mock import patch
from fastapi.testclient import TestClient

from app.main import app

from app.services.market_data_service import (
    InstrumentNotFoundError,
    MarketDataRateLimitError
)


client = TestClient(app)


@patch("app.api.market.get_daily_closing_prices")
def test_get_market_data(mock_get_prices):

    mock_get_prices.return_value = [
        {
            "date": "2026-12-29",
            "close": 190.50
        },
        {
            "date": "2026-12-30",
            "close": 192.75
        }
    ]

    response = client.get("/market?symbol=NVDA")

    assert response.status_code == 200

    data = response.json()

    assert data["symbol"] == "NVDA"
    assert data["count"] == 2
    assert len(data["data"]) == 2
    assert data["data"][0]["date"] == "2026-12-29"
    assert data["data"][0]["close"] == 190.50
    assert data["data"][1]["close"] == 192.75


def test_invalid_symbol_format():

    response = client.get("/market?symbol=nvda")

    assert response.status_code == 422


@patch("app.api.market.get_daily_closing_prices")
def test_unknown_instrument(mock_get_prices):

    mock_get_prices.side_effect = InstrumentNotFoundError(
        "Instrument not found."
    )

    response = client.get("/market?symbol=XYZABC")

    assert response.status_code == 404
    assert response.json()["detail"] == "Instrument not found."


@patch("app.api.market.get_daily_closing_prices")
def test_provider_rate_limit(mock_get_prices):

    mock_get_prices.side_effect = MarketDataRateLimitError(
        "Alpha Vantage request limit reached."
    )

    response = client.get("/market?symbol=NVDA")

    assert response.status_code == 429
    assert response.json()["detail"] == (
        "Alpha Vantage request limit reached."
    )


@patch("app.api.market.get_daily_closing_prices")
def test_missing_api_key(mock_get_prices):

    mock_get_prices.side_effect = RuntimeError(
        "Alpha Vantage API key is missing."
    )

    response = client.get("/market?symbol=NVDA")

    assert response.status_code == 503
    assert response.json()["detail"] == (
        "Alpha Vantage API key is missing."
    )


@patch("app.api.market.get_daily_closing_prices")
def test_provider_connection_failure(mock_get_prices):

    mock_get_prices.side_effect = requests.Timeout(
        "Provider request timed out."
    )

    response = client.get("/market?symbol=NVDA")

    assert response.status_code == 502
    assert response.json()["detail"] == (
        "Unable to communicate with the market data provider."
    )