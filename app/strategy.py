def generate_signal(price):
    if price > 60000:
        return "BUY"
    return "HOLD"