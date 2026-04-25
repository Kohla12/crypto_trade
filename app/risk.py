def calculate_position_size(balance, risk, entry, stop):
    risk_amount = balance * risk
    diff = abs(entry - stop)
    return risk_amount / diff if diff != 0 else 0