# Stock Portfolio Tracker

stock_prices = {
    "AAPL": 180,
    "TSLA": 250,
    "GOOGL": 140,
    "MSFT": 330
}

total_investment = 0

print("=== Stock Portfolio Tracker ===")

while True:
    stock = input("\nEnter stock symbol (or 'done' to finish): ").upper()

    if stock == "DONE":
        break

    if stock in stock_prices:
        quantity = int(input(f"Enter quantity of {stock}: "))

        investment = stock_prices[stock] * quantity
        total_investment += investment

        print(f"Investment in {stock}: ₹{investment}")

    else:
        print("Stock not available!")

print("\n==========================")
print("Total Investment Value:", total_investment)
print("==========================")

# Save result to file
with open("portfolio.txt", "w") as file:
    file.write(f"Total Investment Value: ₹{total_investment}")

print("Result saved to portfolio.txt")