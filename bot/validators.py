from bot.exceptions import ValidationError

def validate_order(symbol, side, order_type, quantity, price):
    if not symbol:
        raise ValidationError("Symbol is required")

    symbol = symbol.upper()
    side = side.upper()
    order_type = order_type.upper()

    if side not in ["BUY", "SELL"]:
        raise ValidationError("Side must be BUY or SELL")

    if order_type not in ["MARKET", "LIMIT"]:
        raise ValidationError("Order type must be MARKET or LIMIT")

    if quantity <= 0:
        raise ValidationError("Quantity must be greater than 0")

    if order_type == "LIMIT":
        if price is None or price <= 0:
            raise ValidationError("Valid price required for LIMIT order")

    return symbol, side, order_type