def calculate_daily_returns(prices):
    returns = []

    for i in range(1, len(prices)):
        previous_price = prices[i - 1]
        current_price = prices[i]

        daily_return = (
            (current_price - previous_price) / previous_price
        ) * 100

        returns.append(daily_return)

    return returns