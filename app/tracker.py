import json

def log_trade(data):
    try:
        with open("trades.json", "r") as f:
            trades = json.load(f)
    except:
        trades = []

    trades.append(data)

    with open("trades.json", "w") as f:
        json.dump(trades, f)