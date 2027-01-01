import requests

from typing import Optional
from fastapi import APIRouter, Query, HTTPException

from app.services.market_data_service import (
    get_daily_closing_prices,
    MarketDataError,
    InstrumentNotFoundError,
    MarketDataRateLimitError
)

from app.services.market_service import get_supported_instruments

router = APIRouter()


@router.get("/market")
def get_market_data(
    symbol: str = Query(
        default="NVDA",
        min_length=1,
        max_length=10,
        pattern="^[A-Z]+$"
    ),
    year: Optional[int] = Query(default=None, ge=1900, le=2100)
):

    try:
        prices = get_daily_closing_prices(symbol)

        if year is not None:
            prices = [
                item for item in prices
                if item["date"].startswith(str(year))
            ]

        return {
            "symbol": symbol,
            "year": year,
            "count": len(prices),
            "data": prices
        }

    except RuntimeError as error:
        raise HTTPException(status_code=503, detail=str(error))

    except InstrumentNotFoundError as error:
        raise HTTPException(status_code=404, detail=str(error))

    except MarketDataRateLimitError as error:
        raise HTTPException(status_code=429, detail=str(error))

    except requests.RequestException:
        raise HTTPException(
            status_code=502,
            detail="Unable to communicate with the market data provider."
        )

    except MarketDataError as error:
        raise HTTPException(status_code=502, detail=str(error))


@router.get("/market/instruments")
def list_market_instruments():

    instruments = get_supported_instruments()

    return {
        "count": len(instruments),
        "instruments": instruments
    }