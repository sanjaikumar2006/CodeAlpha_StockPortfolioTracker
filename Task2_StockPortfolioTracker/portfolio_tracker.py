import csv
import os

STOCK_PRICES = {
    "AAPL": 180,
    "TSLA": 250,
    "MSFT": 330,
    "GOOGL": 135,
    "AMZN": 140,
}


def display_available_stocks():
    print("Available stocks and prices:")
    for symbol, price in STOCK_PRICES.items():
        print(f"  {symbol}: ${price}")
    print()


def parse_quantity(input_str):
    try:
        quantity = int(input_str)
        if quantity < 0:
            raise ValueError("Quantity must be zero or positive.")
        return quantity
    except ValueError:
        raise ValueError("Please enter a valid whole number for quantity.")


def get_stock_selection():
    portfolio = {}
    while True:
        display_available_stocks()
        stock_symbol = input("Enter stock symbol to add (or press Enter to finish): ").strip().upper()
        if not stock_symbol:
            break
        if stock_symbol not in STOCK_PRICES:
            print(f"Unknown symbol '{stock_symbol}'. Please choose from the list.")
            continue

        raw_quantity = input(f"Enter quantity for {stock_symbol}: ").strip()
        try:
            quantity = parse_quantity(raw_quantity)
        except ValueError as error:
            print(error)
            continue

        if quantity == 0:
            print("Quantity 0 will not be added to the portfolio.")
            continue

        portfolio[stock_symbol] = portfolio.get(stock_symbol, 0) + quantity
        print(f"Added {quantity} shares of {stock_symbol} to your portfolio.\n")

    return portfolio


def calculate_portfolio_value(portfolio):
    total_value = 0
    details = []
    for symbol, quantity in portfolio.items():
        price = STOCK_PRICES[symbol]
        value = price * quantity
        details.append((symbol, quantity, price, value))
        total_value += value
    return total_value, details


def print_portfolio_summary(portfolio, total_value, details):
    print("\nPortfolio Summary")
    print("-----------------" )
    for symbol, quantity, price, value in details:
        print(f"{symbol}: {quantity} shares x ${price} = ${value}")
    print("-----------------")
    print(f"Total investment value: ${total_value}")


def ask_save_results():
    answer = input("Would you like to save the results to a file? (y/n): ").strip().lower()
    return answer == "y"


def save_as_txt(filename, portfolio, total_value, details):
    with open(filename, "w", encoding="utf-8") as text_file:
        text_file.write("Portfolio Summary\n")
        text_file.write("-----------------\n")
        for symbol, quantity, price, value in details:
            text_file.write(f"{symbol}: {quantity} shares x ${price} = ${value}\n")
        text_file.write("-----------------\n")
        text_file.write(f"Total investment value: ${total_value}\n")


def save_as_csv(filename, portfolio, total_value, details):
    with open(filename, "w", newline="", encoding="utf-8") as csv_file:
        writer = csv.writer(csv_file)
        writer.writerow(["Symbol", "Quantity", "Price", "Value"])
        for symbol, quantity, price, value in details:
            writer.writerow([symbol, quantity, price, value])
        writer.writerow([])
        writer.writerow(["Total investment value", "", "", total_value])


def get_output_filename():
    while True:
        file_name = input("Enter a filename to save the results (e.g. portfolio.txt or portfolio.csv): ").strip()
        if not file_name:
            print("Filename cannot be empty.")
            continue
        if os.path.isdir(file_name):
            print("A directory with that name already exists. Please choose a different filename.")
            continue
        return file_name


def main():
    print("Stock Portfolio Tracker")
    print("========================\n")

    portfolio = get_stock_selection()
    if not portfolio:
        print("No stocks were entered. Exiting without calculation.")
        return

    total_value, details = calculate_portfolio_value(portfolio)
    print_portfolio_summary(portfolio, total_value, details)

    if ask_save_results():
        filename = get_output_filename()
        if filename.lower().endswith(".csv"):
            save_as_csv(filename, portfolio, total_value, details)
        else:
            save_as_txt(filename, portfolio, total_value, details)
        print(f"Results saved to {filename}")

if __name__ == "__main__":
    main()
