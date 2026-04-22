import logging
from bot.exceptions import OrderExecutionError

def place_order(client, symbol, side, order_type, quantity, price=None):
    try:
        logging.info(f"REQUEST | {symbol} | {side} | {order_type} | qty={quantity} | price={price}")

        if order_type == "MARKET":
            order = client.futures_create_order(
                symbol=symbol,
                side=side,
                type="MARKET",
                quantity=quantity
            )

        elif order_type == "LIMIT":
            order = client.futures_create_order(
                symbol=symbol,
                side=side,
                type="LIMIT",
                quantity=quantity,
                price=price,
                timeInForce="GTC"
            )

        logging.info(f"RESPONSE | orderId={order.get('orderId')} | status={order.get('status')}")

        return order

    except Exception as e:
        logging.error(f"ERROR | {str(e)}")
        raise OrderExecutionError(str(e))