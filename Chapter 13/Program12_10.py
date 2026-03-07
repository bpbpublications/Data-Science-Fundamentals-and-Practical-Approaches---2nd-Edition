# Program 12.10 – Real-time business analytics using streaming data

import random
import time

# -----------------------------
# Simulate a real-time sales data stream
# -----------------------------
def generate_sales_data():
    """
    Simulates incoming sales data.
    Returns a random sales amount between 100 and 500.
    """
    return random.randint(100, 500)

# -----------------------------
# Real-time business analytics logic
# -----------------------------
def analyze_sales_data(max_iterations=None):
    """
    Performs real-time analytics on streaming sales data.
    Detects sudden spikes and computes cumulative statistics.
    
    Parameters:
        max_iterations (int or None): Number of data points to process. None for infinite loop.
    """
    total_sales = 0
    sales_count = 0
    last_sales = None

    iteration = 0
    while True:
        iteration += 1

        # Generate new sales data
        sales = generate_sales_data()
        total_sales += sales
        sales_count += 1

        # Compute average sales
        avg_sales = total_sales / sales_count

        # Detect sudden spikes
        if last_sales and sales > 450 and sales > last_sales:
            print(f"⚠️  ALERT: Sudden spike in sales! Sales = {sales}")

        # Display current metrics
        print(f"Current Sales: {sales}, Total Sales: {total_sales}, Average Sales: {avg_sales:.2f}")

        # Update last_sales
        last_sales = sales

        # Break loop if max_iterations is set (useful for testing)
        if max_iterations and iteration >= max_iterations:
            print("\nFinished real-time simulation.")
            break

        # Simulate real-time delay (1 second)
        time.sleep(1)

# -----------------------------
# Run real-time analytics
# -----------------------------
if __name__ == "__main__":
    # For testing, we can limit to 20 iterations
    analyze_sales_data(max_iterations=20)
