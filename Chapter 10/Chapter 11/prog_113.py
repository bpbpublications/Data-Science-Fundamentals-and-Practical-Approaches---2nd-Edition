# Program 11.3: Program to find Document Similarity using cosine similarity measure
from nltk.corpus import stopwords 
from nltk.tokenize import word_tokenize, sent_tokenize 
  
file_docs = []

#Storing first file content in a String
with open('demo1.txt', 'r') as file:
    X = file.read().replace('\n', '')
with open ('demo1.txt') as f1:
    tokens1 = sent_tokenize(f1.read())
    for line in tokens1:       
        file_docs.append(line)
print("\n\nFist File Content : ", X)

# tokenization 
X_list = word_tokenize(line)

#Storing second file content in a String
with open('demo2.txt', 'r') as file:
    Y = file.read().replace('\n', '')
with open ('demo2.txt') as f2:
    tokens2 = sent_tokenize(f2.read())
    for line in tokens2:
        file_docs.append(line)
print("\n\nSecond File Content : ", Y)

# tokenization 
Y_list = word_tokenize(line) 

#Storing third file content in a String
with open('demo3.txt', 'r') as file:
    Z = file.read().replace('\n', '')
with open ('demo3.txt') as f3:
    tokens3 = sent_tokenize(f3.read())
    for line in tokens3:
        file_docs.append(line)
print("\n\nThird File Content : ", Z)
# tokenization 
Z_list = word_tokenize(line) 

# sw contains the list of stopwords 
sw = stopwords.words('english')  
# remove stopwords from string 
X_set = {w for w in X_list if not w in sw}  
Y_set = {w for w in Y_list if not w in sw} 
Z_set = {w for w in Z_list if not w in sw} 

# form sets containing keywords of both strings  
rvector1 = X_set.union(Y_set)  
rvector2 = X_set.union(Z_set)  
l1 =[]; l2 =[]; l3=[];
for w in rvector1: 
    if w in X_set: l1.append(1) # create a vector 
    else: l1.append(0) 
    if w in Y_set: l2.append(1) 
    else: l2.append(0) 
    
c1 = 0
# cosine formula  
for i in range(len(rvector1)): 
        c1+= l1[i]*l2[i] 
cosine = c1 / float((sum(l1)*sum(l2))**0.5) 
print("\nSimilarity in Content of First File and Second File: ", round(cosine,2)) 

l1 =[]; l2 =[]; l3=[];
for w in rvector2: 
    if w in X_set: l1.append(1) # create a vector 
    else: l1.append(0) 
    if w in Z_set: l3.append(1) 
    else: l3.append(0) 
c2 = 0
# cosine formula  
for i in range(len(rvector2)): 
        c2+= l1[i]*l3[i] 
cosine = c2 / float((sum(l1)*sum(l3))**0.5) 
print("\nSimilarity in Content of First File and Third File: ", round(cosine,2)) 
