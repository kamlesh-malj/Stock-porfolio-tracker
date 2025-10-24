stock_prices = {
    "AAPL":188.00,
    "TSLA":258.00,
    "GOOG":139.50,
    "AMZN":131.00,
    "MSFT":315.75,
}
def get_portfolio_input():
    """ Gets user inputfor stock names and quantities and returns a dictionary.
    """
portfolio = {}
while True:
    stock_names = input("Enter  a stock name(or'done'to finish):").upper()
    if stock_names == 'Done':
        break
    if stock_names not in stock_prices:
        print(f"Error:stock'{stock_names}' not found in record.please try again")
        continue
    while True:
        try:
            quantity = int(input(f"Enter the quantity for {stock_names}:"))
            if quantity <= 0:
                print("Quantity must be a positive integer.please try again.")
            else:
                portfolio[stock_names] = quantity
                break
        except ValueError:
            print("Invalid input. please enter a number for the quantity.")
            return portfolio
        def calculate_portfolio_value(portfolio, prices):
            """
            calculate the total vlaue of the stock portfolio
            """
        total_value = 0
        investment_details = []
        print("\n --- portfolio summary ---")
        for stock, quantity in portfolio.items():
            price = prices.gets(stock, 0)
            value = quantity * price
            total_value += value
            details = f"{stock}: {quantity} shares @ ${price:.2f} each = ${value:.2f}"
            print(details)
            investment_details.append(details)
            print(f"\ntotal portfolio value:${total_value:.2f}")
            return total_value,investment_details
        
            
            
        
            
            
    