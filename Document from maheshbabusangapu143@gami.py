PRICES = {"AAPL": 180, "TSLA": 250, "GOOGL": 140, "MSFT": 330, "AMZN": 130}


def main():
    print("=== STOCK PORTFOLIO TRACKER ===")
    print("Available stocks:", ", ".join(f"{k} (${v})" for k, v in PRICES.items()))

    portfolio = {}
    total = 0

    while True:
        name = input("\nStock name (or 'done' to finish): ").upper().strip()
        if name == "DONE":
            break
        if name not in PRICES:
            print("Stock not found. Try again.")
            continue
        try:
            qty = int(input(f"Quantity of {name}: "))
            if qty <= 0:
                raise ValueError
        except ValueError:
            print("Enter a positive whole number.")
            continue
        portfolio[name] = portfolio.get(name, 0) + qty

    lines = []
    for name, qty in portfolio.items():
        value = PRICES[name] * qty
        total += value
        lines.append(f"{name}: {qty} x ${PRICES[name]} = ${value}")
    lines.append(f"TOTAL INVESTMENT: ${total}")

    print("\n--- Summary ---")
    print("\n".join(lines))

    if input("\nSave to file? (y/n): ").lower() == "y":
        with open("portfolio.txt", "w") as f:
            f.write("\n".join(lines))
        print("Saved to portfolio.txt")


if __name__ == "__main__":
    main()
