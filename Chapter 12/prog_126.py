#Program 12.6: Customer Lifetime Value Analysis
#import modules
import pandas as pd # for dataframes

data = pd.read_excel("Online_Retail.xlsx")
#Displaying few records 
print("\n FIRST FIVE RECORDS \n",data.head())
filtered_data=data[['Country','CustomerID']].drop_duplicates()

#Working only on data for country United Kingdom
uk_data=data[data.Country=='United Kingdom']
uk_data.describe()

uk_data = uk_data[(uk_data['Quantity']>0)]
uk_data=uk_data[['CustomerID','InvoiceDate','InvoiceNo','Quantity','UnitPrice']]

#Calulate total purchase
uk_data['TotalPurchase'] = uk_data['Quantity'] * uk_data['UnitPrice']

uk_data_group=uk_data.groupby('CustomerID').agg({'InvoiceDate': lambda date: (date.max() - date.min()).days, 'InvoiceNo': lambda num: len(num), 'Quantity': lambda quant: quant.sum(), 'TotalPurchase': lambda price: price.sum()})

# Change the name of columns
uk_data_group.columns=['num_days','num_transactions','num_units','spent_money']
uk_data_group.head()

# Average Order Value
uk_data_group['avg_order_value']=uk_data_group['spent_money']/uk_data_group['num_transactions']

# Purchase Frequency
purchase_frequency=sum(uk_data_group['num_transactions'])/uk_data_group.shape[0]

# Repeat Rate
repeat_rate=uk_data_group[uk_data_group.num_transactions > 1].shape[0] /uk_data_group.shape[0] 

#Churn Rate
churn_rate=1-repeat_rate

print("\n Purchase Frequency : ",round(purchase_frequency,3))
print(" Repeat Rate : ", round(repeat_rate,3))
print(" Churn rate : ", round(churn_rate,3))

# Profit Margin
uk_data_group['profit_margin']=uk_data_group['spent_money']*0.05
print("\n Displaying Profit Margin ")
print(uk_data_group.head())

# Customer Value
uk_data_group['CLV']=(uk_data_group['avg_order_value']*purchase_frequency)/churn_rate
# Customer Lifetime Value
uk_data_group['cust_lifetime_value']=uk_data_group['CLV']*uk_data_group['profit_margin']

print("\n Displaying Customer Lifetime Value of First Five Customers \n")
print(uk_data_group.head())
