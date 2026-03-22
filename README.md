# Shipping Calculator

A Python command-line application that calculates shipping costs and delivery estimates based on package weight, distance, and shipping type.

## Features

- Calculate shipping costs for standard, express, and overnight delivery
- View all available shipping options side-by-side
- Input validation with helpful error messages

## Requirements

- Python 3.7+

## Usage

Run the calculator interactively:

```bash
python shipping_calculator.py
```

Or import it in your own code:

```python
from shipping_calculator import calculate_shipping_cost, get_delivery_estimate

cost = calculate_shipping_cost(weight_kg=5, distance_km=200, shipping_type="express")
days = get_delivery_estimate("express")

print(f"Cost: ${cost:.2f}, Delivery: {days} day(s)")
```

## Shipping Types

| Type      | Rate ($/km/kg) | Est. Delivery |
|-----------|---------------|---------------|
| Standard  | $0.05         | 7 days        |
| Express   | $0.10         | 3 days        |
| Overnight | $0.20         | 1 day         |

A flat base fee of $5.00 applies to all shipments.

## Contributing

Please read [CONTRIBUTING.md](CONTRIBUTING.md) for guidelines on how to contribute to this project.

## Code of Conduct

This project follows the [Contributor Covenant Code of Conduct](CODE_OF_CONDUCT.md). By participating, you are expected to uphold this code.

## License

This project is licensed under the Apache License 2.0 - see the [LICENSE](LICENSE) file for details.
