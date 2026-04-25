def get_balance():
    return 1000

def execute_trade(symbol, side, size, price):
    print(f"EXECUTED {side} {symbol} size={size} price={price}")