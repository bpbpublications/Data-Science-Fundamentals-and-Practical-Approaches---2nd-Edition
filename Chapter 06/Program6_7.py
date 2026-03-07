# Program 6.12: Apriori Algorithm

# To use inside a program type as following
from efficient_apriori import apriori

# List of transactions
transactions = [
    ('biscuit', 'bread', 'butter'),
    ('biscsuit', 'bread', 'choclate'),
    ('butter', 'bread', 'Juice pack')
]

# Applying Apriori Algorithm
itemsets, rules = apriori(transactions, min_support=0.5, min_confidence=1)

# Display generated rules
print(rules)
