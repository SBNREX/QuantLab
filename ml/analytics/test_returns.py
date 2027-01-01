from ml.analytics.returns import calculate_daily_returns

prices = [100.0, 110.0, 105.0, 115.0]

result = calculate_daily_returns(prices)

print(result)