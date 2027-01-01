from backend.app.services.market_data_service import get_daily_closing_prices
from ml.analytics.returns import calculate_daily_returns


market_data = get_daily_closing_prices("NVDA")


closing_prices = [
    item["close"] for item in market_data
]


daily_returns = calculate_daily_returns(closing_prices)


print("Symbol: NVDA")
print("Historical observations:", len(market_data))
print("Daily returns calculated:", len(daily_returns))

print("\nLatest market observations:")
for item in market_data[-5:]:
    print(item)

print("\nLatest daily returns:")
for daily_return in daily_returns[-5:]:
    print(f"{daily_return:.4f}%")