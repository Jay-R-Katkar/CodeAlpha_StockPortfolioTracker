import csv


def stock_portfolio_tracker():
  # Hardcoded dictionary of stock prices
  stock_prices = {
      "AAPL": 180.0,
      "TSLA": 250.0,
      "GOOGL": 140.0,
      "MSFT": 330.0,
      "AMZN": 145.0,
  }

  portfolio = []
  total_investment = 0.0

  print("=== Stock Portfolio Tracker ===")
  print("Available Stocks & Prices ($):")
  for stock, price in stock_prices.items():
    print(f"  {stock}: ${price:.2f}")
  print("\nEnter stock details (type 'done' as stock name to finish):\n")

  while True:
    stock_name = input("Enter stock symbol (e.g., AAPL): ").upper().strip()

    if stock_name == "DONE":
      break

    if stock_name not in stock_prices:
      print("Invalid stock symbol! Please choose from the available list.\n")
      continue

    try:
      quantity = int(input(f"Enter quantity for {stock_name}: "))
      if quantity <= 0:
        print("Quantity must be greater than 0.\n")
        continue
    except ValueError:
      print("Invalid input! Please enter a valid integer quantity.\n")
      continue

    price = stock_prices[stock_name]
    value = price * quantity
    total_investment += value

    portfolio.append({
        "Stock": stock_name,
        "Price": price,
        "Quantity": quantity,
        "Total_Value": value,
    })
    print(f"Added {quantity} shares of {stock_name} (${value:.2f})\n")

  if not portfolio:
    print("\nNo stocks added to portfolio. Exiting.")
    return

  # Display Portfolio Summary
  print("\n=== Portfolio Summary ===")
  for item in portfolio:
    print(
        f"{item['Stock']} - Qty: {item['Quantity']} x ${item['Price']:.2f} ="
        f" ${item['Total_Value']:.2f}"
    )
  print(f"Total Investment Value: ${total_investment:.2f}")

  # Optional: Save result to .txt or .csv
  save_choice = (
      input("\nDo you want to save the result? (txt / csv / no): ")
      .lower()
      .strip()
  )

  if save_choice == "txt":
    with open("portfolio_summary.txt", "w") as f:
      f.write("=== Portfolio Summary ===\n")
      for item in portfolio:
        f.write(
            f"{item['Stock']} - Qty: {item['Quantity']} x ${item['Price']:.2f}"
            f" = ${item['Total_Value']:.2f}\n"
        )
      f.write(f"\nTotal Investment Value: ${total_investment:.2f}\n")
    print("Saved successfully to 'portfolio_summary.txt'!")

  elif save_choice == "csv":
    with open("portfolio_summary.csv", "w", newline="") as f:
      writer = csv.DictWriter(
          f, fieldnames=["Stock", "Price", "Quantity", "Total_Value"]
      )
      writer.writeheader()
      writer.writerows(portfolio)
      writer.writerow({
          "Stock": "TOTAL",
          "Price": "",
          "Quantity": "",
          "Total_Value": total_investment,
      })
    print("Saved successfully to 'portfolio_summary.csv'!")


if __name__ == "__main__":
  stock_portfolio_tracker()