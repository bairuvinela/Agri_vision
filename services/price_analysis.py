
def get_price(record, field):

    value = record.get(field)

    try:
        return float(value)
    except (ValueError, TypeError):
        return None


def process_prices(records):

    min_prices = []
    max_prices = []
    modal_prices = []

    for record in records:

        minimum = get_price(record, "min_price")
        maximum = get_price(record, "max_price")
        modal = get_price(record, "modal_price")

        if minimum is not None:
            min_prices.append(minimum)

        if maximum is not None:
            max_prices.append(maximum)

        if modal is not None:
            modal_prices.append(modal)

    return {
        "min": min(min_prices) if min_prices else 0,
        "max": max(max_prices) if max_prices else 0,
        "modal": (
            sum(modal_prices) / len(modal_prices)
            if modal_prices else 0
        )
    }


def calculate_trend(records):

    valid_prices = []

    for record in records:

        price = get_price(record, "modal_price")

        if price is not None:
            valid_prices.append(price)

    if len(valid_prices) < 2:
        return "SAME"

    latest = valid_prices[0]
    previous = valid_prices[1]

    if latest > previous:
        return "UP"

    elif latest < previous:
        return "DOWN"

    return "SAME"
