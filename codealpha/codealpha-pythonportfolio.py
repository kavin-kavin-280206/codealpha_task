stock_prices = {
    "AAPL": 180,
    "TSLA": 250,
    "GOOGL": 140,
    "MSFT": 320,
    "AMZN": 150
}

portfolio = {}
total = 0

n = int(input("Enter number of stocks: "))

for i in range(n):
    stock = input("Enter stock name: ").upper()

    if stock in stock_prices:
        qty = int(input("Enter quantity: "))
        portfolio[stock] = qty
    else:
        print("Stock not found")

print("\nPortfolio Details")

for stock in portfolio:
    amount = stock_prices[stock] * portfolio[stock]
    total += amount
    print(stock, "-", portfolio[stock], "shares =", amount)

print("Total Investment =", total)

save = input("Save to file? (yes/no): ").lower()

if save == "yes":
    file = open("portfolio.txt", "w")

    for stock in portfolio:
        amount = stock_prices[stock] * portfolio[stock]
        file.write(stock + " - " + str(portfolio[stock]) + " shares = " + str(amount) + "\n")

    file.write("Total Investment = " + str(total))
    file.close()

    print("Data saved successfully")