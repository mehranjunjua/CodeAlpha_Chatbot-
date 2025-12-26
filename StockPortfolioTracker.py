import csv


stock_prices = {
    "AAPL": 180,   
    "TSLA": 250,   
    "GOOG": 2800,  
    "AMZN": 3400,  
    "MSFT": 300,   
}

def calculate_total_investment():
    total_investment = 0
    
    print("Enter your stock information (type 'done' to stop):")
    
    while True:
        stock_name = input("Enter stock name (e.g., AAPL, TSLA): ").upper()
        if stock_name == 'DONE':
            break
        
        if stock_name not in stock_prices:
            print("Stock not found. Please try again.")
            continue
        
        quantity = int(input(f"Enter the quantity of {stock_name}: "))
        
        stock_value = stock_prices[stock_name]
        investment = stock_value * quantity
        total_investment += investment
        print(f"Investment in {stock_name}: ${investment:.2f}")
    
    print(f"\nTotal investment value: ${total_investment:.2f}")
    
    return total_investment

def save_to_file(total_investment, filename):
    save_choice = input(f"Do you want to save the result to a file ({filename})? (y/n): ").lower()
    
    if save_choice == 'y':
        if filename.endswith('.txt'):
            with open(filename, 'w') as f:
                f.write(f"Total Investment Value: ${total_investment:.2f}\n")
            print(f"Saved to {filename}")
        
        elif filename.endswith('.csv'):
            with open(filename, 'w', newline='') as f:
                writer = csv.writer(f)
                writer.writerow(["Stock", "Quantity", "Investment"])
                
                for stock, quantity in stock_quantities.items():
                    investment = stock_prices[stock] * quantity
                    writer.writerow([stock, quantity, f"${investment:.2f}"])
                writer.writerow(["", "", f"Total Investment: ${total_investment:.2f}"])
            print(f"Saved to {filename}")
        else:
            print("Invalid file type. Please use '.txt' or '.csv'.")
    else:
        print("Not saving to a file.")

if __name__ == "__main__":
    stock_quantities = {}  
    
    total_investment = calculate_total_investment()
    
    save_to_file(total_investment, "portfolio.txt")  
