# Shipping Calculator
# Calculates shipping costs and estimated delivery time based on weight, distance, and shipping type.

SHIPPING_RATES = {
    "standard": 0.05,   # $ per km per kg
    "express":  0.10,
    "overnight": 0.20,
}

DELIVERY_DAYS = {
    "standard": 7,
    "express":  3,
    "overnight": 1,
}

BASE_FEE = 5.00  # flat base fee in dollars


def calculate_shipping_cost(weight_kg, distance_km, shipping_type="standard"):
    """
    Calculate the shipping cost for a package.

    Args:
        weight_kg (float): Weight of the package in kilograms.
        distance_km (float): Shipping distance in kilometers.
        shipping_type (str): One of 'standard', 'express', or 'overnight'.

    Returns:
        float: Total shipping cost in dollars.
    """
    if weight_kg <= 0:
        raise ValueError("Weight must be greater than zero.")
    if distance_km <= 0:
        raise ValueError("Distance must be greater than zero.")
    if shipping_type not in SHIPPING_RATES:
        raise ValueError(f"Invalid shipping type '{shipping_type}'. Choose from: {list(SHIPPING_RATES.keys())}")

    rate = SHIPPING_RATES[shipping_type]
    cost = BASE_FEE + (weight_kg * distance_km * rate)
    return round(cost, 2)


def get_delivery_estimate(shipping_type="standard"):
    """
    Get the estimated delivery time for a shipping type.

    Args:
        shipping_type (str): One of 'standard', 'express', or 'overnight'.

    Returns:
        int: Estimated delivery days.
    """
    if shipping_type not in DELIVERY_DAYS:
        raise ValueError(f"Invalid shipping type '{shipping_type}'. Choose from: {list(DELIVERY_DAYS.keys())}")
    return DELIVERY_DAYS[shipping_type]


def display_shipping_options(weight_kg, distance_km):
    """
    Display all available shipping options with costs and delivery estimates.

    Args:
        weight_kg (float): Weight of the package in kilograms.
        distance_km (float): Shipping distance in kilometers.
    """
    print(f"\nShipping Options for {weight_kg} kg package over {distance_km} km:")
    print("-" * 50)
    print(f"{'Type':<12} {'Cost':>10} {'Est. Delivery':>15}")
    print("-" * 50)
    for shipping_type in SHIPPING_RATES:
        cost = calculate_shipping_cost(weight_kg, distance_km, shipping_type)
        days = get_delivery_estimate(shipping_type)
        print(f"{shipping_type.capitalize():<12} ${cost:>9.2f} {days:>12} day(s)")
    print("-" * 50)


if __name__ == "__main__":
    print("=== Shipping Calculator ===")
    try:
        weight = float(input("Enter package weight (kg): "))
        distance = float(input("Enter shipping distance (km): "))
        display_shipping_options(weight, distance)

        shipping_type = input("\nSelect shipping type (standard/express/overnight): ").strip().lower()
        cost = calculate_shipping_cost(weight, distance, shipping_type)
        days = get_delivery_estimate(shipping_type)

        print(f"\nSelected: {shipping_type.capitalize()}")
        print(f"Total Cost: ${cost:.2f}")
        print(f"Estimated Delivery: {days} day(s)")
    except ValueError as e:
        print(f"Error: {e}")
