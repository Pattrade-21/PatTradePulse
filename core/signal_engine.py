from datetime import datetime, timezone

def analyze_market(candles):
    """
    candles: list of dictionaries containing
    open, high, low, close
    Newest candle must be last.
    """

    if len(candles) < 30:
        return {
            "signal": "WAIT",
            "reason": "Insufficient market data",
            "confidence": 0
        }

    closes = [float(c["close"]) for c in candles]

    fast = sum(closes[-9:]) / 9
    slow = sum(closes[-21:]) / 21

    momentum = closes[-1] - closes[-4]
    previous = closes[-2]
    current = closes[-1]

    if fast > slow and momentum > 0 and current > previous:
        signal = "BUY"
        reason = "Bullish trend and momentum confirmed"

    elif fast < slow and momentum < 0 and current < previous:
        signal = "SELL"
        reason = "Bearish trend and momentum confirmed"

    else:
        signal = "WAIT"
        reason = "No clear directional confirmation"

    return {
        "signal": signal,
        "reason": reason,
        "confidence": 0,
        "timestamp": datetime.now(timezone.utc).isoformat()
    }
