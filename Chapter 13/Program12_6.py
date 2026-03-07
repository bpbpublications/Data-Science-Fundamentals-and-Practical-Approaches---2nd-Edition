# Program 12.6: Customer Lifetime Value Analysis

# Import modules
import pandas as pd

# Load dataset
data = pd.read_excel("Online_Retail.xlsx")

# Display first few records
print("\nFIRST FIVE RECORDS:\n")
display(data.head())

# Remove rows without CustomerID
filtered_data = data[['Country', 'CustomerID']].drop_duplicates()

# Focus on United Kingdom
uk_data = data[data.Country == 'United Kingdom']
uk_data = uk_data[uk_data['Quantity'] > 0]

# Keep relevant columns
uk_data = uk_data[['CustomerID', 'InvoiceDate', 'InvoiceNo', 'Quantity', 'UnitPrice']]

# Calculate total purchase per transaction
uk_data['TotalPurchase'] = uk_data['Quantity'] * uk_data['UnitPrice']

# Aggregate data per customer
uk_data_group = uk_data.groupby('CustomerID').agg({
    'InvoiceDate': lambda date: (date.max() - date.min()).days,  # Customer activity duration
    'InvoiceNo': 'nunique',                                      # Number of transactions
    'Quantity': 'sum',                                           # Total units bought
    'TotalPurchase': 'sum'                                       # Total money spent
})

# Rename columns for clarity
uk_data_group.columns = ['num_days', 'num_transactions', 'num_units', 'spent_money']

# Display aggregated data
print("\nAggregated Customer Data:\n")
display(uk_data_group.head())

# Average Order Value (AOV)
uk_data_group['avg_order_value'] = uk_data_group['spent_money'] / uk_data_group['num_transactions']

# Purchase Frequency
purchase_frequency = uk_data_group['num_transactions'].sum() / uk_data_group.shape[0]

# Repeat Rate
repeat_rate = uk_data_group[uk_data_group.num_transactions > 1].shape[0] / uk_data_group.shape[0]

# Churn Rate
churn_rate = 1 - repeat_rate

print(f"\nPurchase Frequency: {purchase_frequency:.3f}")
print(f"Repeat Rate: {repeat_rate:.3f}")
print(f"Churn Rate: {churn_rate:.3f}")

# Profit Margin (assume 5% of revenue)
uk_data_group['profit_margin'] = uk_data_group['spent_money'] * 0.05

print("\nProfit Margin per Customer:\n")
display(uk_data_group.head())

# Customer Value (CV)
uk_data_group['CLV'] = (uk_data_group['avg_order_value'] * purchase_frequency) / churn_rate

# Customer Lifetime Value (CLV * Profit Margin)
uk_data_group['cust_lifetime_value'] = uk_data_group['CLV'] * uk_data_group['profit_margin']

print("\nCustomer Lifetime Value of First Five Customers:\n")
display(uk_data_group.head())
