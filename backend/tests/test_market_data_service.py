from unittest.mock import patch, Mock

import requests

from app.services.market_data_service import (
    get_daily_closing_prices,
    InstrumentNotFoundError,
    MarketDataRateLimitError,
    MarketDataError
)


@patch("app.services.market_data_service.API_KEY", "test-key")
@patch("app.services.market_data_service.requests.get")
def test_daily_closing_prices(mock_get):

    mock_get.return_value.json.return_value = {
        "Time Series (Daily)": {
            "2026-12-30": {
                "4. close": "192.75"
            },
            "2026-12-29": {
                "4. close": "190.50"
            }
        }
    }

    prices = get_daily_closing_prices("NVDA")

    assert len(prices) == 2

    assert prices[0] == {
        "date": "2026-12-29",
        "close": 190.50
    }

    assert prices[1] == {
        "date": "2026-12-30",
        "close": 192.75
    }

    mock_get.assert_called_once()


@patch("app.services.market_data_service.API_KEY", "test-key")
@patch("app.services.market_data_service.requests.get")
def test_invalid_instrument(mock_get):

    mock_get.return_value.json.return_value = {
        "Error Message": "Invalid symbol."
    }

    try:
        get_daily_closing_prices("XYZABC")
        assert False, "Expected InstrumentNotFoundError"
    except InstrumentNotFoundError:
        pass


@patch("app.services.market_data_service.API_KEY", "test-key")
@patch("app.services.market_data_service.requests.get")
def test_rate_limit_response(mock_get):

    mock_get.return_value.json.return_value = {
        "Note": "API request limit reached."
    }

    try:
        get_daily_closing_prices("NVDA")
        assert False, "Expected MarketDataRateLimitError"
    except MarketDataRateLimitError:
        pass


@patch("app.services.market_data_service.API_KEY", "test-key")
@patch("app.services.market_data_service.requests.get")
def test_missing_time_series(mock_get):

    mock_get.return_value.json.return_value = {
        "Meta Data": {}
    }

    try:
        get_daily_closing_prices("NVDA")
        assert False, "Expected MarketDataError"
    except MarketDataError as error:
        assert "Daily time-series data was missing." in str(error)


@patch("app.services.market_data_service.API_KEY", "test-key")
@patch("app.services.market_data_service.requests.get")
def test_invalid_response_format(mock_get):

    mock_get.return_value.json.return_value = {
        "Time Series (Daily)": {
            "2026-12-30": {}
        }
    }

    try:
        get_daily_closing_prices("NVDA")
        assert False, "Expected MarketDataError"
    except MarketDataError as error:
        assert "invalid data format" in str(error)


@patch("app.services.market_data_service.API_KEY", "test-key")
@patch("app.services.market_data_service.requests.get")
def test_provider_timeout(mock_get):

    mock_get.side_effect = requests.Timeout(
        "Provider request timed out."
    )

    try:
        get_daily_closing_prices("NVDA")
        assert False, "Expected requests.Timeout"
    except requests.Timeout:
        pass


@patch("app.services.market_data_service.API_KEY", None)
def test_missing_api_key():

    try:
        get_daily_closing_prices("NVDA")
        assert False, "Expected RuntimeError"
    except RuntimeError as error:
        assert "API key is missing" in str(error)
