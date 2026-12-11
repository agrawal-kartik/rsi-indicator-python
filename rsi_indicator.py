
def calculate_rsi(prices, period=14):
    if len(prices) <= period:
        raise ValueError("Not enough prices to calculate RSI")

    gains = []
    losses = []

    for i in range(1, len(prices)):
        change = prices[i] - prices[i - 1]
        gains.append(max(change, 0))
        losses.append(max(-change, 0))

    avg_gain = sum(gains[:period]) / period
    avg_loss = sum(losses[:period]) / period

    for i in range(period, len(gains)):
        avg_gain = (avg_gain * (period - 1) + gains[i]) / period
        avg_loss = (avg_loss * (period - 1) + losses[i]) / period

    if avg_loss == 0:
        return 100.0 if avg_gain > 0 else 50.0

    rs = avg_gain / avg_loss
    return round(100 - (100 / (1 + rs)), 2)


def trading_signal(rsi):
    if rsi >= 70:
        return "OVERBOUGHT"
    elif rsi <= 30:
        return "OVERSOLD"
    return "NEUTRAL"


# Sample closing prices
prices = [
    100, 102, 101, 104, 106, 105, 108, 110,
    109, 112, 114, 113, 116, 118, 117, 120
]

rsi = calculate_rsi(prices)

print("RSI:", rsi)
print("Market Condition:", trading_signal(rsi))
