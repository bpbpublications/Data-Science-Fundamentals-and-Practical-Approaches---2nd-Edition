#Program 12.5: Customer Segmentation using RFM Approach
#import modules
import pandas as pd # for dataframes
import datetime as dt

data = pd.read_excel("Online_Retail.xlsx")
# Displaying few records 
print("\n FIRST FIVE RECORDS \n",data.head())
print("\n LAST FIVE RECORDS \n",data.tail())
data= data[pd.notnull(data['CustomerID'])]
filtered_data=data[['Country','CustomerID']].drop_duplicates()

# Displaying Top ten country's customer
filtered_data.Country.value_counts()[:10].plot(kind='bar')

# Working only on data for country United Kingdom
uk_data=data[data.Country=='United Kingdom']
uk_data = uk_data[(uk_data['Quantity']>0)]
uk_data=uk_data[['CustomerID','InvoiceDate','InvoiceNo','Quantity','UnitPrice']]
uk_data['TotalPrice'] = uk_data['Quantity'] * uk_data['UnitPrice']
uk_data['InvoiceDate'].min(),uk_data['InvoiceDate'].max()
PRESENT = dt.datetime(2011,12,10)
uk_data['InvoiceDate'] = pd.to_datetime(uk_data['InvoiceDate'])

# Calculating Recency, Frequency, and Monetary Values
rfm= uk_data.groupby('CustomerID').agg({'InvoiceDate': lambda date: (PRESENT - date.max()).days, 'InvoiceNo': lambda num: len(num), 'TotalPrice': lambda price: price.sum()})
rfm.columns=['monetary','frequency','recency']
rfm['recency'] = rfm['recency'].astype(int)
print(rfm.head())

rfm['r_quartile'] = pd.qcut(rfm['recency'], 4, ['1','2','3','4'])
rfm['f_quartile'] = pd.qcut(rfm['frequency'], 4, ['4','3','2','1'])
rfm['m_quartile'] = pd.qcut(rfm['monetary'], 4, ['4','3','2','1'])
print(rfm.head())

rfm['RFM_Score'] = rfm.r_quartile.astype(str) + rfm.f_quartile.astype(str) + rfm.m_quartile.astype(str)
print(rfm.head())

# Filter out Top/Best customers
rfm[rfm['RFM_Score']=='111'].sort_values('monetary', ascending=False).head()
