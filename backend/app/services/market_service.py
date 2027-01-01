SUPPORTED_INSTRUMENTS = {
    "NVDA": {
        "name": "NVIDIA Corporation",
        "exchange": "NASDAQ"
    },
    "GOOGL": {
        "name": "Alphabet Inc.",
        "exchange": "NASDAQ"
    },
    "MSFT": {
        "name": "Microsoft Corporation",
        "exchange": "NASDAQ"
    },
    "TCS": {
        "name": "Tata Consultancy Services",
        "exchange": "NSE"
    }
}
def get_instrument(symbol: str):
    return SUPPORTED_INSTRUMENTS.get(symbol)
def get_supported_instruments():
    return SUPPORTED_INSTRUMENTS