# Program 12.10 – Real-time business analytics using steaming data 
import random
import time

# Simulate a real-time sales data stream
def generate_sales_data():
    return random.randint(100, 500)  # Simulate a random sales amount between 100 and 500

# Real-time business analytics logic
def analyze_sales_data():
    total_sales = 0
    sales_count = 0
    last_sales = None

    while True:
        # Get the latest sales data
        sales = generate_sales_data()
        total_sales += sales
        sales_count += 1

        # Calculate average sales
        avg_sales = total_sales / sales_count

        # Detect sudden spike in sales (e.g., sales > 450)
        if last_sales and sales > 450 and sales > last_sales:
            print(f"ALERT: Sudden spike in sales! Sales = {sales}")

        print(f"Current Sales: {sales}, Total Sales: {total_sales}, Average Sales: {avg_sales:.2f}")
        
        # Set the last sales value for next comparison
        last_sales = sales

        # Simulate real-time delay (e.g., wait for 1 second before getting new data)
        time.sleep(1)

# Run the real-time analytics
if __name__ == "__main__":
    analyze_sales_data()
