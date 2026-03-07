# Program 12.5: Customer Segmentation using RFM Approach

# Import modules
import pandas as pd
import datetime as dt
import matplotlib.pyplot as plt

# Load dataset
data = pd.read_excel("Online_Retail.xlsx")

# Display first and last few records
print("\nFIRST FIVE RECORDS:\n")
display(data.head())
print("\nLAST FIVE RECORDS:\n")
display(data.tail())

# Remove rows with missing CustomerID
data = data[pd.notnull(data['CustomerID'])]

# Get unique customers per country
filtered_data = data[['Country', 'CustomerID']].drop_duplicates()

# Plot top 10 countries by number of customers
top_countries = filtered_data.Country.value_counts()[:10]
top_countries.plot(kind='bar', figsize=(10,5), title='Top 10 Countries by Number of Customers')
plt.xlabel("Country")
plt.ylabel("Number of Customers")
plt.show()

# Focus only on United Kingdom
uk_data = data[data.Country == 'United Kingdom']
uk_data = uk_data[(uk_data['Quantity'] > 0)]
uk_data = uk_data[['CustomerID', 'InvoiceDate', 'InvoiceNo', 'Quantity', 'UnitPrice']]

# Compute TotalPrice
uk_data['TotalPrice'] = uk_data['Quantity'] * uk_data['UnitPrice']

# Set reference date for recency calculation
PRESENT = dt.datetime(2011, 12, 10)
uk_data['InvoiceDate'] = pd.to_datetime(uk_data['InvoiceDate'])

# Calculate RFM metrics
rfm = uk_data.groupby('CustomerID').agg({
    'InvoiceDate': lambda date: (PRESENT - date.max()).days,  # Recency
    'InvoiceNo': 'nunique',                                    # Frequency
    'TotalPrice': 'sum'                                        # Monetary
})

# Rename columns
rfm.columns = ['recency', 'frequency', 'monetary']
rfm['recency'] = rfm['recency'].astype(int)

print("\nRFM Table:\n")
display(rfm.head())

# Assign quartiles
rfm['r_quartile'] = pd.qcut(rfm['recency'], 4, labels=['1','2','3','4'])
rfm['f_quartile'] = pd.qcut(rfm['frequency'], 4, labels=['4','3','2','1'])
rfm['m_quartile'] = pd.qcut(rfm['monetary'], 4, labels=['4','3','2','1'])

# Combine RFM quartiles to create RFM score
rfm['RFM_Score'] = rfm['r_quartile'].astype(str) + rfm['f_quartile'].astype(str) + rfm['m_quartile'].astype(str)

print("\nRFM Table with Quartiles and RFM Score:\n")
display(rfm.head())

# Filter out top/best customers
best_customers = rfm[rfm['RFM_Score'] == '111'].sort_values('monetary', ascending=False)
print("\nTop/Best Customers:\n")
display(best_customers.head())
