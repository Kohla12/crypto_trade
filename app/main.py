from strategy import generate_signal
from trader import execute_trade, get_balance
from risk import calculate_position_size
from tracker import log_trade

SYMBOL = "BTC/USDT"

def run():
    price = 65000
    signal = generate_signal(price)

    balance = get_balance()

    if signal == "HOLD":
        print("No trade")
        return

    stop_loss = price * 0.98
    size = calculate_position_size(balance, 0.01, price, stop_loss)

    execute_trade(SYMBOL, signal, size, price)

    log_trade({
        "symbol": SYMBOL,
        "side": signal,
        "price": price,
        "size": size
    })

if __name__ == "__main__":
    run()