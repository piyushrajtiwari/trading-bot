import click
from bot.client import BinanceClient
from bot.orders import place_order
from bot.validators import validate_order
from bot.logging_config import setup_logger
from bot.exceptions import ValidationError, OrderExecutionError

setup_logger()

@click.command()
@click.option("--symbol", required=True, help="e.g., BTCUSDT")
@click.option("--side", required=True, help="BUY or SELL")
@click.option("--type", "order_type", required=True, help="MARKET or LIMIT")
@click.option("--quantity", required=True, type=float)
@click.option("--price", required=False, type=float)

def main(symbol, side, order_type, quantity, price):
    try:
        symbol, side, order_type = validate_order(symbol, side, order_type, quantity, price)

        client = BinanceClient().get_client()

        print("\n📌 Order Summary")
        print(f"Symbol   : {symbol}")
        print(f"Side     : {side}")
        print(f"Type     : {order_type}")
        print(f"Quantity : {quantity}")
        print(f"Price    : {price}")

        order = place_order(client, symbol, side, order_type, quantity, price)

        print("\n✅ Order Placed Successfully")
        print(f"Order ID     : {order.get('orderId')}")
        print(f"Status       : {order.get('status')}")
        print(f"Executed Qty : {order.get('executedQty')}")
        print(f"Avg Price    : {order.get('avgPrice')}")

    except ValidationError as ve:
        print(f"\n❌ Validation Error: {ve}")

    except OrderExecutionError as oe:
        print(f"\n❌ Order Failed: {oe}")

    except Exception as e:
        print(f"\n❌ Unexpected Error: {e}")

if __name__ == "_main_":
    main()